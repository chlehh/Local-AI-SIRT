"""Tests de l'API calculatrice : cas normaux, erreurs de calcul (400) et corps invalides (422)."""
import math

import pytest
from fastapi.testclient import TestClient

from app.main import app, calculer

client = TestClient(app)


def test_health() -> None:
    reponse = client.get("/health")
    assert reponse.status_code == 200
    assert reponse.json() == {"status": "ok"}


@pytest.mark.parametrize("operation, a, b, attendu", [
    ("add", 2, 3, 5),
    ("add", -2.5, -3.5, -6),
    ("add", 0.1, 0.2, 0.3),
    ("subtract", 5, 3, 2),
    ("subtract", -2, -3, 1),
    ("subtract", 0, 0, 0),
    ("multiply", 3, 4, 12),
    ("multiply", -2, 0, 0),
    ("multiply", 1e150, 1e150, 1e300),
    ("divide", 8, 2, 4),
    ("divide", -9, 2, -4.5),
    ("divide", 0, 5, 0),
    ("power", 2, 10, 1024),
    ("power", 4, 0.5, 2),
    ("power", 2, -1, 0.5),
    ("power", -2, 3, -8),
])
def test_operations(operation: str, a: float, b: float, attendu: float) -> None:
    reponse = client.post(f"/{operation}", json={"a": a, "b": b})
    assert reponse.status_code == 200
    assert reponse.json() == {"operation": operation, "a": a, "b": b, "result": pytest.approx(attendu)}


@pytest.mark.parametrize("a, attendu", [(9, 3), (2, math.sqrt(2)), (0, 0), (0.25, 0.5), (1e10, 1e5)])
def test_racine_carree(a: float, attendu: float) -> None:
    reponse = client.post("/sqrt", json={"a": a})
    assert reponse.status_code == 200
    assert reponse.json() == {"operation": "sqrt", "a": a, "result": pytest.approx(attendu)}


@pytest.mark.parametrize("operation, corps, message", [
    ("divide", {"a": 5, "b": 0}, "Division par zéro"),
    ("divide", {"a": 0, "b": 0}, "Division par zéro"),
    ("sqrt", {"a": -4}, "négatif"),
    ("power", {"a": 10, "b": 400}, "Puissance impossible"),
    ("power", {"a": -8, "b": 0.5}, "Puissance impossible"),
    ("power", {"a": 0, "b": -1}, "Puissance impossible"),
    ("multiply", {"a": 1e308, "b": 10}, "trop grand"),
    ("add", {"a": 1.7e308, "b": 1.7e308}, "trop grand"),
])
def test_calcul_impossible_400(operation: str, corps: dict, message: str) -> None:
    reponse = client.post(f"/{operation}", json=corps)
    assert reponse.status_code == 400
    assert message in reponse.json()["detail"]


@pytest.mark.parametrize("operation, corps", [
    ("add", {"a": "abc", "b": 3}),
    ("add", {"a": None, "b": 5}),
    ("subtract", {"a": 1}),
    ("multiply", {}),
    ("divide", {"b": 2}),
    ("power", {"a": [1], "b": 2}),
    ("sqrt", {}),
    ("sqrt", {"a": "neuf"}),
])
def test_corps_invalide_422(operation: str, corps: dict) -> None:
    reponse = client.post(f"/{operation}", json=corps)
    assert reponse.status_code == 422
    assert reponse.json()["detail"][0]["champ"].startswith("body")


@pytest.mark.parametrize("texte", ['{"a": Infinity, "b": 1}', '{"a": 1, "b": NaN}'])
def test_infini_et_nan_refuses(texte: str) -> None:
    reponse = client.post("/divide", content=texte, headers={"Content-Type": "application/json"})
    assert reponse.status_code == 422
    assert "finite" in reponse.json()["detail"][0]["message"]


def test_operation_inconnue() -> None:
    with pytest.raises(ValueError, match="Opération inconnue"):
        calculer("modulo", 7, 2)
