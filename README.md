# Chatbot RAG local pour le SIRT de l'IUT de Colmar

Groupe 2 · BUT R&T 3e année · [Mohamed-Amine Aanzour](https://github.com/chlehh) et [Rayan Saoud](https://github.com/Ryn-s)

Un chatbot qui répond aux questions de support du SIRT (Wi-Fi, VPN, impression…) à partir de sa
documentation, et qui cite ses sources. Tout tourne sur une VM Debian de l'IUT, sans GPU :
aucune question ne sort de la VM.

## Architecture

```mermaid
flowchart LR
    U["Navigateur"] -->|":3000"| W["Open WebUI"]
    W -->|"API type OpenAI"| A["rag-api<br/>FastAPI"]
    A -->|"vecteur, réponse"| O["Ollama<br/>bge-m3 · llama3.1-sirt"]
    A -->|"12 morceaux"| C[("ChromaDB")]
    I["ingest.py"] -->|"85 documents<br/>275 morceaux"| C
```

Quatre conteneurs Docker sur le réseau interne `ia-net`. Seul Open WebUI est publié : l'API,
ChromaDB et Ollama n'écoutent que sur `127.0.0.1`.

Pour chaque question, `bge-m3` la transforme en vecteur, ChromaDB renvoie les 12 morceaux les
plus proches, un cross-encoder garde les 4 meilleurs (re-ranking), puis `llama3.1-sirt` répond à
partir de ces extraits et des 2 derniers échanges. Si la réponse n'y est pas, il dit
« Je ne trouve pas cette information dans la documentation du SIRT. »

## Installation (sur la VM)

```bash
git clone https://github.com/chlehh/Local-AI-SIRT.git && cd Local-AI-SIRT
su -c "bash scripts/install_docker.sh $USER"            # puis se reconnecter
cp .env.example .env                                     # remplir WEBUI_SECRET_KEY
docker compose up -d --build                             # 4 services "healthy"
./scripts/pull_models.sh                                 # modèles + llama3.1-sirt et qwen3.5-opencode
docker compose run --rm rag-api python ingest.py docs    # indexe rag/docs dans ChromaDB
```

Depuis un PC : `ssh -L 3000:localhost:3000 <utilisateur>@<IP de la VM>`, puis
http://localhost:3000 et le modèle **rag-sirt-llama3.1**.

Après une modification du code : `git pull && docker compose up -d --build rag-api`.

## Benchmarks

**Jalon 1 : choisir le LLM** (sans RAG, 4 prompts × 3 passes, détails dans [`benchmark/`](benchmark/))

![Débit des LLM](benchmark/results/2026-12-17_12-12/debit.png)

Sans GPU, le processeur est à 100 % pendant la génération : c'est lui qui fixe la vitesse.

**Qualité du RAG** (30 questions dont on connaît le bon document, 3 hors sujet,
[rapport complet](benchmark_rag/results/2026-12-17_1121/rapport.md))

![Qualité de la recherche](benchmark_rag/results/2026-12-17_1121/emb_qualite.png)

![Qualité des réponses](benchmark_rag/results/2026-12-17_1121/llm_qualite.png)

![Temps de réponse](benchmark_rag/results/2026-12-17_1121/llm_temps.png)

Nos choix : `bge-m3` avec le re-ranking mMiniLM (le bon document est dans les 4 extraits pour
les 30 questions) et `llama3.1:8b`, le plus rapide sans aucun faux refus. La mesure sans
re-ranking est dans [`2026-12-17_0945`](benchmark_rag/results/2026-12-17_0945/rapport.md).

## Contenu

- `docker-compose.yml`, `.env.example`, `scripts/` : le socle
- `rag/` : ingestion, API, re-ranking, tests et documents indexés
- `modelfiles/` : `llama3.1-sirt` (notre consigne) et `qwen3.5-opencode` (Opencode)
- `benchmark/` et `benchmark_rag/` : les mesures et leurs résultats
- `calculatrice/` : API codée avec Opencode et un modèle local

## Tests

```bash
(cd rag && pip install -r requirements-dev.txt && pytest -q)                  # 20 tests, sans la VM
(cd calculatrice && pip install -r requirements.txt && pytest -q --cov=app)   # 41 tests
```

## Qui a fait quoi

- **Mohamed-Amine** : VM et socle Docker, benchmark du jalon 1, Modelfile `llama3.1-sirt`, documentation.
- **Rayan** : ingestion et API RAG (re-ranking, mémoire), branchement d'Open WebUI, benchmark du RAG, calculatrice avec Opencode.

## Limites

- 75 des 85 documents viennent d'un corpus partagé généré, pas du site du SIRT.
- 15 à 45 s par réponse sur CPU.
