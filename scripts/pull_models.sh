#!/usr/bin/env bash
# Télécharge les modèles du benchmark et crée nos modèles (llama3.1-sirt et qwen3.5-opencode).
# À lancer depuis n'importe où, une fois `docker compose up -d` fait.
set -euo pipefail
cd "$(dirname "$0")/.."

# LLM du benchmark + modèles d'embedding du RAG (bge-m3 = modèle retenu, multilingue)
MODELS=("llama3.1:8b" "mistral:7b-instruct" "phi3:mini" "qwen3.5:4b" "bge-m3" "nomic-embed-text" "mxbai-embed-large")
# Ajouter d'autres modèles en argument :  ./scripts/pull_models.sh llama3.2:3b qwen2.5:7b
MODELS+=("$@")

for m in "${MODELS[@]}"; do
  echo ">> Téléchargement de $m"
  docker compose exec ollama ollama pull "$m"
done

# Nos modèles personnalisés (voir les fichiers du dossier modelfiles/)
echo ">> Création du modèle llama3.1-sirt (llama3.1:8b + notre consigne)"
docker compose exec ollama ollama create llama3.1-sirt -f /modelfiles/llama3.1-sirt.Modelfile
echo ">> Création du modèle qwen3.5-opencode (contexte 64k)"
docker compose exec ollama ollama create qwen3.5-opencode -f /modelfiles/qwen3.5-opencode.Modelfile

docker compose exec ollama ollama list
