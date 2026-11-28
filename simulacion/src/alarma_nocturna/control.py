"""Lógica de suspensión de la bomba, igual para B y C."""

from __future__ import annotations

import numpy as np


class Bomba:
    """Suspensión de la basal evaluada en cada muestra (cada 5 min), para n noches en paralelo.

    Suspende (u = 0) cuando la proyección baja del umbral. Reanuda cuando lleva al menos
    `suspension_min` suspendida, la proyección vuelve a ser >= umbral y la pendiente >= 0,
    o cuando lleva `suspension_max`. Tras reanudar, la reevaluación para volver a suspender
    ocurre en la decisión siguiente, así que la basal corre al menos un intervalo.
    """

    def __init__(self, u_base: np.ndarray, p: dict):
        c = p["control"]
        self.umbral = c["umbral_suspension"]
        self.tmin = c["suspension_min"]
        self.tmax = c["suspension_max"]
        self.u_base = np.asarray(u_base, dtype=float)
        self.susp = np.zeros(len(self.u_base), dtype=bool)
        self.t_ini = np.zeros(len(self.u_base))

    def decidir(self, t: float, proy: np.ndarray, pend: np.ndarray) -> np.ndarray:
        """Devuelve la infusión relativa u para el tramo que empieza en t."""
        transcurrido = t - self.t_ini
        reanuda = self.susp & (
            ((transcurrido >= self.tmin) & (proy >= self.umbral) & (pend >= 0.0))
            | (transcurrido >= self.tmax)
        )
        suspende = ~self.susp & (proy < self.umbral)
        self.susp = (self.susp & ~reanuda) | suspende
        self.t_ini = np.where(suspende, t, self.t_ini)
        return np.where(self.susp, 0.0, self.u_base)
