"""Métricas de detección, error de estimación y control, con bootstrap emparejado por noche."""

from __future__ import annotations

import numpy as np

from . import algoritmos as alg
from . import fisiologia

# ---------------------------------------------------------------- alarmas y eventos


def alarmas(senal: np.ndarray, umbral: float, rearme: float) -> np.ndarray:
    """Alarma cuando la señal baja de `umbral`. Se rearma solo al volver a >= `rearme`.

    senal es (n, K). Devuelve una matriz booleana (n, K) con True en el instante de cada alarma.
    Las señales NaN no disparan ni rearman.
    """
    n, K = senal.shape
    armada = np.ones(n, dtype=bool)
    out = np.zeros((n, K), dtype=bool)
    for k in range(K):
        s = senal[:, k]
        dispara = armada & (s < umbral)
        out[:, k] = dispara
        armada = (armada & ~dispara) | (~armada & (s >= rearme))
    return out


def eventos(G: np.ndarray, umbral: float, min_dur: float):
    """Eventos de hipoglucemia: sangre < umbral durante al menos `min_dur` min (rejilla de 1 min).

    Devuelve (noche, t_cruce): el minuto en que la sangre cruza por primera vez el umbral.
    """
    noche, tcruce = [], []
    bajo = G < umbral
    for i in range(G.shape[0]):
        b = bajo[i].astype(np.int8)
        d = np.diff(np.concatenate([[0], b, [0]]))
        ini = np.flatnonzero(d == 1)
        fin = np.flatnonzero(d == -1)
        for a, z in zip(ini, fin):
            if z - a >= min_dur:
                noche.append(i)
                tcruce.append(a)
    return np.array(noche, dtype=int), np.array(tcruce, dtype=float)


def adelantos(ev_noche, ev_t, alarma, t_muestras, antes: float, despues: float) -> np.ndarray:
    """Adelanto (min) = cruce real menos primera alarma en [cruce - antes, cruce + despues].

    Positivo si la alarma llegó antes del cruce. NaN si no hubo alarma en la ventana.
    """
    out = np.full(len(ev_noche), np.nan)
    for j, (i, tc) in enumerate(zip(ev_noche, ev_t)):
        ts = t_muestras[alarma[i] & (t_muestras >= tc - antes) & (t_muestras <= tc + despues)]
        if len(ts):
            out[j] = tc - ts[0]
    return out


def falsas_alarmas(G: np.ndarray, alarma: np.ndarray, t_muestras, horizonte: float,
                   umbral: float) -> np.ndarray:
    """Número de falsas alarmas por noche: sin sangre < umbral en los `horizonte` min siguientes."""
    n = G.shape[0]
    out = np.zeros(n)
    bajo = G < umbral
    for i in range(n):
        for t in t_muestras[alarma[i]]:
            ini = int(t)
            fin = int(min(t + horizonte, G.shape[1] - 1))
            if not bajo[i, ini:fin + 1].any():
                out[i] += 1
    return out


# ---------------------------------------------------------------- error de estimación


def error_estimacion(est: np.ndarray, G: np.ndarray, t_muestras, t_inicio: float,
                     caida_rapida: float):
    """Por noche: MARD (%) y sumas para el sesgo relativo (%) con caída rápida de la sangre.

    Se excluyen las muestras antes de t_inicio. Devuelve (mard_noche, suma_sesgo, cuenta_sesgo).
    """
    Gm = G[:, t_muestras.astype(int)]
    pend = np.gradient(G, axis=1)[:, t_muestras.astype(int)]
    uso = t_muestras >= t_inicio
    rel = (est - Gm) / Gm * 100.0
    mard = np.nanmean(np.abs(rel[:, uso]), axis=1)
    cae = (pend < -caida_rapida) & uso[None, :] & np.isfinite(rel)
    suma = np.where(cae, rel, 0.0).sum(axis=1)
    cuenta = cae.sum(axis=1)
    return mard, suma, cuenta


# ---------------------------------------------------------------- bootstrap


def indices_bootstrap(n: int, B: int, rng: np.random.Generator) -> np.ndarray:
    return rng.integers(0, n, size=(B, n))


def _pct(v):
    return float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))


def ic_media(x: np.ndarray, idx: np.ndarray):
    """(media, lo, hi) de la media con IC 95 % por percentil bootstrap."""
    x = np.asarray(x, dtype=float)
    lo, hi = _pct(x[idx].mean(axis=1))
    return float(x.mean()), lo, hi


