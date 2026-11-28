import numpy as np

from alarma_nocturna import fisiologia, metricas, parametros, sensor, simulacion


def _simular(p, n, pol="0", sigma=5.0):
    ms = 99
    noches = fisiologia.generar_noches(n, parametros.semilla(ms, 1), p)
    sens = sensor.generar_sensor(n, parametros.semilla(ms, 2), parametros.semilla(ms, 3), p)
    return noches, simulacion.simular(noches, sens, pol, p, sigma, False)


def test_semilla_fija_reproduce_exactamente(p):
    _, a = _simular(p, 60, "C")
    _, b = _simular(p, 60, "C")
    assert np.array_equal(a.G, b.G)
    assert np.array_equal(a.lecturas, b.lecturas)
    assert np.array_equal(a.u, b.u)


def test_bucle_abierto_no_depende_del_ruido(p):
    n1, a = _simular(p, 60, "0", 3.0)
    _, b = _simular(p, 60, "0", 8.0)
    assert np.array_equal(a.G, b.G)
    assert (a.u == n1.u_base[:, None]).all()


def test_politica_0_no_suspende_y_C_si(p):
    _, r0 = _simular(p, 200, "0")
    _, rc = _simular(p, 200, "C")
    assert (r0.u == 0).sum() == 0
    assert (rc.u == 0).sum() > 0


def test_alarmas_con_histeresis():
    s = np.array([[90.0, 69.0, 65.0, 75.0, 69.0, 85.0, 60.0]])
    al = metricas.alarmas(s, 70.0, 80.0)[0]
    assert list(np.flatnonzero(al)) == [1, 6]  # la bajada en 4 no repite, la de 6 sí


def test_eventos_exigen_15_minutos():
    G = np.full((2, 100), 100.0)
    G[0, 20:34] = 60.0  # 14 min
    G[1, 20:35] = 60.0  # 15 min
    n, t = metricas.eventos(G, 70.0, 15.0)
    assert list(n) == [1] and list(t) == [20.0]


def test_adelanto_y_falsas_alarmas():
    ts = np.arange(0, 100, 5.0)
    G = np.full((1, 101), 100.0)
    G[0, 80:] = 60.0
    al = np.zeros((1, len(ts)), dtype=bool)
    al[0, 14] = True  # t = 70, 10 min antes del cruce
    al[0, 1] = True  # t = 5, falsa y fuera de la ventana
    lead = metricas.adelantos(np.array([0]), np.array([80.0]), al, ts, 60.0, 30.0)
    assert lead[0] == 10.0
    assert metricas.falsas_alarmas(G, al, ts, 30.0, 70.0)[0] == 1
