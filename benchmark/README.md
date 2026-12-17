# Benchmark des LLM (jalon 1)

Mesure les modèles **sans RAG** : temps avant le premier token (TTFT), débit de génération,
mémoire et charge CPU. Prompts dans `prompts.json`.

```bash
python3 bench.py --quick                 # essai : 1 passe
python3 bench.py                         # llama3.1:8b, mistral:7b-instruct, phi3:mini · 4 prompts × 3 passes
python3 graphiques.py results/<date>     # graphiques PNG à partir des mesures
```

- `resultats/2026-10-12_14-19/` : la mesure rendue au jalon 1 (3 prompts).
- `results/2026-12-17_12-12/` : la mesure complète du 17/12 (4 prompts), mêmes débits qu'en octobre.

![Débit](results/2026-12-17_12-12/debit.png)

![Temps avant le premier token](results/2026-12-17_12-12/ttft.png)

![Mémoire](results/2026-12-17_12-12/ram.png)
