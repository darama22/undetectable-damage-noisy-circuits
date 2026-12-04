"""Capacidad 3: recomendar pruebas extra que más reducen el peor daño indetectable, con su coste en shots.

Base: resultado R5 (RESULTADOS.md, experimento 005): las correlaciones que salen de los mismos ajustes de medida
("gratis") reducen el peor daño un 19–51 %, y la mejor prueba extra depende del circuito (hay que calcularla).
Cota instantánea: resultado R3 (Lema 2), daño sin pruebas en forma cerrada.
"""
import itertools

import numpy as np

from .circuito import Circuito, dano_en_capa
from .paulis import observable, pauli, pruebas_locales, terminos


# ---------------- ajustes de medida y coste ----------------
def cubre(ajuste: str, P: str) -> bool:
    """¿Se obtiene la Pauli P midiendo cada cúbit en la base del ajuste (p. ej. 'XX' cubre 'XI', 'IX', 'XX')?"""
    return all(c == "I" or c == a for c, a in zip(P, ajuste))


def _compatible(a: str, P: str) -> bool:
    return all(c == "I" or x == "I" or c == x for c, x in zip(P, a))


def ajustes_necesarios(pruebas, base=None) -> list:
    """Ajustes de medida para obtener todas las pruebas, de forma voraz. Un ajuste es una cadena con X/Y/Z en los
    cúbits ya fijados e I en los libres; una prueba no cubierta se fusiona con el primer ajuste compatible (rellenando
    sus I) y, si no hay, abre un ajuste nuevo. Para las pruebas locales salen los 3 ajustes todo-X, todo-Y, todo-Z."""
    ajustes = list(base or [])
    for P in pruebas:
        if any(cubre(a, P) for a in ajustes):
            continue
        for i, a in enumerate(ajustes):
            if _compatible(a, P):
                ajustes[i] = "".join(c if c != "I" else x for c, x in zip(P, a))
                break
        else:
            ajustes.append(P)
    return ajustes


def shots_por_ajuste(delta: float, z: float = 3.0) -> int:
    """Shots para que una Pauli (varianza ≤ 1) se estime con error ≤ delta a z desviaciones típicas: (z/δ)²."""
    return int(np.ceil((z / delta) ** 2))


def correlaciones_gratis(n: int, objetivo: str, ajustes=None) -> list:
    """Paulis de peso 2 que ya se obtienen con los ajustes dados (por defecto todo-X, todo-Y, todo-Z), sin el objetivo."""
    ajustes = ajustes or [c * n for c in "XYZ"]
    out = []
    for P in candidatas_peso2(n):
        if P not in terminos(objetivo) and any(cubre(a, P) for a in ajustes):
            out.append(P)
    return out


def candidatas_peso2(n: int) -> list:
    out = []
    for i, j in itertools.combinations(range(n), 2):
        for a, b in itertools.product("XYZ", repeat=2):
            s = ["I"] * n
            s[i], s[j] = a, b
            out.append("".join(s))
    return out


# ---------------- daño ----------------
def peor_dano(c: Circuito, objetivo: str, pruebas, delta: float, ks=None):
    """(max_k D(k), capa) para el atacante mixto-unitario. En k = 1 usa la SDP general (exacta por R2)."""
    ks = ks or range(1, c.L + 1)
    vals = {k: dano_en_capa(c, k, objetivo, pruebas, delta, "general" if k == 1 else "mixto").valor for k in ks}
    k = max(vals, key=vals.get)
    return vals[k], k


def cota_sin_pruebas(c: Circuito, objetivo, k: int, atacante: str = "mixto") -> float:
    """Lema 2 (i), resultado R3: daño máximo SIN pruebas en forma cerrada (cota superior para cualquier δ), sin SDP.
    mixto: max(M − t, t − m) con M, m de la desigualdad de von Neumann; general: max(λmax − t, t − λmin)."""
    O = observable(objetivo) if isinstance(objetivo, str) else np.asarray(objetivo, dtype=complex)
    rho = c.estado_antes_del_ataque(k)
    Ok = c.heisenberg(O, k)
    lr = np.sort(np.linalg.eigvalsh(rho))[::-1]
    lo = np.sort(np.linalg.eigvalsh(Ok))
    t = float(np.trace(Ok @ rho).real)
    if atacante == "general":
        return float(max(lo[-1] - t, t - lo[0]))
    M, m = float(lr @ lo[::-1]), float(lr @ lo)
    return max(M - t, t - m)


# ---------------- Lema 3 (R8): ruido despolarizante ----------------
def _norma_sin_traza(A: np.ndarray) -> float:
    d = A.shape[0]
    return float(np.linalg.norm(A - np.trace(A) * np.eye(d) / d))


