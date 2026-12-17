# Graphiques du benchmark brut des LLM (jalon 1), a partir de raw.csv (sortie de bench.py)
# ou de mesures.csv (le meme fichier renomme en francais pour le rendu du jalon 1)
#
# Lancement (matplotlib necessaire : pip install matplotlib) :
#   python3 graphiques.py resultats/2026-10-12_14-19
#   python3 graphiques.py results/<date>
#
# Cree dans ce dossier : ttft.png, debit.png, ram.png
# On prend la mediane des passes pour chaque modele, comme dans synthese.md.

import csv
import statistics
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # pas besoin d'ecran
from matplotlib import pyplot as plt

# colonnes de raw.csv -> colonnes de mesures.csv
NOMS = {"model": "modele", "gen_tps": "debit_tok_s", "prompt_tps": "debit_prompt_tok_s",
        "container_mem_max_gb": "ram_conteneur_max_go"}


def lire(dossier):
    """Regroupe les mesures par modele, dans l'ordre du fichier."""
    fichier = dossier / "mesures.csv"
    if not fichier.exists():
        fichier = dossier / "raw.csv"
    modeles = {}
    with open(fichier, encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            ligne = {NOMS.get(k, k): v for k, v in ligne.items()}
            if ligne.get("error"):
                continue  # passe en erreur : pas de mesure
            modeles.setdefault(ligne["modele"], []).append(ligne)
    return modeles


def mediane(lignes, colonne):
    return statistics.median(float(x[colonne]) for x in lignes if x[colonne])


def maximum(lignes, colonne):
    return max(float(x[colonne]) for x in lignes if x[colonne])


def barres(dossier, fichier, titre, noms, series, unite):
    """series = {legende: [valeur par modele]}"""
    largeur = 0.8 / len(series)
    fig, ax = plt.subplots(figsize=(8, 4))
    for i, (legende, valeurs) in enumerate(series.items()):
        positions = [x + i * largeur for x in range(len(noms))]
        b = ax.bar(positions, valeurs, largeur, label=legende)
        ax.bar_label(b, fmt="%.2f", fontsize=8)
    ax.set_xticks([x + largeur * (len(series) - 1) / 2 for x in range(len(noms))], noms)
    ax.set_title(titre)
    ax.set_ylabel(unite)
    if len(series) > 1:
        ax.legend()
    fig.tight_layout()
    fig.savefig(dossier / fichier, dpi=120)
    plt.close(fig)
    print(f"![{titre}]({fichier})")


if __name__ == "__main__":
    dossier = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    modeles = lire(dossier)
    noms = list(modeles)

    barres(dossier, "ttft.png", "Temps avant le premier token (TTFT, mediane)", noms,
           {"TTFT": [mediane(modeles[m], "ttft_s") for m in noms]}, "secondes")
    barres(dossier, "debit.png", "Debit (mediane)", noms,
           {"generation": [mediane(modeles[m], "debit_tok_s") for m in noms],
            "lecture du prompt": [mediane(modeles[m], "debit_prompt_tok_s") for m in noms]}, "tokens/s")
    barres(dossier, "ram.png", "Memoire du conteneur Ollama (maximum)", noms,
           {"RAM": [maximum(modeles[m], "ram_conteneur_max_go") for m in noms]}, "Go")
