import numpy as np

from alarma_nocturna import control


def _correr(p, proy, pend):
    K = proy.shape[1]
    b = control.Bomba(np.ones(proy.shape[0]), p)
    return np.stack([b.decidir(5 * k, proy[:, k], pend[:, k]) for k in range(K)], axis=1)


def _tramos(u):
    """Tramos suspendidos como (inicio, fin, abierto), con abierto si llegan al final."""
    s = (u == 0).astype(int)
    d = np.diff(np.concatenate([[0], s, [0]]))
    ini, fin = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    return [(a, z, z == len(u)) for a, z in zip(ini, fin)]


def test_suspende_y_respeta_minimo_30(p):
    # La proyección sube sobre 80 de inmediato con pendiente positiva
    proy = np.array([[100, 70, 90, 95, 99, 99, 99, 99, 99, 99, 99, 99, 99]], dtype=float)
    pend = np.ones_like(proy)
    u = _correr(p, proy, pend)[0]
    assert u[0] == 1 and u[1] == 0
    largos = [(z - a) * 5 for a, z, abierto in _tramos(u) if not abierto]
    assert largos == [30]  # no reanuda antes de 30 min


def test_no_reanuda_con_pendiente_negativa_hasta_120(p):
    n = 40
    proy = np.full((1, n), 100.0)
    proy[0, 0] = 60.0
    pend = np.full((1, n), -0.5)
    u = _correr(p, proy, pend)[0]
    a, z, _ = _tramos(u)[0]
    assert (z - a) * 5 == 120  # máximo de 120 min
    assert u[z] == 1  # tras reanudar la basal corre al menos un intervalo


def test_todos_los_tramos_entre_30_y_120(p):
    rng = np.random.default_rng(1)
    proy = 80 + 25 * rng.standard_normal((200, 96))
    pend = rng.standard_normal((200, 96))
    u = _correr(p, proy, pend)
    for i in range(200):
        for a, z, abierto in _tramos(u[i]):
            largo = (z - a) * 5
            assert largo <= 120
            if not abierto:
                assert largo >= 30


def test_nan_no_suspende(p):
    proy = np.full((1, 10), np.nan)
    u = _correr(p, proy, proy)[0]
    assert (u == 1).all()
