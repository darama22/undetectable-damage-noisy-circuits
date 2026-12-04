"""Capacidad 6 (it. 28): daño indetectable sobre el valor CORREGIDO cuando el usuario mitiga el ruido reescalando.

Base: R9 (corolario del Lema 1, demostrado con ruido global) y R17 (exp. 016, QAOA y ruido local): si el usuario divide su
estimación del objetivo por un factor η (para deshacer el encogimiento que causa el ruido) pero compara sus pruebas en
crudo con tolerancia δ (la que le dan sus shots), cualquier cambio Δ del valor crudo se convierte en Δ/η en el valor
corregido. Así que el daño sobre el valor corregido es exactamente

    D_corr(k) = D(k) / |η|,

y crece con la profundidad aunque D(k) se apague: el ruido no protege si luego se corrige.

Modos para η:
- "global": η = (1−p)^L (ruido despolarizante global; exacto).
- "calibrado": η = ⟨O⟩_ruidoso / ⟨O⟩_ideal del circuito honesto (lo que obtendría un usuario que calibra con el mismo
  circuito sin atacar; con ruido global coincide con (1−p)^L para objetivos sin traza). Requiere |⟨O⟩_ideal| ≥ 10⁻³.
"""
import numpy as np

from .circuito import Circuito, _a_matriz, analizar

MODOS = ("global", "calibrado")


def valores_honestos(c: Circuito, objetivo) -> tuple:
    """(⟨O⟩ ideal, ⟨O⟩ ruidoso) del circuito honesto al final."""
    O = _a_matriz(objetivo)
    ideal = float(np.real(np.trace(O @ c.estado_ideal_final())))
    ruidoso = float(np.real(np.trace(c.heisenberg(O, c.L) @ c.estado_antes_del_ataque(c.L))))
    return ideal, ruidoso


def factor_mitigacion(c: Circuito, objetivo, modo: str = "calibrado") -> float:
    if modo == "global":
        if c.ruido not in ("global", "ninguno"):
            raise ValueError("el modo 'global' solo vale con ruido despolarizante global; usa 'calibrado'")
        return (1 - c.p) ** c.L if c.ruido == "global" else 1.0
    if modo == "calibrado":
        ideal, ruidoso = valores_honestos(c, objetivo)
        if abs(ideal) < 1e-3:
            raise ValueError(f"⟨O⟩ ideal = {ideal:.2e} ≈ 0: el reescalado no está definido para este objetivo")
        return ruidoso / ideal
    raise ValueError(f"modo debe ser uno de {MODOS}")


def senal_restante(c: Circuito, objetivo):
    """η = ⟨O⟩ ruidoso / ⟨O⟩ ideal del circuito honesto (fracción de la señal que deja el ruido), o None si la señal ideal
    es ≈ 0 (|⟨O⟩ ideal| < 10⁻³). It. 36, para el aviso de R18."""
    ideal, ruidoso = valores_honestos(c, objetivo)
    return None if abs(ideal) < 1e-3 else ruidoso / ideal


def aviso_ruido_total(eta) -> str:
    """Aviso de R18 (exp. 017, n = 3, ladrillo, ZZZ): la defensa gratis se apaga con el ruido total antes que la señal.
    Umbrales medidos: η ≈ 0,25 ⇒ reducción 28 % (frente a 41–51 % con η ≥ 0,5); η ≈ 0,12 ⇒ 17 %; η ≤ 0,06 ⇒ ≈ 0 %."""
    if eta is None:
        return ""
    if not 0 < eta <= 1:
        return (f"**Aviso (la señal no se encoge de forma multiplicativa):** ⟨O⟩ ruidoso / ⟨O⟩ ideal = {eta:.3g}, fuera de "
                "(0, 1]. Pasa con ruido no unital (amortiguamiento, T1), que añade un sesgo en vez de solo encoger la señal: "
                "ahí reescalar no corrige el ruido y el daño \"corregido\" no tiene sentido.")
    if eta >= 0.3:
        return ""
    nivel = "casi no reducen nada" if abs(eta) < 0.1 else "pierden buena parte de su efecto"
    return (f"**Aviso (ruido total alto, R18):** el ruido deja solo un {100 * abs(eta):.0f} % de la señal del objetivo. Con "
            f"tan poca señal las correlaciones gratis {nivel} (exp. 017, 3 cúbits: 28 % de reducción con un 25 % de señal y "
            "≈ 0 % con ≤ 6 %, frente a 41–51 % con poco ruido): las de peso 2 se apagan antes que la señal. Si además "
            "corriges el ruido, el daño corregido crece (`--mitigacion calibrado`). Opciones: circuito más corto, pruebas "
            "de peso alto o más shots.")


