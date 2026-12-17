# Rapport de benchmark du chatbot RAG SIRT

Date : 17/12/2026 10:34

## Protocole

- Corpus : 85 documents (10 pages du site SIRT + corpus de Yoann), morceaux de 800 caracteres.
- 33 questions dont 3 hors sujet (le modele doit repondre qu'il ne sait pas).
- Recherche des 4 morceaux les plus proches (distance cosinus) dans ChromaDB.
- LLM : temperature 0, contexte 8192 tokens, 400 tokens max par reponse.

| Mesure | Signification |
|---|---|
| hit@1 / hit@4 | part des questions ou le bon document est 1er / dans les 4 premiers |
| MRR | moyenne de 1/rang du bon document (1 = toujours 1er) |
| ttft_s | temps avant le premier mot de la reponse |
| tokens_par_s | vitesse d'ecriture du modele |
| mots_cles | part des mots attendus presents dans la reponse |
| refus_hors_sujet | le modele refuse bien les questions hors sujet (ideal 1) |
| faux_refus | le modele refuse alors que la reponse est dans la doc (ideal 0) |

## Modeles d'embedding

| modele | dimension | indexation_s | hit@1 | hit@4 | MRR | embedding_ms |
|---|---|---|---|---|---|---|
| bge-m3 | 1024 | 105.1 | 0.9 | 0.97 | 0.93 | 73.14 |
| nomic-embed-text | 768 | 50.0 | 0.8 | 0.83 | 0.81 | 44.81 |
| mxbai-embed-large | 1024 | 104.3 | 0.67 | 0.87 | 0.76 | 52.52 |

### Embeddings : qualite de la recherche

![Embeddings : qualite de la recherche](emb_qualite.png)

### Embeddings : temps pour vectoriser une question

![Embeddings : temps pour vectoriser une question](emb_temps.png)

### Embeddings : temps d'indexation du corpus

![Embeddings : temps d'indexation du corpus](emb_indexation.png)


## Modeles de langage (LLM)

| modele | memoire_go | ttft_s | total_s | tokens_par_s | mots_cles | refus_hors_sujet | faux_refus |
|---|---|---|---|---|---|---|---|
| llama3.1:8b | 6.2 | 10.49 | 13.15 | 13.55 | 0.83 | 1 | 0 |
| mistral:7b-instruct | 5.7 | 12.18 | 24.96 | 13.68 | 0.93 | 1 | 0.07 |
| qwen3.5:4b | 3.4 | 9.78 | 16.93 | 16.86 | 0.92 | 1 | 0.03 |
| phi3:mini | 5.6 | 7.7 | 14.76 | 21.07 | 0.8 | 1 | 0.07 |

### LLM : vitesse de generation

![LLM : vitesse de generation](llm_vitesse.png)

### LLM : temps de reponse (mediane)

![LLM : temps de reponse (mediane)](llm_temps.png)

### LLM : qualite des reponses

![LLM : qualite des reponses](llm_qualite.png)

### LLM : memoire utilisee

![LLM : memoire utilisee](llm_memoire.png)

