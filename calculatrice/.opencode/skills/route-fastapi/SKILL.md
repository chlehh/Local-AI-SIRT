---
name: route-fastapi
description: Ajouter une nouvelle operation (route POST) a la calculatrice FastAPI en respectant AGENTS.md (modele Pydantic, erreur 400, tests, README).
---

# Ajouter une operation a la calculatrice

Exemple : ajouter `/modulo` qui renvoie le reste de `a` divise par `b`.

1. `app/main.py`, fonction `calculer()` : ajouter une branche `elif operation == "modulo":`.
   Si le calcul est impossible (ici `b == 0`), lever `ValueError("message clair en francais")` :
   `repondre()` la transforme en HTTP 400.
2. Ajouter la route, sur le modele des autres :
   ```python
   @app.post("/modulo")
   def modulo(donnees: Operandes) -> Resultat:
       return repondre("modulo", donnees.a, donnees.b)
   ```
   Un seul nombre en entree : utiliser le modele `Nombre` comme `/sqrt`.
3. Tests (skill `tests-pytest`) : cas normaux dans `test_operations`, erreur dans
   `test_calcul_impossible_400`, corps invalide dans `test_corps_invalide_422`.
4. Ajouter la route au tableau du `README.md`.
5. Lancer `python -m pytest -q` puis `ruff check app tests` : tout doit passer.
