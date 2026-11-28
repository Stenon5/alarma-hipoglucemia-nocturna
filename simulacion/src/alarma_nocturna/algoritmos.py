"""Algoritmos de estimación y proyección. Todos son causales y se ejecutan muestra a muestra.

Cada algoritmo se crea para n noches en paralelo y expone `paso(y)`, con y las lecturas
del CGM (n,) en el instante k. Devuelve (est, pend, proy):
  est   estimación de la glucosa en sangre en k (mg/dL)
  pend  pendiente estimada (mg/dL/min)
  proy  proyección a `horizonte` min (mg/dL)
Valen NaN mientras el algoritmo no tiene datos suficientes. El resultado en k solo
depende de las lecturas hasta k.

A  lectura cruda del CGM
B  recta de mínimos cuadrados sobre las últimas 7 lecturas, proyectada
C  Kalman con estado [Gs, dGs/dt, Gi, n] (n es el ruido AR(1)) y tau poblacional
CO igual que C con el tau real de cada persona (oráculo)
D  derivada directa Gs = G + tau (G[k] - G[k-1]) / dt
"""

from __future__ import annotations

import numpy as np
from scipy.linalg import expm

NOMBRES = ("A", "B", "C", "CO", "D")


def discretizar(tau: float, q: float, dt: float):
    """Discretización exacta (Van Loan) del modelo [Gs, s, Gi] con ruido blanco q en s."""
    a = np.array([[0.0, 1.0, 0.0], [0.0, 0.0, 0.0], [1.0 / tau, 0.0, -1.0 / tau]])
    b = np.array([[0.0], [1.0], [0.0]])
    n = 3
    m = np.zeros((2 * n, 2 * n))
    m[:n, :n] = -a
    m[:n, n:] = q * (b @ b.T)
    m[n:, n:] = a.T
    e = expm(m * dt)
    f = e[n:, n:].T
    qd = f @ e[:n, n:]
    return f, 0.5 * (qd + qd.T)


class CGMSimple:
    """A: la señal es la lectura."""

    def __init__(self, n: int, **_):
        self.n = n

    def paso(self, y):
        nan = np.full(self.n, np.nan)
        return y.astype(float), nan, y.astype(float)


class ProyeccionLineal:
    """B: recta por mínimos cuadrados sobre las últimas `ventana` lecturas."""

    def __init__(self, n: int, ventana: int, dt: float, horizonte: float, **_):
        self.n, self.v, self.dt, self.h = n, ventana, dt, horizonte
        self.buf = []
        x = (np.arange(ventana) - (ventana - 1)) * dt  # 0 en la muestra actual
        self.x = x
        self.xm = x.mean()
        self.sxx = ((x - self.xm) ** 2).sum()

    def paso(self, y):
        self.buf.append(np.asarray(y, dtype=float))
        if len(self.buf) > self.v:
            self.buf.pop(0)
        if len(self.buf) < self.v:
            nan = np.full(self.n, np.nan)
            return nan, nan.copy(), nan.copy()
        Y = np.stack(self.buf, axis=1)  # (n, v)
        ym = Y.mean(axis=1)
        pend = ((Y - ym[:, None]) * (self.x - self.xm)[None, :]).sum(axis=1) / self.sxx
        est = ym + pend * (0.0 - self.xm)  # valor de la recta en la muestra actual
        return est, pend, est + self.h * pend


