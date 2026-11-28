"""Modelo de glucosa e insulina de Hovorka 2004 (forma de Wilinska 2010) y generador de noches.

Estado por noche: x = [Q1, Q2, S1, S2, I, x1, x2, x3] con Q en mmol, S en mU, I en mU/L.
Unidades internas: mmol/L, mU, kg, min. La glucosa se entrega en mg/dL (x 18) solo como salida.

  G = Q1/VG
  dQ1/dt = -F01c - x1 Q1 + k12 Q2 - FR + max(EGP0 (1 - x3), 0)
  dQ2/dt = x1 Q1 - (k12 + x2) Q2
  dS1/dt = u - S1/tmaxI,  dS2/dt = (S1 - S2)/tmaxI,  dI/dt = S2/(tmaxI VI) - ke I
  dxj/dt = -kaj xj + kaj SIj I   (j = 1, 2, 3 con SI1 = SIT, SI2 = SID, SI3 = SIE)

El primer término de dQ1/dt es F01c/(VG G) Q1, que vale F01c porque Q1 = VG G.
EGP0, F01 y los volúmenes se multiplican por el peso. Todo vectorizado sobre noches.
Integración RK4 con paso de 1 min.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

TIPO_ESTABLE = 0
TIPO_BASAL = 1
TIPO_BOLO = 2
TIPO_EJERCICIO = 3
NOMBRES_TIPO = {
    TIPO_ESTABLE: "estable",
    TIPO_BASAL: "basal excesiva",
    TIPO_BOLO: "bolo",
    TIPO_EJERCICIO: "después de ejercicio",
}

IX = {"Q1": 0, "Q2": 1, "S1": 2, "S2": 3, "I": 4, "x1": 5, "x2": 6, "x3": 7}


@dataclass
class Noches:
    """Atributos de cada noche. Todos los arreglos tienen largo n."""

    tipo: np.ndarray       # 0 estable, 1 basal excesiva, 2 bolo, 3 después de ejercicio
    G0: np.ndarray         # mg/dL al inicio
    Gb: np.ndarray         # mmol/L, glucosa de equilibrio con la basal correcta
    SI: np.ndarray         # factor multiplicativo de SIT, SID y SIE
    basal: np.ndarray      # mU/min, basal correcta de la persona (u relativa 1)
    u_base: np.ndarray     # infusión relativa de la bomba (1 o f)
    bolo: np.ndarray       # minutos de basal, 0 si no hay
    t_bolo: np.ndarray     # minuto entero del bolo, -1 si no hay
    Mmax: np.ndarray       # multiplicador máximo de SIT y SID (1 si no hay ejercicio)
    tau_e: np.ndarray      # min, constante de tiempo del efecto del ejercicio

    @property
    def n(self) -> int:
        return len(self.tipo)


def _vol(f: dict):
    w = f["peso"]
    return f["VG"] * w, f["VI"] * w


def basal_correcta(Gb: float, factor: float, f: dict) -> float:
    """Infusión constante (mU/min) cuyo equilibrio da G = Gb, resuelta numéricamente.

    En equilibrio x_j = SI_j I, Q2 = x1 Q1/(k12 + x2) y dQ1/dt = 0 queda una ecuación
    en I. Luego u = I VI ke.
    """
    w = f["peso"]
    VG, VI = _vol(f)
    Q1 = Gb * VG
    F01c = f["F01"] * w * (1.0 if Gb >= f["umbral_F01c"] else Gb / f["umbral_F01c"])
    FR = f["coef_renal"] * (Gb - f["umbral_renal"]) * VG if Gb >= f["umbral_renal"] else 0.0

    def resid(I):
        x1, x2, x3 = factor * f["SIT"] * I, factor * f["SID"] * I, factor * f["SIE"] * I
        q2 = x1 * Q1 / (f["k12"] + x2)
        return -F01c - x1 * Q1 + f["k12"] * q2 - FR + f["EGP0"] * w * (1.0 - x3)

    tope = 1.0 / (factor * f["SIE"])  # con x3 = 1 la producción se anula
    I = brentq(resid, 0.0, tope, xtol=1e-12, rtol=1e-12)
    return I * VI * f["ke"]


def generar_noches(n: int, rng: np.random.Generator, p: dict) -> Noches:
    """Genera n noches. Las proporciones de tipo son exactas (redondeadas) y barajadas."""
    f = p["fisiologia"]
    c = p["noches"]
    n1 = round(n * c["proporcion_basal_excesiva"])
    n2 = round(n * c["proporcion_bolo"])
    n3 = round(n * c["proporcion_ejercicio"])
    n0 = n - n1 - n2 - n3
    tipo = np.concatenate(
        [
            np.full(n0, TIPO_ESTABLE),
            np.full(n1, TIPO_BASAL),
            np.full(n2, TIPO_BOLO),
            np.full(n3, TIPO_EJERCICIO),
        ]
    )
    tipo = rng.permutation(tipo)
    # Se sortean todas las variables para todas las noches y luego se enmascara.
    # Así cambiar el rango de un tipo no altera los números del resto.
    G0 = rng.uniform(f["G0_min"], f["G0_max"], n)
    Gb = rng.uniform(f["Gb_min"], f["Gb_max"], n)
    factor = np.exp(rng.normal(0.0, f["SI_sd_log"], n))
    fexc = rng.uniform(c["f_min"], c["f_max"], n)
    D = rng.uniform(c["bolo_min"], c["bolo_max"], n)
    tb = np.floor(rng.uniform(c["t_bolo_min"], c["t_bolo_max"], n))
    mmax = rng.uniform(c["Mmax_min"], c["Mmax_max"], n)
    tau_e = rng.uniform(c["tau_e_min"], c["tau_e_max"], n)
    basal = np.array([basal_correcta(g, m, f) for g, m in zip(Gb, factor)])
    u_base = np.where(tipo == TIPO_BASAL, fexc, 1.0)
    es_bolo = tipo == TIPO_BOLO
    return Noches(
        tipo=tipo,
        G0=G0,
        Gb=Gb,
        SI=factor,
        basal=basal,
        u_base=u_base,
        bolo=np.where(es_bolo, D, 0.0),
        t_bolo=np.where(es_bolo, tb, -1).astype(int),
        Mmax=np.where(tipo == TIPO_EJERCICIO, mmax, 1.0),
        tau_e=tau_e,
    )


def factor_ejercicio(noches: Noches, t) -> np.ndarray:
    """m(t) = 1 + (Mmax - 1)(1 - exp(-t/tau_e)), con t en min desde las 23:00."""
    return 1.0 + (noches.Mmax - 1.0) * (1.0 - np.exp(-t / noches.tau_e))


def estado_inicial(noches: Noches, f: dict) -> np.ndarray:
    """Equilibrio de insulina con u = 1 y glucosa G0 (distinta de Gb). Q2 en su cuasi-equilibrio."""
    VG, VI = _vol(f)
    n = noches.n
    x = np.zeros((n, 8))
    I = noches.basal / (VI * f["ke"])
    x[:, IX["S1"]] = noches.basal * f["tmaxI"]
    x[:, IX["S2"]] = noches.basal * f["tmaxI"]
    x[:, IX["I"]] = I
    x[:, IX["x1"]] = noches.SI * f["SIT"] * I
    x[:, IX["x2"]] = noches.SI * f["SID"] * I
    x[:, IX["x3"]] = noches.SI * f["SIE"] * I
    x[:, IX["Q1"]] = noches.G0 / f["mmol_a_mg"] * VG
    x[:, IX["Q2"]] = x[:, 5] * x[:, 0] / (f["k12"] + x[:, 6])
    return x


def glucosa_mgdl(x: np.ndarray, f: dict) -> np.ndarray:
    VG, _ = _vol(f)
    return x[:, 0] / VG * f["mmol_a_mg"]


def derivadas(x: np.ndarray, u_abs: np.ndarray, SI: np.ndarray, f: dict, mex=1.0) -> np.ndarray:
    """Derivadas del estado. u_abs es la infusión en mU/min y SI el factor de sensibilidad.

    mex es el multiplicador del ejercicio, que afecta solo a SIT y SID (no a SIE).
    """
    w = f["peso"]
    VG, VI = _vol(f)
    Q1, Q2, S1, S2, I, x1, x2, x3 = (x[:, i] for i in range(8))
    G = Q1 / VG
    F01c = f["F01"] * w * np.where(G >= f["umbral_F01c"], 1.0, G / f["umbral_F01c"])
    FR = np.where(G >= f["umbral_renal"], f["coef_renal"] * (G - f["umbral_renal"]) * VG, 0.0)
    EGP = np.maximum(f["EGP0"] * w * (1.0 - x3), 0.0)
    d = np.empty_like(x)
    d[:, 0] = -F01c - x1 * Q1 + f["k12"] * Q2 - FR + EGP
    d[:, 1] = x1 * Q1 - (f["k12"] + x2) * Q2
    d[:, 2] = u_abs - S1 / f["tmaxI"]
    d[:, 3] = (S1 - S2) / f["tmaxI"]
    d[:, 4] = S2 / (f["tmaxI"] * VI) - f["ke"] * I
    d[:, 5] = -f["ka1"] * x1 + f["ka1"] * SI * mex * f["SIT"] * I
    d[:, 6] = -f["ka2"] * x2 + f["ka2"] * SI * mex * f["SID"] * I
    d[:, 7] = -f["ka3"] * x3 + f["ka3"] * SI * f["SIE"] * I
    return d


def paso_rk4(x, u_abs, SI, f, dt: float = 1.0, mex=(1.0, 1.0, 1.0)) -> np.ndarray:
    """Paso RK4. mex = (m(t), m(t + dt/2), m(t + dt)) del multiplicador del ejercicio."""
    k1 = derivadas(x, u_abs, SI, f, mex[0])
    k2 = derivadas(x + 0.5 * dt * k1, u_abs, SI, f, mex[1])
    k3 = derivadas(x + 0.5 * dt * k2, u_abs, SI, f, mex[1])
    k4 = derivadas(x + dt * k3, u_abs, SI, f, mex[2])
    xn = x + dt / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
    VG, _ = _vol(f)
    piso_q = f["piso_G"] / f["mmol_a_mg"] * VG
    xn[:, 0] = np.maximum(xn[:, 0], piso_q)
    return xn


def integrar_minutos(x, t0: int, minutos: int, u, noches: Noches, f: dict):
    """Avanza `minutos` pasos de 1 min con infusión relativa u constante en el tramo.

    u es relativa (1 = basal correcta). Un bolo con t_bolo igual al minuto actual suma
    D minutos de basal a S1 antes del paso. Devuelve (estado final, glucosa en mg/dL en
    cada minuto t0+1 ... t0+minutos).
    """
    x = x.copy()
    G = np.empty((len(x), minutos))
    u_abs = u * noches.basal
    for m in range(minutos):
        t = t0 + m
        hay = noches.t_bolo == t
        if hay.any():
            x[hay, 2] += noches.bolo[hay] * noches.basal[hay]
        mex = (factor_ejercicio(noches, t), factor_ejercicio(noches, t + 0.5),
               factor_ejercicio(noches, t + 1.0))
        x = paso_rk4(x, u_abs, noches.SI, f, 1.0, mex)
        G[:, m] = glucosa_mgdl(x, f)
    return x, G


def sangre_lazo_abierto(noches: Noches, p: dict) -> np.ndarray:
    """Glucosa en sangre minuto a minuto (n x 481, mg/dL) sin suspensión."""
    f = p["fisiologia"]
    dur = int(p["duracion_min"])
    x = estado_inicial(noches, f)
    x, G = integrar_minutos(x, 0, dur, noches.u_base, noches, f)
    return np.column_stack([noches.G0, G])
