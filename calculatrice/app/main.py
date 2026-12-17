"""API REST de calculatrice (FastAPI).

Routes :
- GET  /health                                         -> {"status": "ok"}
- POST /add, /subtract, /multiply, /divide, /power     corps {"a": ..., "b": ...}
- POST /sqrt                                           corps {"a": ...}
Reponse : {"operation": "...", "a": ..., "b": ..., "result": ...}
Un calcul impossible (division par zero, racine d'un negatif...) renvoie HTTP 400.
"""
import math

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.models import Nombre, Operandes, Resultat

app = FastAPI(title="Calculatrice")


@app.exception_handler(RequestValidationError)
def corps_invalide(requete: Request, erreur: RequestValidationError) -> JSONResponse:
    """Erreur 422 sans recopier les valeurs recues : FastAPI plantait (erreur 500)
    en essayant de renvoyer Infinity ou NaN, qui ne s'ecrivent pas en JSON."""
    details = [{"champ": ".".join(str(x) for x in e["loc"]), "message": e["msg"]} for e in erreur.errors()]
    return JSONResponse(status_code=422, content={"detail": details})


def calculer(operation: str, a: float, b: float = 0.0) -> float:
    """Fait le calcul demande. Leve ValueError si le calcul est impossible."""
    if operation == "add":
        resultat = a + b
    elif operation == "subtract":
        resultat = a - b
    elif operation == "multiply":
        resultat = a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("Division par zéro impossible")
        resultat = a / b
    elif operation == "power":
        try:
            resultat = math.pow(a, b)
        except (OverflowError, ValueError) as erreur:  # 10 puissance 400, (-8) puissance 0.5, 0 puissance -1
            raise ValueError("Puissance impossible (résultat trop grand ou pas un nombre réel)") from erreur
    elif operation == "sqrt":
        if a < 0:
            raise ValueError("Racine carrée d'un nombre négatif impossible")
        resultat = math.sqrt(a)
    else:
        raise ValueError(f"Opération inconnue : {operation}")

    if not math.isfinite(resultat):  # ex. 1e308 * 10 = inf, que le JSON ne sait pas ecrire
        raise ValueError("Résultat trop grand")
    return resultat


def repondre(operation: str, a: float, b: float | None = None) -> Resultat:
    """Calcule et transforme une erreur de calcul en reponse HTTP 400."""
    try:
        resultat = calculer(operation, a, 0.0 if b is None else b)
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur
    return Resultat(operation=operation, a=a, b=b, result=resultat)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/add")
def add(donnees: Operandes) -> Resultat:
    return repondre("add", donnees.a, donnees.b)


@app.post("/subtract")
def subtract(donnees: Operandes) -> Resultat:
    return repondre("subtract", donnees.a, donnees.b)


@app.post("/multiply")
def multiply(donnees: Operandes) -> Resultat:
    return repondre("multiply", donnees.a, donnees.b)


@app.post("/divide")
def divide(donnees: Operandes) -> Resultat:
    return repondre("divide", donnees.a, donnees.b)


@app.post("/power")
def power(donnees: Operandes) -> Resultat:
    return repondre("power", donnees.a, donnees.b)


@app.post("/sqrt", response_model_exclude_none=True)
def sqrt(donnees: Nombre) -> Resultat:
    return repondre("sqrt", donnees.a)
