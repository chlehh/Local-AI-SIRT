"""Modeles Pydantic des entrees et des sorties de la calculatrice."""
from pydantic import BaseModel, ConfigDict


class Operandes(BaseModel):
    """Corps des operations a deux nombres : {"a": 2, "b": 3}."""

    model_config = ConfigDict(allow_inf_nan=False)  # refuse Infinity et NaN (erreur 422)
    a: float
    b: float


class Nombre(BaseModel):
    """Corps de /sqrt : {"a": 9}."""

    model_config = ConfigDict(allow_inf_nan=False)
    a: float


class Resultat(BaseModel):
    """Reponse de toutes les operations (b est absent pour /sqrt)."""

    operation: str
    a: float
    b: float | None = None
    result: float
