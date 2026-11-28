"""Figuras del estudio. Ancho 16 cm, 200 dpi, texto de 9 pt o más a ese tamaño."""

from __future__ import annotations

import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np

from . import algoritmos as alg
from . import metricas as M

AZUL = "#004E9A"        # sangre real
GRIS = "#5F7196"        # CGM
VERDE = "#2A9D8F"       # nuestro estimador C
VERDE_CLARO = "#9AD7CF"  # C con tau real
NARANJA = "#D9822B"     # B
GRIS_CLARO = "#D5DCEA"  # guías
GRIS_OSCURO = "#3B4252"  # D
ROJO = "#C0392B"        # solo para marcar problemas
COLOR_ALG = {"A": GRIS, "B": NARANJA, "C": VERDE, "CO": VERDE_CLARO, "D": GRIS_OSCURO}
ETIQ_ALG = {"A": "A", "B": "B", "C": "C", "CO": "C or.", "D": "D"}
COLOR_POL = {"0": GRIS, "B": NARANJA, "C": VERDE}

ANCHO_IN = 16 / 2.54
DPI = 200
PT = 9  # tamaño mínimo de texto
FUENTE_TITULO = "DejaVu Sans"
FUENTE_NOTA = "DejaVu Sans"


def configurar_fuentes() -> dict:
    """Registra Montserrat y Literata si existen y los fija. Si no, usa DejaVu Sans."""
    global FUENTE_TITULO, FUENTE_NOTA
    candidatos = [
        Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts",
        Path("C:/Windows/Fonts"),
        Path.home() / ".fonts",
        Path("/usr/share/fonts"),
    ]
    for d in candidatos:
        if d.is_dir():
            for f in list(d.glob("Montserrat*.ttf")) + list(d.glob("Literata*.ttf")):
                try:
                    fm.fontManager.addfont(str(f))
                except (OSError, RuntimeError):
                    continue
    nombres = {f.name for f in fm.fontManager.ttflist}
    if "Montserrat" in nombres:
        FUENTE_TITULO = "Montserrat"
    if "Literata" in nombres:
        FUENTE_NOTA = "Literata"
    plt.rcParams.update(
        {
            "font.family": FUENTE_TITULO,
            "font.size": PT,
            "axes.titlesize": PT + 1,
            "axes.labelsize": PT,
            "xtick.labelsize": PT,
            "ytick.labelsize": PT,
            "legend.fontsize": PT,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": GRIS,
            "axes.labelcolor": GRIS_OSCURO,
            "xtick.color": GRIS_OSCURO,
            "ytick.color": GRIS_OSCURO,
            "figure.dpi": DPI,
            "savefig.dpi": DPI,
            "axes.unicode_minus": False,
        }
    )
    return {"titulos_ejes": FUENTE_TITULO, "anotaciones": FUENTE_NOTA}


def _nota(fig, texto: str, y: float = 0.012):
    fig.text(0.012, y, texto, ha="left", va="bottom", fontsize=PT, family=FUENTE_NOTA,
             color=GRIS_OSCURO)


