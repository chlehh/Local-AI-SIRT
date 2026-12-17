# Re-ranking des morceaux trouves dans ChromaDB
#
# La recherche par vecteurs (bge-m3) est rapide, mais elle compare juste deux vecteurs :
# le bon morceau est souvent dans les premiers resultats, pas toujours en 1er.
# Donc on recupere plus de morceaux (les "candidats"), puis un cross-encoder relit
# chaque paire (question, morceau) en entier et lui donne une note.
# On garde les 4 morceaux qui ont la meilleure note.
#
# Modele par defaut : mMiniLM entraine sur mMARCO (questions/reponses traduites en 14 langues
# dont le francais). Le benchmark le compare a bge-reranker-v2-m3 sur la VM : les deux mettent
# toujours le bon doc dans les 4 (hit@4 = 1), le gros est un peu meilleur pour la 1ere place
# (0.97 contre 0.93) mais 4 fois plus lent (2.3 s contre 0.6 s par question).

import os

MODELE = os.getenv("RERANK_MODEL", "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1")
NB_CANDIDATS = int(os.getenv("RERANK_CANDIDATS", "12"))

_modeles = {}  # on charge chaque modele une seule fois (ca prend quelques secondes)


def charger(nom=MODELE):
    if nom not in _modeles:
        from sentence_transformers import CrossEncoder
        _modeles[nom] = CrossEncoder(nom, max_length=512)
    return _modeles[nom]


def reclasser(question, morceaux, infos, garder=4, modele=MODELE):
    """Trie les morceaux du plus utile au moins utile pour la question et garde les meilleurs.
    Renvoie (morceaux, infos, notes)."""
    if not morceaux:
        return [], [], []
    notes = charger(modele).predict([(question, m) for m in morceaux])
    ordre = sorted(range(len(morceaux)), key=lambda i: notes[i], reverse=True)[:garder]
    return [morceaux[i] for i in ordre], [infos[i] for i in ordre], [float(notes[i]) for i in ordre]
