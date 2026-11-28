import copy

import numpy as np

from alarma_nocturna import algoritmos as alg
from alarma_nocturna import sensor


def _rampa(k=60, pendiente=-1.5, G0=160.0, tau=7.0):
    t1 = np.arange(0, 5 * k + 1)
    G = G0 + pendiente * t1
    Gi = sensor.difusion_exacta(G, tau, 1.0)
    return G[::5][None, :], Gi[::5][None, :]


def test_kalman_sin_ruido_reconstruye_rampa(p):
    q = copy.deepcopy(p)
    q["algoritmos"]["kalman"]["sigma_medicion"] = 0.1
    q["algoritmos"]["kalman"]["q_pendiente"] = 0.01
    G, Gi = _rampa()
    out = alg.correr(Gi, np.array([7.0]), q)
    err = np.abs(out["C"]["est"][0] - G[0])
    assert err[12:].max() < 1.0  # tras el transitorio (60 min)
    assert np.abs(out["C"]["pend"][0][12:] + 1.5).max() < 0.1
    assert np.abs(out["CO"]["est"][0] - G[0])[12:].max() < 1.0


def test_causalidad(p):
    rng = np.random.default_rng(0)
    y1 = np.round(120 + np.cumsum(rng.normal(0, 3, (5, 60)), axis=1))
    y2 = y1.copy()
    k = 30
    y2[:, k + 1:] = np.round(rng.normal(80, 40, (5, 60 - k - 1)))  # futuro distinto
    tau = np.full(5, 7.0)
    o1, o2 = alg.correr(y1, tau, p), alg.correr(y2, tau, p)
    for nom in alg.NOMBRES:
        for c in ("est", "pend", "proy"):
            a = np.nan_to_num(o1[nom][c][:, : k + 1], nan=-1e9)
            b = np.nan_to_num(o2[nom][c][:, : k + 1], nan=-1e9)
            assert np.array_equal(a, b), (nom, c)


def test_B_recta_exacta(p):
    y = (150.0 - 1.0 * 5 * np.arange(20))[None, :]
    out = alg.correr(y, np.array([7.0]), p)["B"]
    assert np.isnan(out["proy"][0, :6]).all()
    assert abs(out["pend"][0, 10] + 1.0) < 1e-9
    assert abs(out["est"][0, 10] - y[0, 10]) < 1e-9
    assert abs(out["proy"][0, 10] - (y[0, 10] - 30.0)) < 1e-9


def test_D_formula(p):
    y = np.array([[100.0, 95.0, 85.0]])
    out = alg.correr(y, np.array([7.0]), p)["D"]["est"][0]
    assert np.isnan(out[0])
    assert abs(out[2] - (85.0 + 7.0 * (85.0 - 95.0) / 5.0)) < 1e-9
