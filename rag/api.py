# API du chatbot RAG du SIRT (FastAPI)
#
# Routes :
#   GET  /                     -> petite page web pour tester
#   GET  /health               -> verifie que l'API tourne (utilise par Docker)
#   POST /ask                  -> {"question": "..."} renvoie la reponse, les sources et des mesures
#   GET  /v1/models            -> liste des modeles, au format OpenAI (pour Open WebUI)
#   POST /v1/chat/completions  -> meme chose que /ask mais au format OpenAI (pour Open WebUI)
#
# Etapes d'une question : vecteur (bge-m3) -> 12 candidats dans ChromaDB -> re-ranking
# (on garde les 4 meilleurs) -> reponse du LLM avec les 2 derniers echanges de la conversation.

import json
import os
import time

import requests
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel, Field

import ingest  # on reutilise la vectorisation et la connexion a ChromaDB
import reranking

OLLAMA_URL = ingest.OLLAMA_URL
LLM_MODEL = os.getenv("LLM_MODEL", "llama3.1-sirt")
RERANK = os.getenv("RERANK", "1") == "1"  # RERANK=0 pour revenir a la recherche simple
TOP_K = 4  # nombre de morceaux donnes au LLM
HISTORIQUE = 4  # messages d'avant donnes au LLM (= 2 questions + 2 reponses)

# Consigne donnee au LLM : il doit repondre seulement avec la doc.
# Pour llama3.1-sirt elle est deja dans le Modelfile (modelfiles/llama3.1-sirt.Modelfile).
CONSIGNE = (
    "Tu es l'assistant du SIRT (service informatique de l'IUT de Colmar). "
    "Réponds en français UNIQUEMENT à partir des extraits fournis. "
    "Donne directement la réponse complète (étapes numérotées si c'est une procédure). "
    "Ne parle jamais des « extraits » dans ta réponse. "
    "Si la réponse n'est pas dans les extraits, réponds seulement : « Je ne trouve pas cette information "
    "dans la documentation du SIRT. » N'invente rien (ni adresse, ni procédure). "
    "En cas de contradiction entre extraits, privilégie ceux dont l'origine est « site SIRT »."
)

# Modeles affiches dans Open WebUI -> modele Ollama vraiment utilise
MODELES_RAG = {
    "rag-sirt-llama3.1": "llama3.1-sirt",  # llama3.1:8b + notre Modelfile
    "rag-sirt-mistral": "mistral:7b-instruct",
    "rag-sirt-qwen3.5": "qwen3.5:4b",
}
MODELES_AVEC_CONSIGNE = ("llama3.1-sirt",)  # la consigne est dans leur Modelfile

app = FastAPI(title="Chatbot RAG SIRT")


def texte_de(contenu):
    """Open WebUI envoie parfois le message sous forme de liste de morceaux de texte."""
    if isinstance(contenu, list):
        return " ".join(p.get("text", "") for p in contenu if isinstance(p, dict))
    return contenu or ""


def nettoyer_reponse(texte):
    """Enleve les sources et les mesures qu'on ajoute sous nos reponses (inutile pour le LLM)."""
    return texte.split("\n\n**Sources :**")[0].split("\n<sub>")[0].strip()


def texte_a_chercher(question, historique):
    """Une question tres courte ("Et sur Android ?") est souvent une relance :
    on la cherche avec la question d'avant pour garder le sujet."""
    anciennes = [m["content"] for m in historique if m["role"] == "user"]
    if anciennes and len(question.split()) <= 6:
        return anciennes[-1] + " " + question
    return question


def chercher(texte):
    """Renvoie les TOP_K morceaux les plus utiles pour ce texte, leurs infos et les temps (en ms)."""
    debut = time.time()
    vecteur = ingest.vectoriser(texte)[0]
    t_embedding = time.time()

    n = reranking.NB_CANDIDATS if RERANK else TOP_K
    try:
        col = ingest.client_chroma().get_collection(ingest.COLLECTION)
        res = col.query(query_embeddings=[vecteur], n_results=n)
    except Exception as e:
        raise HTTPException(503, f"ChromaDB pas dispo ou vide (lancer ingest.py) : {e}")
    morceaux, infos = res["documents"][0], res["metadatas"][0]
    t_recherche = time.time()

    if RERANK:
        morceaux, infos, _ = reranking.reclasser(texte, morceaux, infos, TOP_K)
    t_reranking = time.time()

    temps = {
        "embedding_ms": round((t_embedding - debut) * 1000),
        "recherche_ms": round((t_recherche - t_embedding) * 1000),
        "reranking_ms": round((t_reranking - t_recherche) * 1000),
    }
    return morceaux, infos, temps


def demander_llm(modele, messages):
    r = requests.post(f"{OLLAMA_URL}/api/chat", timeout=600, json={
        "model": modele,
        "stream": False,
        "options": {"temperature": 0, "num_ctx": 8192},  # temperature 0 = reponse stable
        "messages": messages,
    })
    if r.status_code == 404:
        raise HTTPException(404, f"Modele {modele} pas installe dans Ollama (lancer scripts/pull_models.sh)")
    r.raise_for_status()
    return r.json()