def _eje_reloj(ax, dur: int = 480):
    ticks = np.arange(0, dur + 1, 120)
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{((23 * 60 + int(t)) // 60) % 24:02d}:00" for t in ticks])
    ax.set_xlim(0, dur)
    ax.set_xlabel("Hora del reloj")


def _hora(t: float) -> str:
    m = (23 * 60 + int(t)) % 1440
    return f"{m // 60:02d}:{m % 60:02d}"


def _guias(ax, etiquetar: bool = True):
    ax.axhline(70, color=ROJO, ls=":", lw=1.3, zorder=1)
    ax.axhline(80, color=GRIS, ls=":", lw=1.3, zorder=1)
    if etiquetar:
        x = ax.get_xlim()[1]
        ax.text(x, 70, " 70", va="center", ha="left", fontsize=PT, color=ROJO,
                family=FUENTE_NOTA, clip_on=False)
        ax.text(x, 80, " 80", va="center", ha="left", fontsize=PT, color=GRIS,
                family=FUENTE_NOTA, clip_on=False)


def _primera_alarma(res, nombre: str, i: int, p: dict):
    senal = alg.senal_alarma(nombre, res.est[nombre], res.proy[nombre])[i:i + 1]
    al = M.alarmas(senal, p["algoritmos"]["umbral_alarma"], p["algoritmos"]["umbral_rearme"])[0]
    ts = res.t_muestras[al]
    return ts, senal[0][al]


def elegir_noche_f1(res, noches, leads, ev, p):
    """Noche de bolo con la diferencia de adelanto (C menos A) más cercana a su mediana."""
    ev_n, _ = ev
    LA, LC = leads["A"], leads["C"]
    ok = ~np.isnan(LA) & ~np.isnan(LC) & (noches.tipo[ev_n] == 2)
    d = LC - LA
    med = np.median(d[ok])
    cand = np.flatnonzero(ok)
    j = cand[np.argmin(np.abs(d[cand] - med))]
    return int(ev_n[j]), float(d[j])


def f1_una_noche(res, noches, i: int, ruta: Path, p: dict, semilla: int, n: int):
    fig, ax = plt.subplots(figsize=(ANCHO_IN, 3.9))
    t = np.arange(res.G.shape[1])
    ax.plot(t, res.G[i], color=AZUL, lw=2.8, label="Sangre real", zorder=3)
    ax.scatter(res.t_muestras, res.lecturas[i], s=16, color=GRIS, label="Lectura del CGM",
               zorder=4)
    ax.plot(res.t_muestras, res.est["C"][i], color=VERDE, lw=1.9, label="Estimación de C",
            zorder=5)
    lo = min(res.G[i].min(), np.nanmin(res.est["C"][i])) - 6
    hi = max(res.G[i].max(), res.lecturas[i].max()) + 8
    ax.set_ylim(lo, hi)
    _eje_reloj(ax)
    ax.set_ylabel("Glucosa (mg/dL)")
    _guias(ax)
    tA, vA = _primera_alarma(res, "A", i, p)
    tC, vC = _primera_alarma(res, "C", i, p)
    if len(tA):
        ax.scatter(tA[0], vA[0], marker="v", s=95, color=GRIS, edgecolor="white", zorder=6)
        ax.axvline(tA[0], color=GRIS, lw=0.9, ls="--", zorder=1)
    if len(tC):
        ax.scatter(tC[0], vC[0], marker="v", s=95, color=VERDE, edgecolor="white", zorder=6)
        ax.axvline(tC[0], color=VERDE, lw=0.9, ls="--", zorder=1)
    if len(tA) and len(tC):
        dif = int(tA[0] - tC[0])
        txt = f"C avisa {dif} min antes que A" if dif > 0 else (
            f"C avisa {-dif} min después que A" if dif < 0 else "C y A avisan a la vez")
        ax.annotate(txt, xy=(tC[0], vC[0]), xytext=(tA[0] + 25, hi - 0.30 * (hi - lo)),
                    ha="left", va="center", fontsize=PT, family=FUENTE_NOTA, color=GRIS_OSCURO,
                    arrowprops={"arrowstyle": "-", "color": GRIS_OSCURO, "lw": 0.9})
    ax.set_title("Una noche con bolo, sin suspensión", loc="left", fontweight="bold")
    h, l_ = ax.get_legend_handles_labels()
    fig.legend(h, l_, loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 0.075))
    fig.subplots_adjust(left=0.10, right=0.93, top=0.91, bottom=0.30)
    _nota(fig, f"Noche elegida por su adelanto cercano a la mediana, no la mejor.\n"
               f"N = {n} noches, semilla {semilla}. Triángulos: primera alarma.")
    fig.savefig(ruta)
    plt.close(fig)


def f2_adelanto_falsas(f1: dict, ruta: Path, semilla: int, n: int, rng):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(ANCHO_IN, 3.7),
                                 gridspec_kw={"width_ratios": [1.25, 1]})
    leads = f1["_leads"]
    orden = list(alg.NOMBRES)
    a1.axhline(0, color=ROJO, lw=1.0, ls=":", zorder=1)
    for k, nom in enumerate(orden):
        L = leads[nom][~np.isnan(leads[nom])]
        x = k + rng.uniform(-0.28, 0.28, len(L))
        a1.scatter(x, L, s=5, color=COLOR_ALG[nom], alpha=0.35, linewidths=0, zorder=2)
        q1, md, q3 = np.percentile(L, [25, 50, 75])
        a1.vlines(k, q1, q3, color=GRIS_OSCURO, lw=3.0, zorder=4)
        a1.scatter(k, md, s=55, color="white", edgecolor=GRIS_OSCURO, linewidths=1.6, zorder=5)
    a1.set_xticks(range(len(orden)))
    a1.set_xticklabels([ETIQ_ALG[o] for o in orden])
    a1.set_ylabel("Adelanto (min)")
    a1.set_title("Adelanto", loc="left", fontweight="bold")
    vals = [f1[o]["fa_todas_media"] for o in orden]
    err = np.array([[f1[o]["fa_todas_media"] - f1[o]["fa_todas_lo"] for o in orden],
                    [f1[o]["fa_todas_hi"] - f1[o]["fa_todas_media"] for o in orden]])
    a2.bar(range(len(orden)), vals, color=[COLOR_ALG[o] for o in orden], width=0.7,
           yerr=err, error_kw={"ecolor": GRIS_OSCURO, "lw": 1.2, "capsize": 3})
    a2.set_xticks(range(len(orden)))
    a2.set_xticklabels([ETIQ_ALG[o] for o in orden])
    a2.set_ylabel("Falsas alarmas por noche")
    a2.set_title("Falsas alarmas", loc="left", fontweight="bold")
    fig.subplots_adjust(left=0.085, right=0.985, top=0.90, bottom=0.30, wspace=0.28)
    _nota(fig, "A: CGM simple. B: proyección del CGM. C: nuestro. C or.: C con $\\tau$ real. "
               "D: derivada directa.\n"
               "Puntos: eventos detectados, barra gruesa: cuartiles, círculo: mediana.\n"
               "Adelanto positivo es antes del cruce real. Barras de error: IC 95 %.\n"
               f"N = {n} noches, semilla {semilla}.", y=0.01)
    fig.savefig(ruta)
    plt.close(fig)


