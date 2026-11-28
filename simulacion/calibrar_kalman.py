"""Afina UNA vez el ruido de proceso q del filtro C en un conjunto de calibración.

Usa una semilla distinta de la de evaluación y el escenario nominal sin suspensión.
Criterio: maximizar el adelanto mediano de la alarma de C (Gs < 70) sujeto a que las
falsas alarmas por noche de C, en todas las noches, no pasen de las de A más 0,05.
Si dos valores empatan en el adelanto, gana el de menos falsas alarmas.
El valor elegido se copia a mano en parametros.yaml y la tabla queda en
results/calibracion_q.md.

    python calibrar_kalman.py
"""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "src"))

from alarma_nocturna import fisiologia, informe, metricas, parametros, sensor, simulacion


def evaluar(res, noches, p):
    """Adelanto mediano de C, % detectado y falsas alarmas por noche de C y de A."""
    m, a = p["metricas"], p["algoritmos"]
    ev_n, ev_t = metricas.eventos(res.G, m["umbral_hipo"], m["evento_min_duracion"])
    out = {}
    for nom in ("A", "C"):
        senal = res.lecturas if nom == "A" else res.est["C"]
        al = metricas.alarmas(senal, a["umbral_alarma"], a["umbral_rearme"])
        lead = metricas.adelantos(ev_n, ev_t, al, res.t_muestras, m["ventana_antes"],
                                  m["ventana_despues"])
        fa = metricas.falsas_alarmas(res.G, al, res.t_muestras, m["falsa_alarma_horizonte"],
                                     m["umbral_hipo"])
        det = ~np.isnan(lead)
        out[nom] = {
            "adelanto": float(np.median(lead[det])) if det.any() else float("nan"),
            "detectados": float(det.mean() * 100),
            "fa": float(fa.mean()),
        }
    return out


def main() -> None:
    p = parametros.cargar()
    ms = p["semilla_calibracion_kalman"]
    n = p["n_noches_calibracion_kalman"]
    noches = fisiologia.generar_noches(n, parametros.semilla(ms, 1), p)
    sens = sensor.generar_sensor(n, parametros.semilla(ms, 2), parametros.semilla(ms, 3), p)
    sigma = p["sensor"]["sigma_nominal"]
    extra = p["algoritmos"]["calibracion_adelanto_max_fa_extra"]
    filas = []
    fa_a = None
    for q in p["algoritmos"]["calibracion_q_grilla"]:
        pq = copy.deepcopy(p)
        pq["algoritmos"]["kalman"]["q_pendiente"] = q
        res = simulacion.simular(noches, sens, "0", pq, sigma, False)
        r = evaluar(res, noches, pq)
        fa_a = r["A"]["fa"]
        filas.append({"q": q, **r["C"], "fa_A": fa_a, "adelanto_A": r["A"]["adelanto"]})
    for f in filas:
        f["cumple"] = f["fa"] <= fa_a + extra
    validos = [f for f in filas if f["cumple"] and not np.isnan(f["adelanto"])]
    mejor = max(validos, key=lambda f: (f["adelanto"], -f["fa"]))
    q_vigente = p["algoritmos"]["kalman"]["q_pendiente"]
    vigente = next(f for f in filas if f["q"] == q_vigente)
    # Solo se reajusta q si el valor vigente deja de cumplir el tope de falsas alarmas
    elegido = vigente if vigente["cumple"] else mejor
    texto = [
        "# Calibración de q del filtro C",
        "",
        f"Conjunto de calibración: {n} noches, semilla {ms}, escenario nominal sin suspensión.",
        (
            "Criterio: máximo adelanto mediano de C sujeto a falsas alarmas por noche de C "
            f"menores o iguales que las de A ({informe.n_(fa_a, 3)}) más {informe.n_(extra, 2)}. "
            "El empate se resuelve por menos falsas alarmas."
        ),
        "",
    ]
    cuerpo = []
    for f in filas:
        marca = ("sí" if f["cumple"] else "no") + (" (vigente)" if f is elegido else "")
        if f is mejor and f is not elegido:
            marca += " (mejor del criterio)"
        cuerpo.append([
            f"{f['q']:g}".replace(".", ","), informe.n_(f["adelanto"], 0),
            informe.n_(f["detectados"], 1), informe.n_(f["fa"], 3), marca,
            informe.n_(f["adelanto_A"], 0),
        ])
    texto.append(informe.tabla(
        ["q", "Adelanto mediano de C (min)", "Detectados (%)",
         "Falsas alarmas por noche de C (todas)", "Cumple el tope",
         "Adelanto mediano de A (min), referencia"], cuerpo))
    coma = lambda v: f"{v:g}".replace(".", ",")
    if vigente["cumple"]:
        texto.append(
            f"\nq vigente en parametros.yaml: {coma(q_vigente)}, cumple el tope. "
            f"El mejor valor por el criterio en este conjunto es {coma(mejor['q'])}. "
            "No se cambia el q vigente porque sigue cumpliendo el tope.\n"
        )
    else:
        texto.append(
            f"\nq vigente: {coma(q_vigente)}, no cumple el tope. Se reajusta a {coma(mejor['q'])}.\n"
        )
    (RAIZ / "results").mkdir(exist_ok=True)
    (RAIZ / "results" / "calibracion_q.md").write_text("\n".join(texto), encoding="utf-8")
    informe.escribir_csv(RAIZ / "results" / "calibracion_q.csv", filas)
    for f in filas:
        print(f"q = {f['q']:<8g} adelanto {f['adelanto']:>5.1f}  FA C {f['fa']:.3f}  "
              f"FA A {f['fa_A']:.3f}  {'cumple' if f['cumple'] else 'no cumple'}")
    print(f"\nq vigente {q_vigente:g}, cumple el tope: {vigente['cumple']}. "
          f"Mejor del criterio: {mejor['q']:g}.")


if __name__ == "__main__":
    main()
