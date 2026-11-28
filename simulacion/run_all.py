"""Corre todo: calibración, fase 1, fase 2, results/ y las 5 figuras.

    python run_all.py
"""

from __future__ import annotations

import copy
import sys
import time
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "src"))

from alarma_nocturna import (
    figuras,
    fisiologia,
    informe,
    metricas,
    parametros,
    sensor,
    simulacion,
)

# Flujos de números aleatorios derivados de la semilla maestra
F_NOCHES, F_SENSOR, F_COMPRESION, F_BOOT, F_EVENTOS, F_FIG, F_TIPO = 1, 2, 3, 4, 5, 6, 7


def nombre_tau(t: float) -> str:
    return f"{t:g}".replace(".", "p")


def main() -> None:
    t0 = time.time()
    p = parametros.cargar()
    ms = p["semilla_maestra"]
    n = p["n_noches"]
    res_dir, fig_dir = RAIZ / "results", RAIZ / "figuras"
    res_dir.mkdir(exist_ok=True)
    fig_dir.mkdir(exist_ok=True)
    fuentes = figuras.configurar_fuentes()

    noches = fisiologia.generar_noches(n, parametros.semilla(ms, F_NOCHES), p)
    sens = sensor.generar_sensor(
        n, parametros.semilla(ms, F_SENSOR), parametros.semilla(ms, F_COMPRESION), p
    )
    idx = metricas.indices_bootstrap(n, p["n_remuestreos_bootstrap"], parametros.semilla(ms, F_BOOT))
    rng_ev = parametros.semilla(ms, F_EVENTOS)
    B = p["n_remuestreos_bootstrap"]
    md: list[str] = []

    # ------------------------------------------------------------ fase 2 política 0 = fase 1 nominal
    esc = p["escenarios"]
    sig_nom = esc["nominal"]["sigma"]

    # ------------------------------------------------------------ fase 1
    print("Fase 1: escenarios")
    f1_res, f1_met = {}, {}
    for nombre, c in esc.items():
        r = simulacion.simular(noches, sens, "0", p, c["sigma"], c["compresion"])
        f1_res[nombre] = r
        f1_met[nombre] = metricas.fase1(r, noches, p, idx, rng_ev)
        informe.csv_fase1(res_dir / f"fase1_{nombre}.csv", f1_met[nombre], nombre)

    print("Fase 1: barrido de tau real")
    tau_met = {}
    for tau in p["tau_barrido"]:
        r = simulacion.simular(noches, sens, "0", p, sig_nom, False, tau_real=tau)
        tau_met[tau] = metricas.fase1(r, noches, p, idx, rng_ev)
        informe.csv_fase1(res_dir / f"fase1_tau_{nombre_tau(tau)}.csv", tau_met[tau],
                          f"tau_{tau:g}")

    # ------------------------------------------------------------ calibración del generador
    cal = metricas.calibracion_lazo_abierto(f1_res["nominal"].G, noches.tipo, p)

    # ------------------------------------------------------------ fase 2
    print("Fase 2: políticas")
    f2_sim, f2_noche, f2_res = {}, {}, {}
    for pol in simulacion.POLITICAS:
        r = simulacion.simular(noches, sens, pol, p, sig_nom, False)
        f2_sim[pol] = r
        f2_noche[pol] = metricas.fase2_por_noche(r, p)
    for pol in simulacion.POLITICAS:
        base = None if pol == "0" else f2_noche["0"]
        f2_res[pol] = metricas.fase2_resumen(f2_noche[pol], base, idx)
        informe.csv_fase2(res_dir / f"fase2_{pol}.csv", pol, f2_res[pol])
        informe.csv_noches_fase2(res_dir / f"fase2_{pol}_noches.csv", noches, f2_noche[pol])
    idx_tipo = metricas.indices_por_tipo(noches.tipo, B, parametros.semilla(ms, F_TIPO))
    f2_tipo = {}
    for pol in simulacion.POLITICAS:
        base = None if pol == "0" else f2_noche["0"]
        f2_tipo[pol] = metricas.fase2_resumen_por_tipo(f2_noche[pol], base, noches.tipo, idx_tipo)
        filas = []
        for t, d in f2_tipo[pol].items():
            for k, v in d.items():
                filas.append({"politica": pol, "tipo": fisiologia.NOMBRES_TIPO[t],
                              "metrica": k, **v})
        informe.escribir_csv(res_dir / f"fase2_{pol}_por_tipo.csv", filas)
    n_por_tipo = {t: int((noches.tipo == t).sum()) for t in fisiologia.NOMBRES_TIPO}
    # La política 0 de la fase 2 es la misma corrida de la fase 1 nominal
    assert np.array_equal(f2_sim["0"].G, f1_res["nominal"].G)

    # ------------------------------------------------------------ resumen.md
    md.append("# Resultados de la simulación\n")
    md.append(
        f"Semilla maestra {ms}, N = {n} noches por escenario, {B} remuestreos bootstrap. "
        "Todos los intervalos son IC 95 % por percentil, remuestreando noches "
        "(o eventos para las medianas). Las diferencias están emparejadas por noche.\n"
    )
    md.append("## Calibración del generador en bucle abierto\n")
    md.append(informe.tabla_calibracion(cal, p))
    md.append(f"Cumple los criterios: {'sí' if cal['cumple'] else 'no'}.\n")
    cota = metricas.cota_suspension(noches, p)
    gmax_corrida = max(float(f2_sim[q].G.max()) for q in f2_sim)
    md.append("### Cota de hiperglucemia al suspender la bomba\n")
    md.append(
        "Cada noche parte en equilibrio con la basal correcta, se suspende 120 min y luego se "
        "reanuda la basal hasta las 07:00 (sin bolo).\n"
    )
    md.append(informe.tabla(
        ["Estadístico", "Resultado (mg/dL)"],
        [
            ["Subida a los 120 min de suspensión, mediana", informe.n_(cota["subida_mediana"], 1)],
            ["Subida a los 120 min, percentil 90", informe.n_(cota["subida_p90"], 1)],
            ["Subida a los 120 min, máxima", informe.n_(cota["subida_max"], 1)],
            ["Subida máxima posterior (hasta las 07:00), mediana",
             informe.n_(cota["pico_mediana"], 1)],
            ["Subida máxima posterior, máxima de las noches", informe.n_(cota["pico_max"], 1)],
            ["Glucosa máxima de esa prueba", informe.n_(cota["G_max"], 0)],
            ["Glucosa máxima de toda la fase 2 (las 3 políticas)", informe.n_(gmax_corrida, 0)],
        ]))
    md.append("")
    md.append("## Fase 1: detección sin suspensión\n")
    for nombre, c in esc.items():
        f = f1_met[nombre]
        md.append(f"### Escenario {nombre} (σ = {informe.n_(c['sigma'], 0)} mg/dL, "
                  f"compresión {'sí' if c['compresion'] else 'no'})\n")
        md.append(f"Eventos de hipoglucemia (sangre < 70 por 15 min o más): {f['A']['n_eventos']}.\n")
        md.append(informe.tabla_fase1(f))
        md.append("\nCon intervalos de confianza:\n")
        md.append(informe.tabla_ic_fase1(f))
        md.append("\nDiferencias contra A:\n")
        md.append(informe.tabla_dif_fase1(f))
        md.append("")
    md.append("### Barrido de τ real (σ = 5 mg/dL, sin compresión)\n")
    filas = []
    for tau, f in tau_met.items():
        for nom in ("A", "C", "CO"):
            d = f[nom]
            adel = (f"{informe.n_(d['adelanto_mediana'], 0)} [{informe.n_(d['adelanto_q1'], 0)}"
                    f" a {informe.n_(d['adelanto_q3'], 0)}]")
            filas.append([
                informe.n_(tau, 1), informe.NOMBRE_ALG[nom],
                informe.n_(d["detectados_pct"], 1), adel,
                informe.n_(d["fa_todas_media"], 3), informe.n_(d["mard_pct"], 2),
                informe.n_(d["sesgo_caida_pct"], 1), informe.n_(d["sesgo_caida1_pct"], 1),
            ])
    md.append(informe.tabla(
        ["τ real (min)", "Algoritmo", "Detectados (%)", "Adelanto mediano [Q1 a Q3]",
         "Falsas alarmas por noche", "MARD (%)", "Sesgo, caída > 2 (%)",
         "Sesgo, caída > 1 (%)"], filas))
    md.append("\nDiferencia C menos A en el barrido de τ real:\n")
    filas = []
    for tau, f in tau_met.items():
        d = f["C"]
        filas.append([informe.n_(tau, 1),
                      informe.ic(d["dif_adelanto_mediana"], d["dif_adelanto_lo"],
                                 d["dif_adelanto_hi"], 1),
                      informe.ic(d["dif_mard"], d["dif_mard_lo"], d["dif_mard_hi"], 2)])
    md.append(informe.tabla(
        ["τ real (min)", "Adelanto en min, mediana de diferencias [IC 95 %]",
         "MARD, puntos porcentuales [IC 95 %]"], filas))

    md.append("\n## Fase 2: suspensión en bucle cerrado (escenario nominal)\n")
    md.append("Media [IC 95 %] y desviación estándar por política:\n")
    md.append(informe.tabla_fase2(f2_res))
    md.append("\nDiferencias contra la política 0, emparejadas por noche:\n")
    md.append(informe.tabla_dif_fase2(f2_res))
    md.append("\n### Fase 2 por tipo de noche, con diferencias emparejadas contra la política 0\n")
    md.append(informe.tabla_fase2_por_tipo(f2_tipo, n_por_tipo))
    md.append("\n### Glucosa a las 07:00 por tipo de noche (solo descriptivo)\n")
    nombres_tipo = fisiologia.NOMBRES_TIPO
    filas = []
    for pol in simulacion.POLITICAS:
        r = f2_sim[pol]
        for tp in nombres_tipo:
            sel = noches.tipo == tp
            g = r.G[sel, 480]
            minsusp = (r.u[sel] == 0).sum(axis=1)
            filas.append([
                informe.NOMBRE_POL[pol], nombres_tipo[tp],
                informe.n_((r.G[sel].min(axis=1) < 70).mean() * 100, 1),
                informe.n_(minsusp.mean(), 1),
                " / ".join(informe.n_(v, 0) for v in np.percentile(g, [10, 50, 90])),
                informe.n_(g.max(), 0),
                informe.n_((g > 180).mean() * 100, 1),
            ])
    md.append(informe.tabla(
        ["Política", "Tipo de noche", "Noches con sangre < 70 (%)", "Minutos de suspensión",
         "Glucosa a las 07:00, P10 / mediana / P90", "Máxima a las 07:00",
         "Noches > 180 a las 07:00 (%)"], filas))
    md.append(
        "\nSensibilidad al ruido de proceso q del filtro C "
        "(solo informativa, sobre el conjunto de evaluación, no se usó para ajustar):\n"
    )
    filas = []
    for q in p["algoritmos"]["calibracion_q_grilla"]:
        pq = copy.deepcopy(p)
        pq["algoritmos"]["kalman"]["q_pendiente"] = q
        r = simulacion.simular(noches, sens, "0", pq, sig_nom, False)
        f = metricas.fase1(r, noches, pq, idx, parametros.semilla(ms, F_EVENTOS))["C"]
        filas.append([
            f"{q:g}".replace(".", ","), informe.n_(f["detectados_pct"], 1),
            informe.n_(f["adelanto_mediana"], 0), informe.n_(f["fa_todas_media"], 3),
            informe.n_(f["mard_pct"], 2),
        ])
    md.append(informe.tabla(
        ["q", "Detectados (%)", "Adelanto mediano (min)", "Falsas alarmas por noche (todas)",
         "MARD (%)"], filas))
    cn = RAIZ / "results" / "calibracion_noches.md"
    if cn.exists():
        md.append("\n" + cn.read_text(encoding="utf-8").replace("# Calibración", "### Calibración", 1))
    cq = RAIZ / "results" / "calibracion_q.md"
    if cq.exists():
        md.append("\n" + cq.read_text(encoding="utf-8").replace("# Calibración", "### Calibración", 1))
    md.append(f"\nFuentes usadas en las figuras: {fuentes['titulos_ejes']} y "
              f"{fuentes['anotaciones']}.\n")
    tiempo = time.time() - t0

    # ------------------------------------------------------------ figuras
    print("Figuras")
    nom = f1_met["nominal"]
    r_nom = f1_res["nominal"]
    i1, dif1 = figuras.elegir_noche_f1(r_nom, noches, nom["_leads"], nom["_eventos"], p)
    figuras.f1_una_noche(r_nom, noches, i1, fig_dir / "f1-una-noche.png", p, ms, n)
    figuras.f2_adelanto_falsas(nom, fig_dir / "f2-adelanto-y-falsas-alarmas.png", ms, n,
                               parametros.semilla(ms, F_FIG))
    figuras.f3_tau(tau_met, (p["sensor"]["tau_real_min"], p["sensor"]["tau_real_max"]),
                   fig_dir / "f3-tau-real.png", ms, n)
    i4 = figuras.elegir_noche_f4(f2_sim["0"], f2_sim["B"], f2_sim["C"], noches,
                                 fisiologia.TIPO_EJERCICIO)
    figuras.f4_suspension(f2_sim["0"], f2_sim["B"], f2_sim["C"], noches, i4,
                          fig_dir / "f4-suspension-una-noche.png", ms, n)
    figuras.f5_resumen(f2_res, fig_dir / "f5-resumen-suspension.png", ms, n)
    md.append(f"Noche de la figura 1: índice {i1}, C menos A = {dif1:.0f} min. "
              f"Noche de la figura 4: índice {i4}.\n")
    tiempo = time.time() - t0
    md.append(f"Tiempo de corrida: {tiempo:.0f} s.\n")
    (res_dir / "resumen.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Listo en {tiempo:.0f} s. Calibración cumple: {cal['cumple']}")


if __name__ == "__main__":
    main()