def ic_dif_media(x: np.ndarray, y: np.ndarray, idx: np.ndarray):
    """Diferencia de medias x - y emparejada por noche."""
    d = np.asarray(x, dtype=float) - np.asarray(y, dtype=float)
    return ic_media(d, idx)


def ic_razon(num: np.ndarray, den: np.ndarray, idx: np.ndarray):
    """Razón de sumas (media ponderada) con IC bootstrap sobre noches."""
    if den.sum() == 0:
        return float("nan"), float("nan"), float("nan")
    r = num[idx].sum(axis=1) / np.maximum(den[idx].sum(axis=1), 1e-12)
    pt = num.sum() / max(den.sum(), 1e-12)
    lo, hi = _pct(r)
    return float(pt), lo, hi


def ic_mediana(x: np.ndarray, rng: np.random.Generator, B: int):
    """Mediana con IC 95 % bootstrap sobre los elementos (eventos). NaN si x está vacío."""
    x = np.asarray(x, dtype=float)
    if len(x) == 0:
        return np.nan, np.nan, np.nan
    idx = rng.integers(0, len(x), size=(B, len(x)))
    lo, hi = _pct(np.median(x[idx], axis=1))
    return float(np.median(x)), lo, hi


# ---------------------------------------------------------------- fase 1


def calibracion_lazo_abierto(G: np.ndarray, tipo: np.ndarray, p: dict) -> dict:
    """Estadísticos de calibración en bucle abierto sobre todas las noches no estables.

    Además entrega, por tipo de noche, el porcentaje que baja de 70, el nadir mediano y la
    mediana de la pendiente máxima de caída entre las que bajan.
    """
    umb = p["metricas"]["umbral_hipo"]
    m = tipo > 0
    baja = (G < umb).any(axis=1)
    nadir = G.min(axis=1)
    pend_max = -np.diff(G, axis=1).min(axis=1)  # caída máxima, positiva
    out = {
        "frac_bajan": float(baja[m].mean()),
        "nadir_mediano_bajan": float(np.median(nadir[m & baja])),
        "pend_max_mediana_bajan": float(np.median(pend_max[m & baja])),
        "pend_max_mediana_todas": float(np.median(pend_max[m])),
        "noches_caida_mayor_2": int((pend_max > 2).sum()),
    }
    por_tipo = {}
    for t in fisiologia.NOMBRES_TIPO:
        sel = tipo == t
        cae = sel & baja
        por_tipo[t] = {
            "n": int(sel.sum()),
            "frac_bajan": float(baja[sel].mean()),
            "nadir_mediano_bajan": float(np.median(nadir[cae])) if cae.any() else float("nan"),
            "pend_max_mediana_bajan": float(np.median(pend_max[cae])) if cae.any() else float("nan"),
            "pend_max_mediana_tipo": float(np.median(pend_max[sel])),
        }
    out["por_tipo"] = por_tipo
    c = p["calibracion_exigida"]
    out["cumple"] = bool(
        c["frac_bajan_min"] <= out["frac_bajan"] <= c["frac_bajan_max"]
        and c["nadir_mediano_min"] <= out["nadir_mediano_bajan"] <= c["nadir_mediano_max"]
        and c["pendiente_max_min"] <= out["pend_max_mediana_bajan"] <= c["pendiente_max_max"]
    )
    return out