def f3_tau(barrido: dict, tau_real_rango, ruta: Path, semilla: int, n: int):
    """barrido: {tau: resultado fase1} con A y C."""
    fig, ax = plt.subplots(figsize=(ANCHO_IN, 3.5))
    taus = sorted(barrido)
    ax.axvspan(tau_real_rango[0], tau_real_rango[1], color=GRIS_CLARO, alpha=0.7, zorder=0)
    ax.text((tau_real_rango[0] + tau_real_rango[1]) / 2, 1.0, "Rango medido (Basu 2015)",
            transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=PT,
            family=FUENTE_NOTA, color=GRIS_OSCURO)
    for nom, off in (("A", -0.12), ("C", 0.12)):
        md = np.array([barrido[t][nom]["adelanto_mediana"] for t in taus])
        q1 = np.array([barrido[t][nom]["adelanto_q1"] for t in taus])
        q3 = np.array([barrido[t][nom]["adelanto_q3"] for t in taus])
        x = np.array(taus) + off
        ax.errorbar(x, md, yerr=[md - q1, q3 - md], fmt="o-", color=COLOR_ALG[nom], lw=1.8,
                    capsize=3.5, ms=6, label="A (CGM simple)" if nom == "A" else "C (nuestro)",
                    zorder=3)
    ax.axhline(0, color=ROJO, lw=1.0, ls=":")
    ax.set_xticks(taus)
    ax.set_xticklabels([f"{t:g}".replace(".", ",") for t in taus])
    ax.set_xlabel("$\\tau$ real de la persona (min). C usa siempre 7 min")
    ax.set_ylabel("Adelanto mediano (min)")
    ax.set_title("Efecto del $\\tau$ real", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="upper right")
    fig.subplots_adjust(left=0.10, right=0.97, top=0.91, bottom=0.30)
    _nota(fig, "Barras: cuartiles del adelanto. Adelanto positivo es antes del cruce real.\n"
               f"N = {n} noches por punto, semilla {semilla}.")
    fig.savefig(ruta)
    plt.close(fig)


def elegir_noche_f4(r0, rB, rC, noches, tipo: int):
    """Noche del tipo dado que baja de 70 sin suspensión, con mejora del nadir por C
    (nadir con C menos nadir sin suspensión) cercana a la mediana de ese tipo."""
    base = (noches.tipo == tipo) & (r0.G.min(axis=1) < 70)
    mejora = rC.G.min(axis=1) - r0.G.min(axis=1)
    cand = np.flatnonzero(base)
    med = np.median(mejora[cand])
    return int(cand[np.argmin(np.abs(mejora[cand] - med))])


