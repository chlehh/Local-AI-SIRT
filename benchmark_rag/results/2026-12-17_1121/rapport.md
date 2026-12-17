# Rapport de benchmark du chatbot RAG SIRT

Date : 17/12/2026 12:11

## Protocole

- Corpus : 85 documents (10 pages du site SIRT + corpus de Yoann), morceaux de 800 caracteres.
- 33 questions dont 3 hors sujet (le modele doit repondre qu'il ne sait pas).
- Recherche comme dans l'API : les 12 morceaux les plus proches (distance cosinus) dans ChromaDB, puis re-ranking avec cross-encoder/mmarco-mMiniLMv2-L12-H384-v1, on garde les 4 meilleurs.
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

| modele | dimension | indexation_s | hit@1 | hit@4 | MRR | embedding_ms | reranking_ms |
|---|---|---|---|---|---|---|---|
| bge-m3 | 1024 | 85.8 | 0.9 | 0.97 | 0.93 | 124.05 | 0 |
| bge-m3 + mmarco-mMiniLMv2-L12-H384-v1 | 1024 | 85.8 | 0.93 | 1 | 0.96 | 124.05 | 593.79 |
| bge-m3 + bge-reranker-v2-m3 | 1024 | 85.8 | 0.97 | 1 | 0.98 | 124.05 | 2348.91 |
| nomic-embed-text | 768 | 156.3 | 0.8 | 0.83 | 0.81 | 45.03 | 0 |
| mxbai-embed-large | 1024 | 78.0 | 0.67 | 0.87 | 0.76 | 51.84 | 0 |

### Embeddings : qualite de la recherche

![Embeddings : qualite de la recherche](emb_qualite.png)

Les lignes « bge-m3 + ... » utilisent le meme index que bge-m3, mais prennent 12 candidats et les font relire par un cross-encoder (re-ranking) avant de garder les 4 meilleurs. L'API utilise mmarco-mMiniLMv2-L12-H384-v1.

### Embeddings : temps pour une question

![Embeddings : temps pour une question](emb_temps.png)

### Embeddings : temps d'indexation du corpus

![Embeddings : temps d'indexation du corpus](emb_indexation.png)


## Modeles de langage (LLM)

| modele | memoire_go | ttft_s | total_s | tokens_par_s | mots_cles | refus_hors_sujet | faux_refus |
|---|---|---|---|---|---|---|---|
| llama3.1:8b | 6.2 | 9.92 | 13.18 | 13.46 | 0.92 | 1 | 0 |
| mistral:7b-instruct | 5.7 | 11.92 | 19.21 | 13.65 | 0.95 | 1 | 0.07 |
| qwen3.5:4b | 3.4 | 9.73 | 16.48 | 15.94 | 1.0 | 1 | 0 |
| phi3:mini | 5.6 | 7.44 | 14.88 | 19.82 | 0.87 | 1 | 0.07 |

### LLM : vitesse de generation

![LLM : vitesse de generation](llm_vitesse.png)

### LLM : temps de reponse (mediane)

![LLM : temps de reponse (mediane)](llm_temps.png)

### LLM : qualite des reponses

![LLM : qualite des reponses](llm_qualite.png)

### LLM : memoire utilisee

![LLM : memoire utilisee](llm_memoire.png)


## Memoire de la conversation (relances)

Une relance courte comme « Et sur Android ? » ne dit pas de quoi on parle. L'API la cherche avec la question d'avant. 1 = le bon document est dans les 4 extraits donnes au LLM.

| question | relance | bon_doc_sans_memoire | bon_doc_avec_memoire |
|---|---|---|---|
| Comment se connecter au Wi-Fi de l'université ? | Et sur Android ? | 0 | 1 |
| Comment installer le VPN de l'université ? | Et sur un smartphone ? | 1 | 1 |
| Comment configurer ma messagerie dans Thunderbird ? | Et sur mon téléphone ? | 1 | 1 |
| Comment imprimer un document confidentiel ? | Et pour le récupérer ? | 1 | 1 |
| Comment changer mon mot de passe UHA ? | Et mon adresse mail ? | 0 | 1 |

Bon document trouve : 3/5 sans memoire, 5/5 avec.
