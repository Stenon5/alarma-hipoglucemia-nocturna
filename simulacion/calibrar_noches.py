"""Grilla de calibración del generador de noches en bucle abierto (sin suspensión).

Busca el rango (a, b) de Mmax (multiplicador del ejercicio sobre SIT y SID) que cumple,
sobre todas las noches no estables: entre 40 % y 70 % baja de 70, nadir mediano de las
que bajan entre 45 y 60, y mediana de su pendiente máxima de caída entre 0,5 y 2 mg/dL/min.
Elige la combinación con mayor margen relativo. El resultado se copia a mano en
parametros.yaml y la tabla queda en results/calibracion_noches.md.

    python calibrar_noches.py
"""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "src"))

from alarma_nocturna import fisiologia, informe, parametros

A_GRILLA = [1.0, 1.2, 1.5, 1.8, 2.0, 2.5]
B_GRILLA = [2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0]


def estadisticos(G: np.ndarray, tipo: np.ndarray, p: dict) -> dict:
    umb = p["metricas"]["umbral_hipo"]
    m = tipo > 0
    baja = (G < umb).any(axis=1)
    pend = -np.diff(G, axis=1).min(axis=1)
    c = p["calibracion_exigida"]
    frac = float(baja[m].mean())
    nadir = float(np.median(G.min(axis=1)[m & baja]))
    pm = float(np.median(pend[m & baja]))
    margen = min(
        (frac - c["frac_bajan_min"]) / (c["frac_bajan_max"] - c["frac_bajan_min"]),
        (c["frac_bajan_max"] - frac) / (c["frac_bajan_max"] - c["frac_bajan_min"]),
        (nadir - c["nadir_mediano_min"]) / (c["nadir_mediano_max"] - c["nadir_mediano_min"]),
        (c["nadir_mediano_max"] - nadir) / (c["nadir_mediano_max"] - c["nadir_mediano_min"]),
        (pm - c["pendiente_max_min"]) / (c["pendiente_max_max"] - c["pendiente_max_min"]),
        (c["pendiente_max_max"] - pm) / (c["pendiente_max_max"] - c["pendiente_max_min"]),
    )
    out = {"frac": frac, "nadir": nadir, "pendiente": pm, "margen": float(margen)}
    for t in fisiologia.NOMBRES_TIPO:
        if t:
            out[f"frac_{t}"] = float(baja[tipo == t].mean())
    return out


def main() -> None:
    p = parametros.cargar()
    ms = p["semilla_maestra"]
    n = p["n_noches"]
    filas = []
    for a in A_GRILLA:
        for b in B_GRILLA:
            if b <= a:
                continue
            q = copy.deepcopy(p)
            q["noches"]["Mmax_min"], q["noches"]["Mmax_max"] = a, b
            nn = fisiologia.generar_noches(n, parametros.semilla(ms, 1), q)
            G = fisiologia.sangre_lazo_abierto(nn, q)
            filas.append({"a": a, "b": b, **estadisticos(G, nn.tipo, q)})
    mejor = max(filas, key=lambda f: f["margen"])
    nom = fisiologia.NOMBRES_TIPO
    cuerpo = []
    for f in filas:
        cuerpo.append([
            informe.n_(f["a"], 1), informe.n_(f["b"], 1),
            informe.n_(f["frac"] * 100, 1), informe.n_(f["nadir"], 1),
            informe.n_(f["pendiente"], 2),
            informe.n_(f["frac_3"] * 100, 1), informe.n_(f["frac_2"] * 100, 1),
            informe.n_(f["frac_1"] * 100, 1),
            "cumple" if f["margen"] > 0 else "no",
            "elegido" if f is mejor else "",
        ])
    texto = [
        "# Calibración de Mmax (grilla)",
        "",
        (
            f"Noches no estables sin suspensión, {n} noches, semilla {ms}. "
            f"D en {informe.n_(p['noches']['bolo_min'], 0)} a {informe.n_(p['noches']['bolo_max'], 0)} y "
            f"f en {informe.n_(p['noches']['f_min'], 1)} a {informe.n_(p['noches']['f_max'], 1)}, "
            "sin cambios. "
            "Exigido: 40 a 70 % bajan de 70, nadir mediano de 45 a 60 mg/dL "
            "y pendiente máxima mediana de 0,5 a 2 mg/dL/min (entre las que bajan). "
            "El elegido es el de mayor margen relativo."
        ),
        "",
        informe.tabla(
            ["a", "b", "Bajan de 70 (%)", "Nadir mediano (mg/dL)", "Pendiente máxima (mg/dL/min)",
             f"% baja, {nom[3]}", f"% baja, {nom[2]}", f"% baja, {nom[1]}", "Criterios", "Nota"],
            cuerpo),
        "",
        f"Elegido: a = {informe.n_(mejor['a'], 1)} y b = {informe.n_(mejor['b'], 1)}.",
    ]
    (RAIZ / "results").mkdir(exist_ok=True)
    (RAIZ / "results" / "calibracion_noches.md").write_text("\n".join(texto), encoding="utf-8")
    for f in filas:
        print(f"a={f['a']:<4} b={f['b']:<4} baja {f['frac']:.3f} nadir {f['nadir']:.1f} "
              f"pend {f['pendiente']:.2f} ej {f['frac_3']:.2f} margen {f['margen']:+.3f}")
    print(f"\nElegido a = {mejor['a']}, b = {mejor['b']}. Copiar en parametros.yaml.")


if __name__ == "__main__":
    main()
