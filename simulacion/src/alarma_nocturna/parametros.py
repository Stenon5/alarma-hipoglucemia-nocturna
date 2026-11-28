"""Carga de parametros.yaml, la única fuente de valores numéricos."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import yaml

RAIZ = Path(__file__).resolve().parents[2]


def cargar(ruta: str | Path | None = None) -> dict:
    """Lee el YAML de parámetros y devuelve un diccionario anidado."""
    ruta = Path(ruta) if ruta else RAIZ / "parametros.yaml"
    with open(ruta, encoding="utf-8") as f:
        return yaml.safe_load(f)


def semilla(maestra: int, flujo: int) -> np.random.Generator:
    """Generador independiente por flujo, derivado de la semilla maestra."""
    return np.random.default_rng(np.random.SeedSequence([int(maestra), int(flujo)]))
