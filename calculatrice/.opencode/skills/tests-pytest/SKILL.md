---
name: tests-pytest
description: Ecrire ou completer les tests pytest de la calculatrice FastAPI (parametrize, erreurs 400 et 422, couverture 100 %). A charger avant de toucher a tests/.
---

# Ecrire les tests de la calculatrice

1. Lire `app/main.py` et `app/models.py` pour lister les routes et les erreurs possibles.
2. Dans `tests/test_main.py`, utiliser `TestClient(app)` et un test par type de cas :
   - cas normaux avec `@pytest.mark.parametrize("operation, a, b, attendu", [...])` :
     nombres positifs, negatifs, decimaux, zero, grands nombres ;
   - erreurs de calcul -> code 400 et message dans `detail` ;
   - corps invalides (champ manquant, texte, `null`, `Infinity`) -> code 422 ;
   - `GET /health`.
3. Comparer les decimaux avec `pytest.approx` (0.1 + 0.2 ne vaut pas exactement 0.3).
4. Ne jamais comparer une fonction avec elle-meme : toujours une valeur attendue ecrite a la main.
5. Lancer `python -m pytest -q --cov=app --cov-report=term-missing`.
   Pour chaque ligne listee dans "Missing", ajouter le test qui passe par cette ligne, jusqu'a 100 %.
