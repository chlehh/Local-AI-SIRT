# Tests du re-ranking avec un faux modele (pas besoin de telecharger le vrai)
import reranking


class FauxModele:
    def predict(self, paires):
        # note = nombre de mots de la question qu'on retrouve dans le morceau
        return [sum(mot in morceau for mot in question.split()) for question, morceau in paires]


def test_reclasser_met_le_meilleur_morceau_en_premier(monkeypatch):
    monkeypatch.setitem(reranking._modeles, reranking.MODELE, FauxModele())
    morceaux = ["imprimante du batiment", "wifi eduroam", "wifi eduroam android", "emploi du temps"]
    infos = [{"fichier": f"{i}.md"} for i in range(4)]
    gardes, infos_gardees, notes = reranking.reclasser("wifi eduroam android", morceaux, infos, garder=2)
    assert gardes == ["wifi eduroam android", "wifi eduroam"]
    assert infos_gardees == [{"fichier": "2.md"}, {"fichier": "1.md"}]
    assert notes == [3.0, 2.0]


def test_reclasser_liste_vide():
    assert reranking.reclasser("question", [], []) == ([], [], [])
