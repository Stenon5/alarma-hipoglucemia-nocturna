"""Escritura de results/: csv por escenario y política, y resumen.md con todas las tablas."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from . import algoritmos as alg

NOMBRE_ALG = {
    "A": "A CGM simple",
    "B": "B proyección del CGM",
    "C": "C nuestro",
    "CO": "C-oráculo",
    "D": "D derivada directa",
}
NOMBRES_TIPO = {0: "estable", 1: "basal excesiva", 2: "bolo", 3: "después de ejercicio"}
NOMBRE_POL = {"0": "0 sin suspensión", "B": "B proyección del CGM", "C": "C nuestro"}


def n_(x, d: int = 1) -> str:
    """Número con coma decimal para los textos. NaN se escribe como n/d."""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "n/d"
    return f"{x:.{d}f}".replace(".", ",")


def ic(mu, lo, hi, d: int = 1) -> str:
    return f"{n_(mu, d)} [{n_(lo, d)} a {n_(hi, d)}]"


def escribir_csv(ruta: Path, filas: list[dict]):
    cols = list(filas[0].keys())
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for fila in filas:
            w.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in fila.items()})


def csv_fase1(ruta: Path, f1: dict, escenario: str):
    filas = []
    for nom in alg.NOMBRES:
        fila = {"escenario": escenario, "algoritmo": nom}
        fila.update({k: v for k, v in f1[nom].items()})
        filas.append(fila)
    # columnas homogéneas: A no tiene diferencias contra sí misma
    cols = []
    for f in filas:
        for k in f:
            if k not in cols:
                cols.append(k)
    filas = [{c: f.get(c, "") for c in cols} for f in filas]
    escribir_csv(ruta, filas)


def csv_fase2(ruta: Path, pol: str, resumen: dict):
    filas = []
    for k, v in resumen.items():
        fila = {"politica": pol, "metrica": k}
        fila.update(v)
        filas.append(fila)
    cols = []
    for f in filas:
        for k in f:
            if k not in cols:
                cols.append(k)
    escribir_csv(ruta, [{c: f.get(c, "") for c in cols} for f in filas])


def csv_noches_fase2(ruta: Path, noches, por_noche: dict):
    n = noches.n
    filas = []
    for i in range(n):
        fila = {"noche": i, "tipo": int(noches.tipo[i])}
        fila.update({k: float(v[i]) for k, v in por_noche.items()})
        filas.append(fila)
    escribir_csv(ruta, filas)


# ---------------------------------------------------------------- tablas en markdown


def tabla(cabecera: list[str], filas: list[list[str]]) -> str:
    out = ["| " + " | ".join(cabecera) + " |", "|" + "|".join(["---"] * len(cabecera)) + "|"]
    out += ["| " + " | ".join(f) + " |" for f in filas]
    return "\n".join(out) + "\n"


def tabla_fase1(f1: dict) -> str:
    filas = []
    for nom in alg.NOMBRES:
        d = f1[nom]
        filas.append([
            NOMBRE_ALG[nom],
            n_(d["detectados_pct"], 1),
            f"{n_(d['adelanto_mediana'], 0)} [{n_(d['adelanto_q1'], 0)} a {n_(d['adelanto_q3'], 0)}]",
            n_(d["fa_estables_media"], 3),
            n_(d["fa_todas_media"], 3),
            n_(d["mard_pct"], 2),
            n_(d["sesgo_caida_pct"], 1),
            n_(d["sesgo_caida1_pct"], 1),
        ])
    return tabla(
        ["Algoritmo", "Detectados (%)", "Adelanto mediano en min [Q1 a Q3]",
         "Falsas alarmas por noche (estables)", "Falsas alarmas por noche (todas)",
         "MARD (%)", "Sesgo en caída rápida, más de 2 mg/dL/min (%)",
         "Sesgo en caída moderada, más de 1 mg/dL/min (%)"], filas)


def tabla_dif_fase1(f1: dict) -> str:
    filas = []
    for nom in ("B", "C", "CO", "D"):
        d = f1[nom]
        filas.append([
            NOMBRE_ALG[nom],
            (f"{ic(d['dif_adelanto_mediana'], d['dif_adelanto_lo'], d['dif_adelanto_hi'], 1)} "
             f"(n = {d['dif_adelanto_n']})"),
            ic(d["dif_detectados_pct"], d["dif_detectados_lo"], d["dif_detectados_hi"], 1),
            ic(d["dif_fa_todas"], d["dif_fa_todas_lo"], d["dif_fa_todas_hi"], 3),
            ic(d["dif_mard"], d["dif_mard_lo"], d["dif_mard_hi"], 2),
        ])
    return tabla(
        ["Algoritmo menos A", "Adelanto en min, mediana de diferencias [IC 95 %]",
         "Detectados, puntos porcentuales [IC 95 %]",
         "Falsas alarmas por noche [IC 95 %]", "MARD, puntos porcentuales [IC 95 %]"], filas)


def tabla_ic_fase1(f1: dict) -> str:
    filas = []
    for nom in alg.NOMBRES:
        d = f1[nom]
        filas.append([
            NOMBRE_ALG[nom],
            ic(d["detectados_pct"], d["detectados_pct_lo"], d["detectados_pct_hi"], 1),
            ic(d["adelanto_mediana"], d["adelanto_mediana_lo"], d["adelanto_mediana_hi"], 1),
            f"{ic(d['fa_todas_media'], d['fa_todas_lo'], d['fa_todas_hi'], 3)} (sd {n_(d['fa_todas_sd'], 3)})",
            f"{ic(d['mard_pct'], d['mard_lo'], d['mard_hi'], 2)} (sd {n_(d['mard_sd'], 2)})",
            (f"{ic(d['sesgo_caida_pct'], d['sesgo_caida_lo'], d['sesgo_caida_hi'], 1)} "
             f"(n = {d['n_muestras_caida']})"),
            (f"{ic(d['sesgo_caida1_pct'], d['sesgo_caida1_lo'], d['sesgo_caida1_hi'], 1)} "
             f"(n = {d['n_muestras_caida1']})"),
        ])
    return tabla(
        ["Algoritmo", "Detectados (%) [IC 95 %]", "Adelanto mediano en min [IC 95 %]",
         "Falsas alarmas por noche, todas [IC 95 %]", "MARD (%) [IC 95 %]",
         "Sesgo con caída de más de 2 mg/dL/min (%) [IC 95 %]",
         "Sesgo con caída de más de 1 mg/dL/min (%) [IC 95 %]"], filas)


ETIQ_F2 = [
    ("hipo70", "Noches con sangre < 70 (%)", 100.0, 1),
    ("hipo60", "Noches con sangre ≤ 60 (%)", 100.0, 1),
    ("cgm60", "Noches con CGM ≤ 60 (%)", 100.0, 1),
    ("min70", "Minutos < 70 por noche", 1.0, 1),
    ("min54", "Minutos < 54 por noche", 1.0, 1),
    ("nadir", "Nadir (mg/dL)", 1.0, 1),
    ("min_suspension", "Minutos de suspensión por noche", 1.0, 1),
    ("G480", "Glucosa a las 07:00 (mg/dL)", 1.0, 1),
    ("alto180", "Noches > 180 a las 07:00 (%)", 100.0, 1),
    ("alarma_C70", "Noches con Gs de C < 70, sonaría la alarma (%)", 100.0, 1),
]


def tabla_fase2(res: dict) -> str:
    """res: {política: fase2_resumen}. Media [IC 95 %] y sd por política."""
    pols = list(res)
    filas = []
    for k, etiqueta, esc, d in ETIQ_F2:
        fila = [etiqueta]
        for q in pols:
            v = res[q][k]
            fila.append(f"{ic(v['media'] * esc, v['lo'] * esc, v['hi'] * esc, d)} (sd {n_(v['sd'] * esc, d)})")
        filas.append(fila)
    return tabla(["Métrica"] + [NOMBRE_POL[q] for q in pols], filas)


def tabla_dif_fase2(res: dict) -> str:
    pols = [q for q in res if q != "0"]
    filas = []
    for k, etiqueta, esc, d in ETIQ_F2:
        fila = [etiqueta]
        for q in pols:
            v = res[q][k]
            fila.append(ic(v["dif"] * esc, v["dif_lo"] * esc, v["dif_hi"] * esc, d))
        filas.append(fila)
    return tabla(["Métrica"] + [f"{NOMBRE_POL[q]} menos 0" for q in pols], filas)


def tabla_calibracion(c: dict, p: dict) -> str:
    e = p["calibracion_exigida"]
    filas = [
        ["Noches no estables con sangre < 70 (%)", n_(c["frac_bajan"] * 100, 1),
         f"{n_(e['frac_bajan_min'] * 100, 0)} a {n_(e['frac_bajan_max'] * 100, 0)}"],
        ["Nadir mediano de las que bajan (mg/dL)", n_(c["nadir_mediano_bajan"], 1),
         f"{n_(e['nadir_mediano_min'], 0)} a {n_(e['nadir_mediano_max'], 0)}"],
        ["Pendiente máxima de caída, mediana de las que bajan (mg/dL/min)",
         n_(c["pend_max_mediana_bajan"], 2),
         f"{n_(e['pendiente_max_min'], 1)} a {n_(e['pendiente_max_max'], 1)}"],
        ["Pendiente máxima, mediana de todas las no estables (mg/dL/min)",
         n_(c["pend_max_mediana_todas"], 2), "informativa"],
        ["Noches con caída máxima mayor que 2 mg/dL/min", str(c["noches_caida_mayor_2"]),
         "informativa"],
    ]
    out = tabla(["Estadístico", "Resultado", "Exigido"], filas)
    por = []
    for t, d in c["por_tipo"].items():
        por.append([
            NOMBRES_TIPO[t], str(d["n"]), n_(d["frac_bajan"] * 100, 1),
            n_(d["nadir_mediano_bajan"], 1), n_(d["pend_max_mediana_bajan"], 2),
            n_(d["pend_max_mediana_tipo"], 2),
        ])
    out += "\nPor tipo de noche:\n\n"
    out += tabla(
        ["Tipo de noche", "Noches", "Bajan de 70 (%)", "Nadir mediano de las que bajan (mg/dL)",
         "Pendiente máxima mediana de las que bajan (mg/dL/min)",
         "Pendiente máxima mediana de todas (mg/dL/min)"], por)
    return out


ETIQ_F2_TIPO = [
    ("hipo70", "Noches con sangre < 70 (%)", 100.0, 1),
    ("min70", "Minutos < 70 por noche", 1.0, 1),
    ("min54", "Minutos < 54 por noche", 1.0, 1),
    ("alarma_C70", "Noches con Gs de C < 70, sonaría la alarma (%)", 100.0, 1),
    ("min_suspension", "Minutos de suspensión por noche", 1.0, 1),
]


def tabla_fase2_por_tipo(res_tipo: dict, n_por_tipo: dict) -> str:
    """res_tipo: {política: {tipo: fase2_resumen}}. Una tabla por tipo de noche."""
    out = []
    for t, nombre in NOMBRES_TIPO.items():
        out.append(f"#### Noches de tipo {nombre} (N = {n_por_tipo[t]})\n")
        filas = []
        for k, etiqueta, esc, d in ETIQ_F2_TIPO:
            fila = [etiqueta]
            for q in res_tipo:
                v = res_tipo[q][t][k]
                fila.append(ic(v["media"] * esc, v["lo"] * esc, v["hi"] * esc, d))
            for q in res_tipo:
                if q != "0":
                    v = res_tipo[q][t][k]
                    fila.append(ic(v["dif"] * esc, v["dif_lo"] * esc, v["dif_hi"] * esc, d))
            filas.append(fila)
        cab = ["Métrica"] + [NOMBRE_POL[q] for q in res_tipo]
        cab += [f"{NOMBRE_POL[q]} menos 0" for q in res_tipo if q != "0"]
        out.append(tabla(cab, filas))
    return "\n".join(out)
