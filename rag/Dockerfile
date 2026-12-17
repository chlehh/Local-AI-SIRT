# Image de l'API RAG (FastAPI) : page web, API /ask et API compatible OpenAI pour Open WebUI.
FROM python:3.12-slim
WORKDIR /app
ENV HF_HOME=/app/modeles

# torch en version CPU (pas de GPU sur la VM) : bien plus leger que la version CUDA
RUN pip install --no-cache-dir torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# le modele de re-ranking est telecharge pendant la construction de l'image,
# comme ca l'API marche sans Internet et la 1ere question n'attend pas le telechargement
COPY reranking.py .
RUN python -c "import reranking; reranking.charger()"
ENV HF_HUB_OFFLINE=1

COPY api.py ingest.py index.html ./
COPY docs ./docs
# utilisateur sans droits : l'API ne fait que lire ses fichiers
RUN useradd -r -u 10001 rag
USER rag
EXPOSE 8001
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=5 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8001/health')"
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8001"]