def cota_ruido_unital(c: Circuito, objetivo) -> float:
    """Lema 3 (RESULTADOS.md, R8): con ruido despolarizante local o global de parámetro p, para el atacante mixto (y el
    unitario) y CUALQUIER capa k, con o sin pruebas:  D(k) ≤ 2 (1−p)^L ‖O − Tr(O) I/d‖₂ ‖ρ_1 − I/d‖₂.
    No vale para amortiguamiento (no unital) ni para el atacante con canal general. Es una cota floja (en el exp. 008
    el daño real fue el 1–14 % de la cota); su utilidad es que no depende de k y cae exponencialmente con L."""
    if c.ruido not in ("global", "local", "ninguno"):
        raise ValueError("el Lema 3 solo vale para ruido despolarizante (global o local); "
                         f"con {c.ruido!r} el daño de las últimas capas no se apaga (R8)")
    O = observable(objetivo) if isinstance(objetivo, str) else np.asarray(objetivo, dtype=complex)
    rho1 = c.estado_antes_del_ataque(1)
    p = c.p if c.ruido != "ninguno" else 0.0
    return 2 * (1 - p) ** c.L * _norma_sin_traza(O) * _norma_sin_traza(rho1)


def cota_lema3_sin_simular(n: int, L: int, p: float) -> float:
    """Lema 3 sin simular nada, para un objetivo de Pauli (‖O − Tr(O)I/d‖₂ = √d) y estado inicial puro:
    D(k) ≤ 2 (1−p)^L √(d − 1). Sirve para cualquier n, incluso donde la SDP es imposible; útil solo si p·L ≳ n·ln2/2."""
    return 2 * (1 - p) ** L * np.sqrt(2 ** n - 1)


def profundidad_minima(n: int, p: float, eps: float) -> int:
    """Menor L con cota_lema3_sin_simular(n, L, p) ≤ eps (solo con ruido despolarizante)."""
    if not (0 < p < 1 and eps > 0):
        raise ValueError("hace falta 0 < p < 1 y eps > 0")
    return max(0, int(np.ceil(np.log(eps / (2 * np.sqrt(2 ** n - 1))) / np.log(1 - p))))


# ---------------- Lema 4 (R14): identidad del SWAP ----------------
def _companeras(P: str):
    """Para una correlación de peso 2 con la misma letra A en los dos cúbits (p. ej. "ZIZ"), las otras dos (B, C)."""
    sop = [i for i, ch in enumerate(P) if ch != "I"]
    if len(sop) != 2 or P[sop[0]] != P[sop[1]]:
        return None
    otras = []
    for B in "XYZ":
        if B != P[sop[0]]:
            s = ["I"] * len(P); s[sop[0]] = s[sop[1]] = B
            otras.append("".join(s))
    return otras


def cota_lema4(c: Circuito, objetivo: str, pruebas, delta: float) -> dict:
    """Lema 4 (RESULTADOS.md, R14; demostraciones/lema4_identidad_swap.md): para dos cúbits,
    s_X·XX + s_Y·YY + s_Z·ZZ ≤ I si s_X s_Y s_Z = +1 (es 2·SWAP − I salvo un cambio local de base). Si las pruebas
    incluyen las otras dos correlaciones BB, CC de la pareja de un término AA del objetivo, con valores honestos b, c':
        |b − c'| − 1 − 2δ ≤ ⟨AA⟩ ≤ 1 − |b + c'| + 2δ    en el estado final atacado.
    Suma término a término (los términos no cubiertos solo se acotan por ±1) y se queda con lo mejor entre eso y el
    rango espectral del objetivo. Vale para CUALQUIER atacante (unitario, mixto, canal general) y capa, sin SDP.
    Devuelve {"cota", "subida", "bajada", "cubiertos", "honesto"}; "cota" es None si ningún término está cubierto."""
    ts = terminos(objetivo)
    pr = set(pruebas)
    rho = c.estado_antes_del_ataque(c.L)
    hon = lambda P: float(np.real(np.trace(c.heisenberg(pauli(P), c.L) @ rho)))
    sube = baja = 0.0; cubiertos = []
    for P, coef in ts.items():
        h = hon(P); hi, lo = 1.0, -1.0
        comp = _companeras(P)
        if comp and all(q in pr for q in comp):
            b, cc = hon(comp[0]), hon(comp[1])
            hi = min(hi, 1 - abs(b + cc) + 2 * delta)
            lo = max(lo, abs(b - cc) - 1 - 2 * delta)
            cubiertos.append(P)
        sube += coef * (hi - h) if coef > 0 else coef * (lo - h)
        baja += coef * (h - lo) if coef > 0 else coef * (h - hi)
    O = observable(objetivo)
    ev = np.linalg.eigvalsh(O); hO = sum(coef * hon(P) for P, coef in ts.items())
    sube, baja = min(sube, ev[-1] - hO), min(baja, hO - ev[0])
    sube, baja = max(sube, 0.0), max(baja, 0.0)
    return {"cota": max(sube, baja) if cubiertos else None, "subida": sube, "bajada": baja,
            "cubiertos": cubiertos, "honesto": hO}


