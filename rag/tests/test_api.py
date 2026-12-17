# Tests de l'API : on remplace repondre() par une fausse reponse, donc pas besoin d'Ollama ni de ChromaDB
import api
from fastapi.testclient import TestClient

FAUSSE_REPONSE = {
    "reponse": "Installez le profil eduroam.",
    "sources": [{"titre": "Se connecter au Wi-Fi de l'UHA", "url": "https://sirt.example/wifi",
                 "origine": "site SIRT"}],
    "metriques": {"modele": "llama3.1:8b", "total_s": 1.0, "tokens_par_s": 12.0},
}


def client(monkeypatch):
    monkeypatch.setattr(api, "repondre", lambda question, modele=api.LLM_MODEL, historique=None: FAUSSE_REPONSE)
    return TestClient(api.app)


def test_health(monkeypatch):
    assert client(monkeypatch).get("/health").json() == {"status": "ok"}


def test_ask(monkeypatch):
    r = client(monkeypatch).post("/ask", json={"question": "Wi-Fi iPhone ?"})
    assert r.status_code == 200
    assert r.json()["sources"][0]["url"] == "https://sirt.example/wifi"


def test_ask_question_trop_courte(monkeypatch):
    assert client(monkeypatch).post("/ask", json={"question": "a"}).status_code == 422


def test_models_openai(monkeypatch):
    ids = [m["id"] for m in client(monkeypatch).get("/v1/models").json()["data"]]
    assert "rag-sirt-llama3.1" in ids


def test_chat_completions(monkeypatch):
    r = client(monkeypatch).post("/v1/chat/completions", json={
        "model": "rag-sirt-llama3.1", "messages": [{"role": "user", "content": "Wi-Fi iPhone ?"}]})
    texte = r.json()["choices"][0]["message"]["content"]
    assert "eduroam" in texte and "Sources" in texte


def test_chat_completions_stream(monkeypatch):
    r = client(monkeypatch).post("/v1/chat/completions", json={
        "model": "rag-sirt-llama3.1", "stream": True, "messages": [{"role": "user", "content": "Wi-Fi iPhone ?"}]})
    assert r.headers["content-type"].startswith("text/event-stream")
    assert r.text.strip().endswith("data: [DONE]")


# ---------- memoire de la conversation ----------

def test_relance_courte_cherchee_avec_la_question_d_avant():
    historique = [{"role": "user", "content": "Comment se connecter au Wi-Fi eduroam ?"},
                  {"role": "assistant", "content": "Installez le profil eduroam."}]
    assert api.texte_a_chercher("Et sur Android ?", historique) == \
        "Comment se connecter au Wi-Fi eduroam ? Et sur Android ?"
    # une vraie nouvelle question (longue) est cherchee toute seule
    longue = "Comment imprimer un document confidentiel depuis mon ordinateur ?"
    assert api.texte_a_chercher(longue, historique) == longue
    assert api.texte_a_chercher("Et sur Android ?", []) == "Et sur Android ?"


def test_lire_conversation_enleve_sources_et_systeme():
    messages = [
        {"role": "system", "content": "consigne d'Open WebUI"},
        {"role": "user", "content": "Wi-Fi ?"},
        {"role": "assistant", "content": "Installez eduroam.\n\n**Sources :**\n- [Wi-Fi](https://x)\n\n<sub>m - 1 s</sub>"},
        {"role": "user", "content": [{"type": "text", "text": "Et sur Android ?"}]},
    ]
    question, historique = api.lire_conversation(messages)
    assert question == "Et sur Android ?"
    assert historique == [{"role": "user", "content": "Wi-Fi ?"},
                          {"role": "assistant", "content": "Installez eduroam."}]


# ---------- repondre() avec de faux Ollama, ChromaDB et re-ranking ----------

class FausseCollection:
    def query(self, query_embeddings, n_results):
        docs = [f"morceau {i}" for i in range(n_results)]
        infos = [{"titre": f"Doc {i}", "source": f"doc{i}.md", "origine": "site SIRT", "fichier": f"doc{i}.md"}
                 for i in range(n_results)]
        return {"documents": [docs], "metadatas": [infos]}


class FauxClient:
    def get_collection(self, nom):
        return FausseCollection()


def faux_rag(monkeypatch):
    """Remplace Ollama, ChromaDB et le re-ranking. Renvoie la liste des appels au LLM."""
    appels = []
    monkeypatch.setattr(api.ingest, "vectoriser", lambda texte, modele=None: [[0.1, 0.2]])
    monkeypatch.setattr(api.ingest, "client_chroma", lambda: FauxClient())
    # faux re-ranking : on inverse l'ordre et on garde les 4 premiers
    monkeypatch.setattr(api.reranking, "reclasser",
                        lambda q, m, i, garder=4: (m[::-1][:garder], i[::-1][:garder], [1.0] * garder))

    def faux_llm(modele, messages):
        appels.append((modele, messages))
        return {"message": {"content": "Réponse"}, "eval_count": 10, "eval_duration": 1e9}
    monkeypatch.setattr(api, "demander_llm", faux_llm)
    return appels


def test_repondre_avec_reranking_et_historique(monkeypatch):
    appels = faux_rag(monkeypatch)
    monkeypatch.setattr(api, "RERANK", True)
    historique = [{"role": "user", "content": "Wi-Fi ?"}, {"role": "assistant", "content": "Eduroam."}]
    res = api.repondre("Et sur Android ?", "llama3.1-sirt", historique)

    modele, messages = appels[0]
    assert modele == "llama3.1-sirt"
    assert messages[0] == historique[0]           # pas de consigne : elle est dans le Modelfile
    assert messages[1] == historique[1]
    assert "Question : Et sur Android ?" in messages[-1]["content"]
    # 12 candidats, re-ranking, 4 gardes : le 1er extrait est le dernier candidat
    assert messages[-1]["content"].count("[Extrait") == 4
    assert "[Extrait 1 - Doc 11 -" in messages[-1]["content"]
    assert res["metriques"]["tokens_par_s"] == 10
    assert set(res["metriques"]) >= {"embedding_ms", "recherche_ms", "reranking_ms"}


def test_repondre_sans_reranking_ajoute_la_consigne(monkeypatch):
    appels = faux_rag(monkeypatch)
    monkeypatch.setattr(api, "RERANK", False)
    api.repondre("Comment imprimer ?", "mistral:7b-instruct")
    _, messages = appels[0]
    assert messages[0] == {"role": "system", "content": api.CONSIGNE}
    assert messages[-1]["content"].count("[Extrait") == api.TOP_K
    assert "[Extrait 1 - Doc 0 -" in messages[-1]["content"]


def test_taches_open_webui_sans_rag(monkeypatch):
    appels = faux_rag(monkeypatch)
    monkeypatch.setattr(api, "repondre", lambda *a, **k: (_ for _ in ()).throw(AssertionError("pas de RAG")))
    r = TestClient(api.app).post("/v1/chat/completions", json={
        "model": "rag-sirt-llama3.1",
        "messages": [{"role": "user", "content": "### Task:\nGenerate a concise title"}]})
    assert r.json()["choices"][0]["message"]["content"] == "Réponse"
    assert appels[0][1][0]["role"] == "system"
