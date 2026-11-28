import copy

import numpy as np
from scipy.integrate import solve_ivp

from alarma_nocturna import fisiologia as F
from alarma_nocturna import metricas, parametros


def _noche(p, Gb=6.75, factor=1.0, G0=None, u=1.0, bolo=0.0, tb=-1, n=1, Mmax=1.0, tau_e=120.0,
           tipo=1):
    f = p["fisiologia"]
    basal = F.basal_correcta(Gb, factor, f)
    return F.Noches(
        tipo=np.full(n, tipo),
        G0=np.full(n, (Gb * f["mmol_a_mg"]) if G0 is None else G0),
        Gb=np.full(n, Gb),
        SI=np.full(n, factor),
        basal=np.full(n, basal),
        u_base=np.full(n, float(u)),
        bolo=np.full(n, float(bolo)),
        t_bolo=np.full(n, tb, dtype=int),
        Mmax=np.full(n, float(Mmax)),
        tau_e=np.full(n, float(tau_e)),
    )


def test_basal_correcta_da_equilibrio_en_Gb(p):
    f = p["fisiologia"]
    for Gb in (6.0, 6.75, 7.5):
        for factor in (0.6, 1.0, 1.6):
            n = _noche(p, Gb, factor)
            G = F.sangre_lazo_abierto(n, p)
            assert np.abs(G - Gb * f["mmol_a_mg"]).max() < 1e-6


def test_equilibrio_analitico_de_Q1(p):
    # En el equilibrio dQ1/dt = 0 y dQ2/dt = 0 con la insulina de la basal correcta
    f = p["fisiologia"]
    n = _noche(p, 6.5, 1.2)
    x = F.estado_inicial(n, f)
    d = F.derivadas(x, n.basal * n.u_base, n.SI, f)
    assert np.abs(d).max() < 1e-8


def test_basal_excesiva_baja_y_converge_a_un_equilibrio(p):
    f = p["fisiologia"]
    q = dict(p)
    q["duracion_min"] = 4000
    n = _noche(p, 6.75, 1.0, u=1.3)
    G = F.sangre_lazo_abierto(n, q)[0]
    assert G[-1] < G[0] - 20
    assert abs(G[-1] - G[-100]) < 0.05  # llegó al equilibrio
    # el equilibrio cumple dQ1/dt = 0
    x = F.estado_inicial(n, f)
    x, _ = F.integrar_minutos(x, 0, 4000, n.u_base, n, f)
    d = F.derivadas(x, n.basal * n.u_base, n.SI, f)
    assert abs(d[0, 0]) < 1e-3


def test_cota_de_hiperglucemia_al_suspender(p):
    ms = 5
    nn = F.generar_noches(300, parametros.semilla(ms, 1), p)
    c = metricas.cota_suspension(nn, p)
    # 120 min sin insulina desde la basal correcta: decenas de mg/dL, no cientos
    assert 5 < c["subida_mediana"] < 60
    assert c["subida_max"] < 80
    # tras reanudar, el máximo de la noche sigue lejos de valores absurdos
    assert c["G_max"] < 400


def test_rk4_coincide_con_solve_ivp(p):
    f = p["fisiologia"]
    D = 200.0
    n = _noche(p, 6.5, 1.3, G0=150.0, u=1.0, bolo=D, tb=0)
    G = F.sangre_lazo_abierto(n, p)[0]

    def rhs(t, x):
        return F.derivadas(x[None, :], n.basal * n.u_base, n.SI, f)[0]

    x0 = F.estado_inicial(n, f)[0]
    x0[2] += D * n.basal[0]
    sol = solve_ivp(rhs, (0, 480), x0, t_eval=np.arange(481), rtol=1e-10, atol=1e-10)
    Gs = sol.y[0] / (f["VG"] * f["peso"]) * f["mmol_a_mg"]
    assert np.abs(Gs - G).max() < 0.05  # error de integración despreciable


def test_piso_numerico(p):
    q = copy.deepcopy(p)
    n = _noche(p, 6.0, 1.0, u=40.0)  # absurdamente fuerte
    G = F.sangre_lazo_abierto(n, q)
    assert G.min() >= p["fisiologia"]["piso_G"] - 1e-9


def test_proporciones_y_rangos(p):
    nn = F.generar_noches(1000, parametros.semilla(1, 1), p)
    assert [(nn.tipo == t).sum() for t in (0, 1, 2, 3)] == [400, 200, 150, 250]
    assert (nn.Mmax[nn.tipo != 3] == 1.0).all()
    c = p["noches"]
    assert nn.Mmax[nn.tipo == 3].min() >= c["Mmax_min"]
    assert nn.Mmax[nn.tipo == 3].max() <= c["Mmax_max"]
    assert nn.tau_e.min() >= 60.0 and nn.tau_e.max() <= 180.0
    assert nn.u_base[nn.tipo != 1].max() == 1.0
    assert (nn.bolo[nn.tipo == 2] > 0).all()
    assert (nn.bolo[nn.tipo != 2] == 0).all()
    assert nn.Gb.min() >= 6.0 and nn.Gb.max() <= 7.5
    assert (nn.basal > 0).all()


def test_ejercicio_con_Mmax_1_es_identico_a_estable(p):
    est = _noche(p, 6.75, 1.1, G0=140.0, tipo=0)
    ej = _noche(p, 6.75, 1.1, G0=140.0, Mmax=1.0, tau_e=90.0, tipo=3)
    assert np.array_equal(F.sangre_lazo_abierto(est, p), F.sangre_lazo_abierto(ej, p))


def test_factor_ejercicio_y_efecto_sobre_glucosa(p):
    ej = _noche(p, 6.75, 1.0, Mmax=3.0, tau_e=100.0, tipo=3)
    assert abs(F.factor_ejercicio(ej, 0.0)[0] - 1.0) < 1e-12
    assert abs(F.factor_ejercicio(ej, 100.0)[0] - (1 + 2 * (1 - np.exp(-1)))) < 1e-12
    assert F.factor_ejercicio(ej, 1e6)[0] > 2.999
    est = _noche(p, 6.75, 1.0, tipo=0)
    g_e = F.sangre_lazo_abierto(ej, p)[0]
    g_s = F.sangre_lazo_abierto(est, p)[0]
    assert g_e[-1] < g_s[-1] - 20  # más sensibilidad con la misma basal: la glucosa baja más
    assert (g_e <= g_s + 1e-9).all()


def test_ejercicio_no_toca_SIE(p):
    # Con la insulina de equilibrio, subir solo SIT y SID debe bajar la producción neta de glucosa
    # sin cambiar x3. Se comprueba que x3 inicial y su ecuación no dependen de Mmax.
    f = p["fisiologia"]
    a = _noche(p, 6.75, 1.0, Mmax=1.0, tipo=3)
    b = _noche(p, 6.75, 1.0, Mmax=3.0, tau_e=60.0, tipo=3)
    xa, xb = F.estado_inicial(a, f), F.estado_inicial(b, f)
    assert np.array_equal(xa, xb)  # t = 0: m(0) = 1
    da = F.derivadas(xa, a.basal, a.SI, f, mex=3.0)
    db = F.derivadas(xa, a.basal, a.SI, f, mex=1.0)
    assert da[0, 7] == db[0, 7]  # dx3/dt no depende del multiplicador
    assert da[0, 5] != db[0, 5] and da[0, 6] != db[0, 6]