# ---------------- recomendación ----------------
def recomendar(c: Circuito, objetivo: str = None, pruebas=None, delta: float = 0.02, max_extra: int = 1,
               usar_gratis: bool = True, presupuesto_fijo: bool = False, z: float = 3.0, ks=None) -> dict:
    """Recomienda pruebas para reducir el peor daño max_k D(k).

    1) añade las correlaciones gratis (si usar_gratis); 2) añade de forma voraz hasta max_extra pruebas de peso 2,
    eligiendo en cada paso la que más reduce el peor daño. Con presupuesto_fijo, el total de shots no cambia: si una
    prueba requiere un ajuste nuevo, todos los ajustes reciben menos shots y δ crece como √(ajustes_nuevos/ajustes).
    """
    n = c.n
    objetivo = objetivo or "Z" * n
    pruebas = list(pruebas if pruebas is not None else pruebas_locales(n))
    ajustes0 = ajustes_necesarios(pruebas)
    N = shots_por_ajuste(delta, z)
    d0, k0 = peor_dano(c, objetivo, pruebas, delta, ks)
    pasos = [{"accion": "pruebas iniciales", "pruebas_anadidas": [], "peor_dano": d0, "capa": k0,
              "ajustes": len(ajustes0), "shots_totales": N * len(ajustes0), "delta": delta}]
    actuales, ajustes = list(pruebas), list(ajustes0)
    if usar_gratis:
        g = [P for P in correlaciones_gratis(n, objetivo, ajustes) if P not in actuales]
        if g:
            actuales += g
            d, k = peor_dano(c, objetivo, actuales, delta, ks)
            pasos.append({"accion": "correlaciones gratis", "pruebas_anadidas": g, "peor_dano": d, "capa": k,
                          "ajustes": len(ajustes), "shots_totales": N * len(ajustes), "delta": delta})
    for _ in range(max_extra):
        mejor = None
        for P in candidatas_peso2(n):
            if P in terminos(objetivo) or P in actuales:
                continue
            nuevos = ajustes_necesarios([P], ajustes)
            if presupuesto_fijo:
                dl = delta * np.sqrt(len(nuevos) / len(ajustes0))
                tot = N * len(ajustes0)
            else:
                dl = delta
                tot = N * len(nuevos)
            d, k = peor_dano(c, objetivo, actuales + [P], dl, ks)
            if mejor is None or d < mejor["peor_dano"] - 1e-9:
                mejor = {"accion": "prueba extra", "pruebas_anadidas": [P], "peor_dano": d, "capa": k,
                         "ajustes": len(nuevos), "shots_totales": tot, "delta": dl, "_ajustes": nuevos}
        if mejor is None or mejor["peor_dano"] >= pasos[-1]["peor_dano"] - 1e-9:
            break  # ninguna prueba mejora
        actuales.append(mejor["pruebas_anadidas"][0])
        ajustes = mejor.pop("_ajustes")
        pasos.append(mejor)
    final = pasos[-1]["peor_dano"]
    return {"n": n, "L": c.L, "ruido": c.ruido, "p": c.p, "objetivo": objetivo, "z": z,
            "shots_por_ajuste": N, "pasos": pasos, "pruebas_finales": actuales,
            "peor_dano_inicial": d0, "peor_dano_final": final,
            "reduccion_%": 100 * (1 - final / d0) if d0 > 0 else 0.0}


def informe_recomendacion(r: dict) -> str:
    lin = ["# qguard — recomendación de pruebas", "",
           f"Circuito: {r['n']} cúbits, {r['L']} capas, ruido `{r['ruido']}` p = {r['p']}; objetivo `{r['objetivo']}`; "
           f"{r['shots_por_ajuste']} shots por ajuste de medida (z = {r['z']}).", "",
           "| Paso | Pruebas añadidas | Peor daño | Capa | Ajustes | Shots totales | δ |", "|---|---|---|---|---|---|---|"]
    for p in r["pasos"]:
        lin.append(f"| {p['accion']} | {', '.join(p['pruebas_anadidas']) or '—'} | {p['peor_dano']:.4f} | {p['capa']} | "
                   f"{p['ajustes']} | {p['shots_totales']} | {p['delta']:.4f} |")
    lin += ["", f"**Reducción del peor daño:** {r['peor_dano_inicial']:.4f} → {r['peor_dano_final']:.4f} "
                f"({r['reduccion_%']:.0f} %)."]
    return "\n".join(lin)