def f4_suspension(r0, rB, rC, noches, i: int, ruta: Path, semilla: int, n: int):
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(ANCHO_IN, 4.9), sharex=True,
                                 gridspec_kw={"height_ratios": [3.2, 1.2], "hspace": 0.12})
    t = np.arange(r0.G.shape[1])
    a1.plot(t, r0.G[i], color=GRIS, lw=2.2, label="0, sin suspensión")
    a1.plot(t, rB.G[i], color=NARANJA, lw=2.2, label="B")
    a1.plot(t, rC.G[i], color=VERDE, lw=2.2, label="C")
    lo = min(r0.G[i].min(), rB.G[i].min(), rC.G[i].min()) - 6
    hi = max(r0.G[i].max(), rB.G[i].max(), rC.G[i].max()) + 8
    a1.set_ylim(lo, hi)
    a1.set_xlim(0, 480)
    a1.set_ylabel("Glucosa en sangre\n(mg/dL)")
    _guias(a1)
    if noches.tipo[i] == 3:
        a1.text(476, hi - 2, f"Sensibilidad a la insulina hasta ×{noches.Mmax[i]:.1f}, "
                f"τe = {noches.tau_e[i]:.0f} min".replace(".", ","),
                va="top", ha="right", fontsize=PT, family=FUENTE_NOTA, color=GRIS_OSCURO)
        a1.set_title("Una noche después de ejercicio, con suspensión", loc="left",
                     fontweight="bold")
    else:
        tb = int(noches.t_bolo[i])
        a1.axvline(tb, color=GRIS_CLARO, lw=2.0, zorder=0)
        a1.text(tb + 4, hi - 2, f"Bolo de {noches.bolo[i]:.0f} min de basal, {_hora(tb)}",
                va="top", ha="left", fontsize=PT, family=FUENTE_NOTA, color=GRIS_OSCURO)
        a1.set_title("Una noche con bolo, con suspensión", loc="left", fontweight="bold")
    a1.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=0.92,
              loc="lower left", ncol=1)
    # bandas de insulina entregada
    for r, y0, color, nom in ((rB, 1.25, NARANJA, "B"), (rC, 0.0, VERDE, "C")):
        entrega = np.append(r.u[i] > 0, r.u[i][-1] > 0)
        tt = np.arange(len(entrega))
        a2.fill_between(tt, y0, y0 + 0.9, where=~entrega, step="post", color=color, alpha=0.35,
                        lw=0)
        a2.step(tt, y0 + entrega * 0.9, where="post", color=color, lw=1.6)
        a2.text(-8, y0 + 0.45, nom, ha="right", va="center", fontsize=PT, color=color,
                fontweight="bold", clip_on=False)
    a2.set_ylim(-0.15, 2.4)
    a2.set_yticks([])
    a2.spines["left"].set_visible(False)
    a2.set_ylabel("Insulina", labelpad=22)
    _eje_reloj(a2)
    fig.subplots_adjust(left=0.13, right=0.93, top=0.93, bottom=0.225)
    _nota(fig, "Abajo: nivel alto es basal entregada, nivel bajo es insulina suspendida.\n"
               f"Noche representativa de su tipo (mejora cercana a la mediana). N = {n}, semilla {semilla}.")
    fig.savefig(ruta)
    plt.close(fig)


def f5_resumen(res2: dict, ruta: Path, semilla: int, n: int):
    """res2: {politica: fase2_resumen} con claves hipo70, min70, alto180."""
    fig, axs = plt.subplots(1, 3, figsize=(ANCHO_IN, 3.6))
    pols = ["0", "B", "C"]
    cfg = [("hipo70", 100.0, "% de noches"), ("min70", 1.0, "Minutos por noche"),
           ("alto180", 100.0, "% de noches")]
    titulos = ["Sangre < 70", "Tiempo < 70", "> 180 a las 07:00"]
    for ax, (k, esc, yl), tit in zip(axs, cfg, titulos):
        v = np.array([res2[q][k]["media"] for q in pols]) * esc
        lo = np.array([res2[q][k]["lo"] for q in pols]) * esc
        hi = np.array([res2[q][k]["hi"] for q in pols]) * esc
        ax.bar(range(3), v, color=[COLOR_POL[q] for q in pols], width=0.65,
               yerr=[v - lo, hi - v], error_kw={"ecolor": GRIS_OSCURO, "lw": 1.2, "capsize": 3})
        ax.set_xticks(range(3))
        ax.set_xticklabels(pols)
        ax.set_xlabel("Política")
        ax.set_ylabel(yl)
        ax.set_title(tit, loc="left", fontweight="bold", fontsize=PT)
        ax.set_ylim(0, max(max(hi) * 1.12, 5.0))
        if max(hi) == 0:
            ax.text(1, 2.5, "Ninguna noche", ha="center", va="center", fontsize=PT,
                    family=FUENTE_NOTA, color=GRIS_OSCURO)
    fig.subplots_adjust(left=0.085, right=0.99, top=0.90, bottom=0.30, wspace=0.50)
    _nota(fig, "Política 0: sin suspensión. B: suspende con la proyección del CGM. "
               "C: suspende con nuestro estimador.\n"
               f"Barras de error: IC 95 % por bootstrap. N = {n} noches, semilla {semilla}.",
          y=0.012)
    fig.savefig(ruta)
    plt.close(fig)
