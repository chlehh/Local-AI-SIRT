# Benchmark des modèles — 2026-12-17 12:12

- **Machine :** Debian GNU/Linux 13 (trixie), AMD EPYC-Milan-v3 Processor, 16 vCPU, 62.8 Go de RAM, GPU : aucun
- **Ollama :** 0.40.1
- **Protocole :** 4 prompts × 3 passes par modèle, 256 tokens max, contexte 4096, température 0, seed 42. Valeurs médianes sauf indication contraire.

## Synthèse par modèle

| Modèle | Chargement à froid (s) | TTFT (s) | Génération (tok/s) | Traitement prompt (tok/s) | Mémoire modèle (Go) | Part GPU | RAM conteneur max (Go) | CPU moyen / max (%) | CPU conteneur max (cœurs) | GPU max (%) |
|---|---|---|---|---|---|---|---|---|---|---|
| llama3.1:8b | 5.14 | 0.91 | 14.25 | 54.95 | 5.19 | 0 % | 5.58 | 99.1 / 100.0 | 16.11 | – |
| mistral:7b-instruct | 4.3 | 0.39 | 15.09 | 60.4 | 4.69 | 0 % | 5.01 | 99.5 / 100.0 | 16.05 | – |
| phi3:mini | 2.54 | 0.27 | 26.42 | 109.55 | 3.59 | 0 % | 4.28 | 98.4 / 100.0 | 16.03 | – |

## Détail par type de prompt

| Modèle | Prompt | Tokens en entrée | TTFT (s) | Génération (tok/s) | Tokens générés | Durée totale (s) |
|---|---|---|---|---|---|---|
| llama3.1:8b | court | 22 | 0.46 | 14.78 | 132 | 9.42 |
| llama3.1:8b | code | 49 | 0.92 | 14.28 | 256 | 18.85 |
| llama3.1:8b | resume | 368 | 0.23 | 14.13 | 171 | 12.56 |
| llama3.1:8b | raisonnement | 82 | 1.44 | 14.21 | 256 | 19.58 |
| mistral:7b-instruct | court | 17 | 0.37 | 15.11 | 108 | 7.5 |
| mistral:7b-instruct | code | 49 | 0.86 | 15.22 | 256 | 17.67 |
| mistral:7b-instruct | resume | 403 | 0.16 | 14.78 | 237 | 16.56 |
| mistral:7b-instruct | raisonnement | 89 | 0.15 | 14.82 | 256 | 17.44 |
| phi3:mini | court | 23 | 0.27 | 27.97 | 89 | 3.46 |
| phi3:mini | code | 53 | 0.55 | 26.5 | 256 | 10.2 |
| phi3:mini | resume | 395 | 0.09 | 24.28 | 256 | 10.77 |
| phi3:mini | raisonnement | 93 | 0.14 | 26.21 | 256 | 9.91 |

## Définition des mesures

- **Chargement à froid :** temps pour charger le modèle en mémoire, mesuré côté client.
- **TTFT :** délai entre l'envoi de la requête et la réception du premier token, côté client.
- **Génération :** tokens générés / durée de génération (`eval_count / eval_duration` d'Ollama).
- **Traitement prompt :** tokens du prompt / durée de leur traitement (`prompt_eval_count / prompt_eval_duration`).
- **Mémoire modèle / part GPU :** taille du modèle chargé et part en VRAM, d'après `/api/ps` (`ollama ps`).
- **RAM conteneur max :** pic de mémoire du conteneur `ollama` pendant les générations (`docker stats`).
- **CPU :** charge moyenne et maximale de la VM (tous cœurs) ; CPU conteneur en nombre de cœurs occupés.
- **GPU :** utilisation maximale relevée par `nvidia-smi` (– si pas de GPU).
