"""Sensor de glucosa: difusión desde la sangre, ruido AR(1), ganancia, muestreo y compresión."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


def difusion_exacta(G, tau, dt: float = 1.0, Gi0=None) -> np.ndarray:
    """Difusión de primer orden dGi/dt = (G - Gi)/tau con G lineal entre muestras.

    Es la solución exacta del paso. G es (T,) o (n, T) y tau un escalar o (n,).
    Parte de Gi0 (por omisión G[..., 0], el equilibrio).
    """
    G = np.asarray(G, dtype=float)
    una = G.ndim == 1
    G2 = G[None, :] if una else G
    tau = np.broadcast_to(np.asarray(tau, dtype=float), (G2.shape[0],))
    Gi = np.empty_like(G2)
    Gi[:, 0] = G2[:, 0] if Gi0 is None else Gi0
    for k in range(G2.shape[1] - 1):
        Gi[:, k + 1] = paso_difusion(Gi[:, k], G2[:, k], G2[:, k + 1], tau, dt)
    return Gi[0] if una else Gi


def paso_difusion(Gi, G_ant, G_act, tau, dt: float = 1.0):
    """Un paso exacto de la difusión, con G lineal entre G_ant y G_act."""
    a = np.exp(-dt / tau)
    ganancia_rampa = 1.0 - (tau / dt) * (1.0 - a)
    return a * Gi + (1.0 - a) * G_ant + ganancia_rampa * (G_act - G_ant)


@dataclass
class Sensor:
    """Sorteos del sensor por noche. El ruido es de varianza 1 y se escala por escenario."""

    tau: np.ndarray          # (n,) constante de tiempo real, min
    ruido_unit: np.ndarray   # (n, T) AR(1) estacionario de sd 1
    ganancia: np.ndarray     # (n,) error multiplicativo
    artefacto: np.ndarray    # (n, T) hundimiento por compresión en mg/dL (positivo), 0 si no hay

    @property
    def n(self) -> int:
        return len(self.tau)


def _trapecio(t: np.ndarray, ini, dur, prof, rampa: float) -> np.ndarray:
    ini, dur, prof = ini[:, None], dur[:, None], prof[:, None]
    forma = np.minimum((t[None, :] - ini) / rampa, (ini + dur - t[None, :]) / rampa)
    return prof * np.clip(forma, 0.0, 1.0)


def generar_sensor(
    n: int, rng_sensor: np.random.Generator, rng_compresion: np.random.Generator, p: dict
) -> Sensor:
    """Sortea el sensor de n noches. Los flujos separados mantienen estable lo demás."""
    s = p["sensor"]
    T = int(p["duracion_min"]) + 1
    tau = rng_sensor.uniform(s["tau_real_min"], s["tau_real_max"], n)
    ganancia = rng_sensor.normal(1.0, s["ganancia_sd"], n)
    phi = s["ar1_coef"]
    eta = rng_sensor.normal(size=(n, T))
    e = np.empty((n, T))
    e[:, 0] = eta[:, 0]
    inn = np.sqrt(1.0 - phi**2)
    for k in range(1, T):
        e[:, k] = phi * e[:, k - 1] + inn * eta[:, k]

    c = s["compresion"]
    hay = rng_compresion.random(n) < c["fraccion_noches"]
    prof = rng_compresion.uniform(c["profundidad_min"], c["profundidad_max"], n)
    dur = rng_compresion.uniform(c["duracion_min"], c["duracion_max"], n)
    u_ini = rng_compresion.random(n)
    ini = u_ini * (p["duracion_min"] - dur)
    t = np.arange(T, dtype=float)
    art = _trapecio(t, ini, dur, prof, c["rampa"]) * hay[:, None]
    return Sensor(tau=tau, ruido_unit=e, ganancia=ganancia, artefacto=art)


def lectura(Gi_t, t: int, sensor: Sensor, sigma: float, compresion: bool, p: dict) -> np.ndarray:
    """Lectura del CGM en el minuto t: ganancia x (intersticial + ruido) - artefacto, redondeada."""
    s = p["sensor"]
    y = sensor.ganancia * (Gi_t + sigma * sensor.ruido_unit[:, t])
    if compresion:
        y = y - sensor.artefacto[:, t]
    y = np.clip(y, s["lectura_min"], s["lectura_max"])
    return np.rint(y)