class FiltroKalman:
    """C y CO: estado [Gs, s, Gi, n], con n el ruido AR(1) del sensor como un estado más.

    Gs sigue una tendencia lineal local (s es la pendiente, con ruido de proceso q),
    Gi sigue a Gs con la difusión de primer orden y la medición es y = Gi + n.
    El ruido n cumple n[k+1] = phi n[k] + w con phi = ar1^dt y desviación estacionaria
    sigma_medicion (el coeficiente y sigma nominal son propiedades conocidas del sensor).
    r_medicion es la varianza residual (el redondeo de la lectura).
    tau es un escalar (poblacional) o un arreglo (n,) (el real, oráculo).
    """

    def __init__(
        self, n, tau, dt, horizonte, q, sigma_medicion, r_medicion, ar1,
        prior_sd_glucosa, prior_sd_pendiente, **_
    ):
        self.n, self.h = n, horizonte
        taus = np.broadcast_to(np.asarray(tau, dtype=float), (n,))
        phi = ar1**dt
        qn = sigma_medicion**2 * (1.0 - phi**2)

        def completar(f3, q3):
            f = np.zeros((4, 4))
            f[:3, :3] = f3
            f[3, 3] = phi
            qq = np.zeros((4, 4))
            qq[:3, :3] = q3
            qq[3, 3] = qn
            return f, qq

        if np.all(taus == taus[0]):
            f, qd = completar(*discretizar(float(taus[0]), q, dt))
            self.F = f[None, :, :]
            self.Q = qd[None, :, :]
        else:
            fq = [completar(*discretizar(float(t), q, dt)) for t in taus]
            self.F = np.stack([a for a, _ in fq])
            self.Q = np.stack([b for _, b in fq])
        self.R = r_medicion
        self.x = None
        p0 = np.diag([prior_sd_glucosa**2, prior_sd_pendiente**2, prior_sd_glucosa**2,
                      sigma_medicion**2])
        self.P = np.broadcast_to(p0, (n, 4, 4)).copy()

    def paso(self, y):
        y = np.asarray(y, dtype=float)
        if self.x is None:
            self.x = np.stack([y, np.zeros(self.n), y, np.zeros(self.n)], axis=1)
        else:
            self.x = (self.F @ self.x[:, :, None])[:, :, 0]
            self.P = self.F @ self.P @ self.F.transpose(0, 2, 1) + self.Q
        hp = self.P[:, 2, :] + self.P[:, 3, :]  # H P con H = [0, 0, 1, 1]
        s = hp[:, 2] + hp[:, 3] + self.R
        gain = hp / s[:, None]                  # P H' / S, simétrica
        self.x = self.x + gain * (y - self.x[:, 2] - self.x[:, 3])[:, None]
        self.P = self.P - gain[:, :, None] * hp[:, None, :]
        self.P = 0.5 * (self.P + self.P.transpose(0, 2, 1))
        est, pend = self.x[:, 0].copy(), self.x[:, 1].copy()
        return est, pend, est + self.h * pend


class DerivadaDirecta:
    """D: Gs = G[k] + tau (G[k] - G[k-1]) / dt con lecturas crudas."""

    def __init__(self, n: int, tau: float, dt: float, horizonte: float, **_):
        self.n, self.tau, self.dt, self.h = n, tau, dt, horizonte
        self.prev = None

    def paso(self, y):
        y = np.asarray(y, dtype=float)
        if self.prev is None:
            self.prev = y
            nan = np.full(self.n, np.nan)
            return nan, nan.copy(), nan.copy()
        pend = (y - self.prev) / self.dt
        self.prev = y
        est = y + self.tau * pend
        return est, pend, est + self.h * pend


def crear_algoritmos(n: int, tau_real, p: dict) -> dict:
    """Los cinco algoritmos para n noches. tau_real (n,) solo lo usa el oráculo."""
    a = p["algoritmos"]
    dt = p["paso_muestreo_min"]
    h = a["horizonte_proyeccion"]
    k = a["kalman"]
    tau = a["tau_poblacional"]
    kal = {
        "dt": dt,
        "horizonte": h,
        "q": k["q_pendiente"],
        "sigma_medicion": k["sigma_medicion"],
        "r_medicion": k["r_medicion"],
        "ar1": p["sensor"]["ar1_coef"],
        "prior_sd_glucosa": k["prior_sd_glucosa"],
        "prior_sd_pendiente": k["prior_sd_pendiente"],
    }
    return {
        "A": CGMSimple(n),
        "B": ProyeccionLineal(n, a["B_ventana_puntos"], dt, h),
        "C": FiltroKalman(n, tau, **kal),
        "CO": FiltroKalman(n, np.asarray(tau_real, dtype=float), **kal),
        "D": DerivadaDirecta(n, tau, dt, h),
    }


def correr(lecturas: np.ndarray, tau_real, p: dict) -> dict:
    """Ejecuta los algoritmos sobre lecturas (n, K) ya registradas. Útil en pruebas."""
    n, K = lecturas.shape
    algs = crear_algoritmos(n, tau_real, p)
    out = {nom: {c: np.empty((n, K)) for c in ("est", "pend", "proy")} for nom in algs}
    for k in range(K):
        for nom, a in algs.items():
            e, d, pr = a.paso(lecturas[:, k])
            out[nom]["est"][:, k], out[nom]["pend"][:, k], out[nom]["proy"][:, k] = e, d, pr
    return out


def senal_alarma(nombre: str, est, proy):
    """Señal que se compara con el umbral de alarma: B usa la proyección, el resto la estimación."""
    return proy if nombre == "B" else est