def fase1(res, noches, p: dict, idx: np.ndarray, rng: np.random.Generator) -> dict:
    """Todas las métricas de detección y error para un escenario de la fase 1.

    Devuelve {algoritmo: {métrica: valor}} con A, B, C, CO y D. Las diferencias son
    contra A (la lectura cruda) y están emparejadas por noche o por evento.
    """
    m = p["metricas"]
    a = p["algoritmos"]
    B = p["n_remuestreos_bootstrap"]
    G, t = res.G, res.t_muestras
    ev_n, ev_t = eventos(G, m["umbral_hipo"], m["evento_min_duracion"])
    estable = noches.tipo == 0
    filas, lead, fa, mard, suma, cuenta = {}, {}, {}, {}, {}, {}
    suma1, cuenta1 = {}, {}
    for nom in alg.NOMBRES:
        senal = alg.senal_alarma(nom, res.est[nom], res.proy[nom])
        al = alarmas(senal, a["umbral_alarma"], a["umbral_rearme"])
        lead[nom] = adelantos(ev_n, ev_t, al, t, m["ventana_antes"], m["ventana_despues"])
        fa[nom] = falsas_alarmas(G, al, t, m["falsa_alarma_horizonte"], m["umbral_hipo"])
        mard[nom], suma[nom], cuenta[nom] = error_estimacion(
            res.est[nom], G, t, m["inicio_error_min"], m["caida_rapida"]
        )
        _, suma1[nom], cuenta1[nom] = error_estimacion(
            res.est[nom], G, t, m["inicio_error_min"], m["caida_moderada"]
        )
    for nom in alg.NOMBRES:
        L = lead[nom]
        det = ~np.isnan(L)
        f = {"n_eventos": len(ev_n)}
        e_idx = rng.integers(0, max(len(ev_n), 1), size=(B, max(len(ev_n), 1)))
        pd_ = np.percentile(det[e_idx].mean(axis=1) * 100, [2.5, 97.5]) if len(ev_n) else [np.nan] * 2
        f.update(detectados_pct=float(det.mean() * 100) if len(ev_n) else np.nan,
                 detectados_pct_lo=float(pd_[0]), detectados_pct_hi=float(pd_[1]))
        if det.any():
            md, lo, hi = ic_mediana(L[det], rng, B)
            f.update(adelanto_mediana=md, adelanto_mediana_lo=lo, adelanto_mediana_hi=hi,
                     adelanto_q1=float(np.percentile(L[det], 25)),
                     adelanto_q3=float(np.percentile(L[det], 75)))
        else:
            f.update(adelanto_mediana=np.nan, adelanto_mediana_lo=np.nan,
                     adelanto_mediana_hi=np.nan, adelanto_q1=np.nan, adelanto_q3=np.nan)
        for etiqueta, sel in (("estables", estable), ("todas", np.ones_like(estable))):
            x = fa[nom][sel]
            idx_s = idx[:, : len(x)] if len(x) == idx.shape[1] else rng.integers(
                0, len(x), size=(B, len(x)))
            mu, lo, hi = ic_media(x, idx_s)
            f.update({f"fa_{etiqueta}_media": mu, f"fa_{etiqueta}_sd": float(x.std(ddof=1)),
                      f"fa_{etiqueta}_lo": lo, f"fa_{etiqueta}_hi": hi})
        mu, lo, hi = ic_media(mard[nom], idx)
        f.update(mard_pct=mu, mard_sd=float(mard[nom].std(ddof=1)), mard_lo=lo, mard_hi=hi)
        sb, slo, shi = ic_razon(suma[nom], cuenta[nom].astype(float), idx)
        f.update(sesgo_caida_pct=sb, sesgo_caida_lo=slo, sesgo_caida_hi=shi,
                 n_muestras_caida=int(cuenta[nom].sum()))
        sb, slo, shi = ic_razon(suma1[nom], cuenta1[nom].astype(float), idx)
        f.update(sesgo_caida1_pct=sb, sesgo_caida1_lo=slo, sesgo_caida1_hi=shi,
                 n_muestras_caida1=int(cuenta1[nom].sum()))
        # diferencias contra A, emparejadas
        if nom != "A":
            LA = lead["A"]
            ambos = det & ~np.isnan(LA)
            if ambos.any():
                md, lo, hi = ic_mediana(L[ambos] - LA[ambos], rng, B)
            else:
                md = lo = hi = np.nan
            f.update(dif_adelanto_mediana=md, dif_adelanto_lo=lo, dif_adelanto_hi=hi,
                     dif_adelanto_n=int(ambos.sum()))
            if len(ev_n):
                dd = (det.astype(float) - (~np.isnan(LA)).astype(float)) * 100
                mu, lo, hi = ic_media(dd, e_idx)
            else:
                mu = lo = hi = np.nan
            f.update(dif_detectados_pct=mu, dif_detectados_lo=lo, dif_detectados_hi=hi)
            mu, lo, hi = ic_dif_media(fa[nom], fa["A"], idx)
            f.update(dif_fa_todas=mu, dif_fa_todas_lo=lo, dif_fa_todas_hi=hi)
            mu, lo, hi = ic_dif_media(mard[nom], mard["A"], idx)
            f.update(dif_mard=mu, dif_mard_lo=lo, dif_mard_hi=hi)
        filas[nom] = f
    filas["_leads"] = lead
    filas["_eventos"] = (ev_n, ev_t)
    return filas


