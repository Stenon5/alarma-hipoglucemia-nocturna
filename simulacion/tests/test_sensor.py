import numpy as np

from alarma_nocturna import parametros, sensor


def test_difusion_reproduce_el_escalon():
    tau, dt = 7.0, 0.01
    t = np.arange(0, 60, dt)
    G = np.full(len(t), 200.0)  # la sangre salta a 200 y el sensor parte de 100
    Gi = sensor.difusion_exacta(G, tau, dt, Gi0=100.0)
    esperado = 100.0 + 100.0 * (1.0 - np.exp(-t / tau))
    assert np.abs(Gi - esperado).max() < 1e-9


def test_difusion_parte_del_equilibrio():
    Gi = sensor.difusion_exacta(np.full(50, 123.0), 7.0, 1.0)
    assert np.allclose(Gi, 123.0)


def test_difusion_exacta_en_rampa():
    # Para G = a + b t y Gi(0) = a: Gi = a + b (t - tau (1 - e^(-t/tau)))
    tau, b, a = 7.0, -1.5, 150.0
    t = np.arange(0, 120.0)
    Gi = sensor.difusion_exacta(a + b * t, tau, 1.0)
    esperado = a + b * (t - tau * (1 - np.exp(-t / tau)))
    assert np.abs(Gi - esperado).max() < 1e-9


def test_ruido_ar1_estacionario_y_artefacto(p):
    n = 4000
    s = sensor.generar_sensor(n, parametros.semilla(3, 2), parametros.semilla(3, 3), p)
    e = s.ruido_unit
    assert abs(e.std() - 1.0) < 0.02
    assert abs(np.corrcoef(e[:, 100], e[:, 101])[0, 1] - p["sensor"]["ar1_coef"]) < 0.03
    assert s.tau.min() >= 4.8 and s.tau.max() <= 9.8
    prof = s.artefacto.max(axis=1)
    assert abs((prof > 0).mean() - 0.2) < 0.03
    assert prof[prof > 0].min() > 0 and prof.max() <= 50.0
