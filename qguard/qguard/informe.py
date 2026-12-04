"""Informe de auditoría en texto (Markdown) a partir del resultado de circuito.analizar."""


def nivel(d: float) -> str:
    """Escala orientativa del daño |Δ⟨O⟩| (O con autovalores ±1, rango máximo 2)."""
    if d >= 0.5:
        return "CRÍTICO"
    if d >= 0.2:
        return "ALTO"
    if d >= 0.05:
        return "MEDIO"
    return "BAJO"


def informe_markdown(res: dict) -> str:
    atac = [a for a in ("mixto", "general") if a in res["capas"][0]]
    lin = [
        "# Informe qguard — daño máximo indetectable por capa",
        "",
        f"- Circuito: {res['n']} cúbits, {res['L']} capas; ruido `{res['ruido']}` con p = {res['p']}",
        f"- Observable objetivo: `{res['objetivo']}`",
        f"- Pruebas del usuario ({len(res['pruebas'])}): {', '.join('`'+p+'`' for p in res['pruebas'])}",
        f"- Tolerancia δ = {res['delta']}",
        "",
        "| Capa k | " + " | ".join(f"D(k) {a}" for a in atac) + " | Nivel |",
        "|---|" + "---|" * len(atac) + "---|",
    ]
    for f in res["capas"]:
        lin.append(f"| {f['k']} | " + " | ".join(f"{f[a]:.4f}" for a in atac) + f" | {nivel(f[atac[0]])} |")
    lin += [
        "",
        f"**Capa más vulnerable:** {res['capa_mas_vulnerable']} — un atacante puede desplazar "
        f"⟨{res['objetivo']}⟩ hasta {res['dano_maximo']:.4f} sin que ninguna prueba se mueva más de δ.",
        "",
        "Atacante `mixto`: mezcla aleatoria de puertas (valor exacto). `general`: cualquier canal con "
        "cúbits auxiliares (cota superior).",
    ]
    lin += ["", aviso_ruido(res)]
    if res.get("senal_restante") is not None:
        from .mitigacion import aviso_ruido_total
        a = aviso_ruido_total(res["senal_restante"])
        if a:
            lin += ["", a]
    return "\n".join(lin)


def aviso_ruido(res: dict) -> str:
    """Aviso según el tipo de ruido (R1, R7, R8)."""
    import numpy as np
    r, p, L, n = res["ruido"], res["p"], res["L"], res["n"]
    if r in ("amortiguamiento", "t1t2"):
        from .hardware import meseta_estimada
        est = meseta_estimada(p, res.get("p_dep", 0.0) if r == "t1t2" else 0.0)
        return ("**Aviso (ruido no unital, R8, R12):** en circuitos muy profundos el daño atacando en las últimas capas no "
                "se apaga del todo: se estanca en un valor que escala como √γ (γ = amortiguamiento por capa). "
                f"Con este γ = {p:.3g} la meseta estimada es ≈ {est:.3f} (heurística de R12 para 3 cúbits y objetivo "
                "ZZZ; orden de magnitud, no cota). Con valores de IBM Heron con fuente (T1 = 160 µs, capa de 68–136 ns, "
                "R12 it. 31) sale 0,004–0,012, por debajo de una tolerancia típica. En circuitos de "
                "profundidad moderada, que es lo habitual, el daño es grande con cualquier ruido y casi igual en todas "
                "las capas (R13): **lo que más lo reduce son las pruebas de correlación** (`python -m qguard recomendar`).")
    if r in ("global", "local") and p > 0:
        cota = 2 * (1 - p) ** L * np.sqrt(2 ** n - 1)
        extra = " Con ruido global, además, D(k) es igual en todas las capas (Lema 1)." if r == "global" else ""
        triv = " Aquí es trivial (≥ 2): el circuito es demasiado corto para que el ruido garantice nada." if cota >= 2 else ""
        return (f"**Nota (ruido despolarizante, Lema 3):** en cualquier capa D(k) ≤ 2(1−p)^L·√(d−1) = {cota:.4f} "
                "(cota floja, válida para objetivos de Pauli y atacante mixto o unitario)." + triv + extra)
    return ""
