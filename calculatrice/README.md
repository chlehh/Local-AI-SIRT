# Calculatrice (API FastAPI)

Exercice Opencode avec le modèle local `qwen3.5-opencode` : prompts dans `PROMPTS.md`,
règles de l'assistant dans `AGENTS.md`.

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000          # documentation sur http://localhost:8000/docs
python -m pytest -q --cov=app             # 41 tests, couverture 100 %
docker build -t calculatrice . && docker run -d -p 8000:8000 calculatrice
```

Routes : `GET /health`, `POST /add`, `/subtract`, `/multiply`, `/divide`, `/power` avec
`{"a": 2, "b": 3}`, et `POST /sqrt` avec `{"a": 9}`. Erreur 400 si le calcul est impossible
(division par zéro, racine d'un négatif), 422 si le corps est invalide.

`./scan.sh` lance les tests, ruff, bandit, pip-audit et Trivy.

Dans `.opencode/` : l'agent `revue` (relit le code sans le modifier : `@revue relis app/main.py`)
et deux skills, `tests-pytest` et `route-fastapi`.
