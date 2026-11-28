"""Bucle de simulación: fisiología, sensor, algoritmos y bomba, paso a paso y vectorizado.

Cada 5 min se toma una lectura, los cinco algoritmos se actualizan y la política decide u
para los 5 min siguientes. Con política "0" la bomba nunca suspende (bucle abierto).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import algoritmos as alg
from . import control, fisiologia, sensor

POLITICAS = ("0", "B", "C")


@dataclass
class Resultado:
    politica: str
    sigma: float
    G: np.ndarray            # (n, 481) sangre por minuto
    Gi: np.ndarray           # (n, 481) intersticial por minuto
    lecturas: np.ndarray     # (n, K) CGM en t = 0, 5, ..., 480
    est: dict                # nombre -> (n, K)
    pend: dict
    proy: dict
    u: np.ndarray            # (n, 480) infusión relativa entregada cada minuto
    t_muestras: np.ndarray   # (K,)


def simular(noches, sens, politica: str, p: dict, sigma: float, compresion: bool,
            tau_real=None) -> Resultado:
    """Simula todas las noches. tau_real fija el tau del sensor (barrido), si no usa el sorteado."""
    if politica not in POLITICAS:
        raise ValueError(f"política desconocida: {politica}")
    f = p["fisiologia"]
    n = noches.n
    dur = int(p["duracion_min"])
    dt = int(p["paso_muestreo_min"])
    tau = sens.tau if tau_real is None else np.full(n, float(tau_real))
    K = dur // dt + 1
    algs = alg.crear_algoritmos(n, tau, p)
    bomba = control.Bomba(noches.u_base, p)

    x = fisiologia.estado_inicial(noches, f)
    G = np.empty((n, dur + 1))
    Gi = np.empty((n, dur + 1))
    G[:, 0] = Gi[:, 0] = noches.G0
    u_ent = np.empty((n, dur))
    est = {k: np.empty((n, K)) for k in alg.NOMBRES}
    pend = {k: np.empty((n, K)) for k in alg.NOMBRES}
    proy = {k: np.empty((n, K)) for k in alg.NOMBRES}
    lect = np.empty((n, K))

    for k in range(K):
        t = k * dt
        y = sensor.lectura(Gi[:, t], t, sens, sigma, compresion, p)
        lect[:, k] = y
        for nom, a in algs.items():
            est[nom][:, k], pend[nom][:, k], proy[nom][:, k] = a.paso(y)
        if politica == "0":
            u = noches.u_base
        else:
            u = bomba.decidir(t, proy[politica][:, k], pend[politica][:, k])
        if t == dur:
            break
        for m in range(dt):
            tm = t + m
            x, g = fisiologia.integrar_minutos(x, tm, 1, u, noches, f)
            G[:, tm + 1] = g[:, 0]
            Gi[:, tm + 1] = sensor.paso_difusion(Gi[:, tm], G[:, tm], G[:, tm + 1], tau, 1.0)
            u_ent[:, tm] = u
    return Resultado(politica, sigma, G, Gi, lect, est, pend, proy, u_ent, np.arange(K) * dt)