def repondre(question, modele=LLM_MODEL, historique=None):
    """Le coeur du RAG : question -> recherche (+ re-ranking) dans ChromaDB -> reponse du LLM.
    historique = messages d'avant [{"role": "user"/"assistant", "content": "..."}]."""
    historique = historique or []
    debut = time.time()

    # 1) on cherche les morceaux de doc utiles (vecteur bge-m3 puis re-ranking)
    morceaux, infos, temps = chercher(texte_a_chercher(question, historique))
    t_recherche = time.time()

    # 2) on donne les morceaux + la conversation + la question au LLM
    extraits = ""
    for i, (texte, info) in enumerate(zip(morceaux, infos), start=1):
        extraits += f"[Extrait {i} - {info['titre']} - {info['origine']}]\n{texte}\n\n"

    messages = []
    if modele not in MODELES_AVEC_CONSIGNE:
        messages.append({"role": "system", "content": CONSIGNE})
    messages += historique[-HISTORIQUE:]
    messages.append({"role": "user", "content": f"Extraits :\n{extraits}Question : {question}"})
    resultat = demander_llm(modele, messages)
    fin = time.time()

    # Si deux extraits viennent du meme doc, on affiche le lien une seule fois
    sources = []
    for info in infos:
        source = {"titre": info["titre"], "url": info["source"], "origine": info["origine"]}
        if source not in sources:
            sources.append(source)

    # quelques mesures pour le benchmark (Ollama donne les durees en nanosecondes)
    nb_tokens = resultat.get("eval_count", 0)
    duree_generation = resultat.get("eval_duration", 0) / 1e9
    return {
        "reponse": resultat["message"]["content"],
        "sources": sources,
        "metriques": {
            "modele": modele,
            **temps,
            "llm_s": round(fin - t_recherche, 1),
            "total_s": round(fin - debut, 1),
            "tokens_reponse": nb_tokens,
            "tokens_par_s": round(nb_tokens / duree_generation, 1) if duree_generation else 0,
        },
    }


# ---------- Routes simples ----------

class Question(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    model: str = LLM_MODEL


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def page():
    return FileResponse(os.path.join(os.path.dirname(__file__), "index.html"))


@app.post("/ask")
def ask(q: Question):
    return repondre(q.question, q.model)


# ---------- Routes au format OpenAI, pour brancher Open WebUI ----------

@app.get("/v1/models")
def models():
    liste = [{"id": nom, "object": "model", "owned_by": "sirt"} for nom in MODELES_RAG]
    return {"object": "list", "data": liste}


def lire_conversation(messages):
    """Separe la derniere question et les messages d'avant (sans les messages systeme)."""
    conversation = [{"role": m.get("role"), "content": texte_de(m.get("content"))}
                    for m in messages if m.get("role") in ("user", "assistant")]
    if not conversation or conversation[-1]["role"] != "user":
        return "", []
    historique = conversation[:-1]
    for m in historique:
        if m["role"] == "assistant":
            m["content"] = nettoyer_reponse(m["content"])
    return conversation[-1]["content"], historique


def format_openai(nom, texte, stream):
    message = {"role": "assistant", "content": texte}
    # Open WebUI demande souvent la reponse "en flux" (stream) : on envoie tout d'un coup puis [DONE]
    if stream:
        def flux():
            morceau = {"object": "chat.completion.chunk", "model": nom,
                       "choices": [{"index": 0, "delta": message, "finish_reason": "stop"}]}
            yield f"data: {json.dumps(morceau, ensure_ascii=False)}\n\n"
            yield "data: [DONE]\n\n"
        return StreamingResponse(flux(), media_type="text/event-stream")
    return {"object": "chat.completion", "model": nom,
            "choices": [{"index": 0, "message": message, "finish_reason": "stop"}]}


@app.post("/v1/chat/completions")
def chat_completions(body: dict):
    nom = body.get("model", "rag-sirt-llama3.1")
    modele = MODELES_RAG.get(nom, LLM_MODEL)
    question, historique = lire_conversation(body.get("messages", []))
    if len(question.strip()) < 3:
        raise HTTPException(400, "Question vide")

    # Open WebUI pose aussi ses propres questions (titre de la conversation, tags...) :
    # pas besoin de chercher dans la doc pour ca, on les passe directement au LLM
    if question.lstrip().startswith("### Task:"):
        messages = [{"role": "system", "content": "Tu es un assistant utile."},  # remplace la consigne du Modelfile
                    {"role": "user", "content": question}]
        texte = demander_llm(modele, messages)["message"]["content"]
        return format_openai(nom, texte, body.get("stream"))

    res = repondre(question, modele, historique)

    # on ajoute les sources et les mesures sous la reponse
    texte = res["reponse"]
    if "Je ne trouve pas" not in texte:
        texte += "\n\n**Sources :**\n"
        for s in res["sources"]:
            if s["url"].startswith("http"):
                texte += f"- [{s['titre']}]({s['url']})\n"
            else:
                texte += f"- {s['titre']} ({s['origine']})\n"
    m = res["metriques"]
    texte += f"\n<sub>{m['modele']} - {m['total_s']} s - {m['tokens_par_s']} tokens/s</sub>"
    return format_openai(nom, texte, body.get("stream"))