# ---------------------------------------------------------------- fase 2


def fase2_por_noche(res, p: dict) -> dict:
    """Métricas por noche (arreglos de largo n) de una política en bucle cerrado."""
    m = p["metricas"]
    dur = int(p["duracion_min"])
    G = res.G
    Gm = G[:, :dur]
    return {
        "hipo70": (G.min(axis=1) < m["umbral_hipo"]).astype(float),
        "hipo60": (G.min(axis=1) <= m["umbral_hipo_60"]).astype(float),
        "cgm60": (res.lecturas.min(axis=1) <= m["umbral_hipo_60"]).astype(float),
        "min70": (Gm < m["umbral_hipo"]).sum(axis=1).astype(float),
        "min54": (Gm < m["umbral_hipo_severa"]).sum(axis=1).astype(float),
        "nadir": G.min(axis=1),
        "min_suspension": (res.u == 0).sum(axis=1).astype(float),
        "G480": G[:, dur],
        "alto180": (G[:, dur] > m["umbral_alto"]).astype(float),
        "alarma_C70": (res.est["C"] < p["algoritmos"]["umbral_alarma"]).any(axis=1).astype(float),
    }


def fase2_resumen(por_noche: dict, base: dict | None, idx: np.ndarray) -> dict:
    """Media, sd e IC 95 % de cada métrica y su diferencia contra la política base."""
    out = {}
    for k, v in por_noche.items():
        mu, lo, hi = ic_media(v, idx)
        f = {"media": mu, "sd": float(v.std(ddof=1)), "lo": lo, "hi": hi}
        if base is not None:
            d, dlo, dhi = ic_dif_media(v, base[k], idx)
            f.update(dif=d, dif_lo=dlo, dif_hi=dhi)
        out[k] = f
    return out


def cota_suspension(noches, p: dict) -> dict:
    """Subida de la glucosa al suspender la bomba 120 min desde la basal correcta.

    Cada noche parte con G0 = Gb y u = 1 en equilibrio, se suspende 120 min y luego
    se reanuda la basal hasta el minuto 480. Devuelve estadísticos de la subida a los
    120 min y del máximo posterior (mg/dL).
    """
    import copy

    f = p["fisiologia"]
    n = copy.copy(noches)
    n.G0 = noches.Gb * f["mmol_a_mg"]
    n.u_base = np.ones(noches.n)
    n.bolo = np.zeros(noches.n)
    n.t_bolo = np.full(noches.n, -1)
    n.Mmax = np.ones(noches.n)
    x = fisiologia.estado_inicial(n, f)
    x, g1 = fisiologia.integrar_minutos(x, 0, 120, np.zeros(n.n), n, f)
    x, g2 = fisiologia.integrar_minutos(x, 120, int(p["duracion_min"]) - 120, np.ones(n.n), n, f)
    G = np.column_stack([n.G0, g1, g2])
    subida = G[:, 120] - G[:, 0]
    pico = G.max(axis=1) - G[:, 0]
    return {
        "subida_mediana": float(np.median(subida)),
        "subida_p90": float(np.percentile(subida, 90)),
        "subida_max": float(subida.max()),
        "pico_mediana": float(np.median(pico)),
        "pico_max": float(pico.max()),
        "G_max": float(G.max()),
    }


def indices_por_tipo(tipo: np.ndarray, B: int, rng: np.random.Generator) -> dict:
    """Índices bootstrap por tipo de noche (iguales para todas las políticas, así se empareja)."""
    out = {}
    for t in fisiologia.NOMBRES_TIPO:
        n = int((tipo == t).sum())
        out[t] = rng.integers(0, n, size=(B, n))
    return out


def fase2_resumen_por_tipo(por_noche: dict, base: dict | None, tipo: np.ndarray,
                           idx_tipo: dict) -> dict:
    """fase2_resumen dentro de cada tipo de noche, con el mismo remuestreo para todas las políticas."""
    out = {}
    for t in fisiologia.NOMBRES_TIPO:
        sel = tipo == t
        sub = {k: v[sel] for k, v in por_noche.items()}
        sub_base = None if base is None else {k: v[sel] for k, v in base.items()}
        out[t] = fase2_resumen(sub, sub_base, idx_tipo[t])
    return out