def margen_fisico(objetivo, ideal: float) -> float:
    """Mayor desplazamiento del valor corregido que lo deja dentro del rango físico [λ_min(O), λ_max(O)]."""
    ev = np.linalg.eigvalsh(_a_matriz(objetivo))
    return float(max(ev[-1] - ideal, ideal - ev[0]))


def analizar_mitigado(c: Circuito, objetivo, pruebas=None, delta: float = 0.02, modo: str = "calibrado",
                      atacantes=("mixto",)) -> dict:
    """Como `analizar`, añadiendo a cada capa el daño sobre el valor corregido D(k)/|η| y un resumen en "mitigacion"."""
    eta = factor_mitigacion(c, objetivo, modo)
    res = analizar(c, objetivo, pruebas, delta, atacantes)
    for f in res["capas"]:
        for a in atacantes:
            f[f"{a}_corregido"] = f[a] / abs(eta)
    ideal, ruidoso = valores_honestos(c, objetivo)
    dc = res["dano_maximo"] / abs(eta)
    margen = margen_fisico(objetivo, ideal)
    res["mitigacion"] = {"modo": modo, "factor": eta, "honesto_ideal": ideal, "honesto_ruidoso": ruidoso,
                         "dano_corregido_maximo": dc, "relativo_a_la_senal": dc / abs(ideal) if abs(ideal) > 1e-12 else None,
                         "margen_fisico": margen, "dano_corregido_util": min(dc, margen), "fuera_de_rango": dc > margen + 1e-12}
    return res


def informe_mitigacion(res: dict) -> str:
    m = res["mitigacion"]
    lin = ["", "## Con mitigación por reescalado", "",
           f"Factor η = {m['factor']:.4f} (modo `{m['modo']}`); valor honesto ideal {m['honesto_ideal']:+.4f}, ruidoso "
           f"{m['honesto_ruidoso']:+.4f}.", "",
           "| Capa k | D(k) crudo | D(k) sobre el valor corregido |", "|---|---|---|"]
    for f in res["capas"]:
        lin.append(f"| {f['k']} | {f['mixto']:.4f} | {f['mixto_corregido']:.4f} |")
    rel = f" ({100 * m['relativo_a_la_senal']:.0f} % de la señal ideal)" if m["relativo_a_la_senal"] is not None else ""
    lin += ["", f"**Peor daño sobre el valor corregido:** {m['dano_corregido_maximo']:.4f}{rel}.", ""]
    if not 0 < m["factor"] <= 1 or res.get("ruido") in ("amortiguamiento", "t1t2"):
        lin += ["**Aviso (ruido no unital):** con amortiguamiento el ruido añade un sesgo además de encoger la señal, así que "
                "dividir por η no es una corrección válida en general"
                + (f" (aquí η = {m['factor']:.3g}, fuera de (0, 1])" if not 0 < m["factor"] <= 1 else "")
                + ". Trata el daño corregido como orientativo (it. 36).", ""]
    if m.get("fuera_de_rango"):
        lin += [f"**Rango físico:** ese daño sacaría el valor corregido de [λ_min, λ_max] del objetivo. Si rechazas "
                f"estimaciones corregidas fuera de ese rango (compruébalo siempre), el daño útil queda en "
                f"{m['dano_corregido_util']:.4f}. Es poca defensa: dentro del rango el atacante aún puede mover el valor "
                "hasta el extremo.", ""]
    lin += [
            "**Aviso (R9, R17):** al corregir el ruido dividiendo por η, el margen del atacante se multiplica por 1/η, "
            "mientras las pruebas se siguen comparando en crudo con la misma δ. Cuanto más profundo el circuito, menor η y "
            "mayor el daño corregido: el ruido no protege si luego se corrige. Con ruido local, las pruebas de peso 2 "
            "pierden fuerza el doble de rápido que las locales (R17). Para mantener la protección hacen falta ≈ 1/η² veces "
            "más shots en las pruebas."]
    return "\n".join(lin)
