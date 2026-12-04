"""Parámetros de ruido a partir de datos de hardware (it. 32).

Convierte tiempos de un procesador (T1, T2, duración de una capa) y el error de puerta en los parámetros del modelo
`t1t2` de qguard: γ = 1 − exp(−t_capa/T1) por capa, T2/T1 y p_dep. Incluye un perfil de IBM Heron con sus fuentes y la
estimación de la meseta no unital de R12.

Fuentes del perfil "heron" (BIBLIOGRAFIA, it. 31):
- T1 = 160 µs, T2 = 130 µs, error 2Q mediano 0,51 %: ibm_torino, arXiv:2407.17405, apéndice D, fig. 11 (leído en la
  versión HTML a través de una herramienta de extracción; sin fecha de calibración).
- CZ de 68 ns con error 0,23 %: ejemplo de una arista en la documentación de IBM (qpu-information); no es una mediana.
La duración de la capa es una suposición: 68 ns si la capa es una CZ; ≈ 136 ns si incluye una puerta de 1 cúbit.
"""
import math

PERFILES = {
    "heron": {"t1_us": 160.0, "t2_us": 130.0, "capa_ns": 68.0, "p_dep": 0.0023,
              "fuente": "ibm_torino (arXiv:2407.17405, ap. D) + CZ de ejemplo de la documentación de IBM"},
}

# Ajuste de R12 (exp. 012, n = 3, objetivo ZZZ, pruebas locales, δ = 0,02, ladrillo sin error de puerta):
# meseta ≈ A·√(γ/10⁻³)/√(1 + p_dep/γ), A = 0,0217. Comprobado a ≤ 10 % con valores de Heron en la it. 31.
_A_MESETA = 0.0217


def gamma_por_capa(t1_us: float, capa_ns: float) -> float:
    """Amortiguamiento por capa γ = 1 − exp(−t_capa/T1)."""
    if t1_us <= 0 or capa_ns <= 0:
        raise ValueError("T1 y la duración de la capa deben ser positivos")
    return 1.0 - math.exp(-(capa_ns * 1e-3) / t1_us)


def parametros(t1_us: float, t2_us: float, capa_ns: float, p_dep: float = 0.0) -> dict:
    """Parámetros del modelo `t1t2`: {'p': γ, 't2_t1': T2/T1, 'p_dep': p_dep}."""
    r = t2_us / t1_us
    if not 0 < r <= 2:
        raise ValueError("T2/T1 debe estar en (0, 2] (físicamente T2 ≤ 2·T1)")
    if not 0 <= p_dep < 1:
        raise ValueError("p_dep debe estar en [0, 1)")
    return {"p": gamma_por_capa(t1_us, capa_ns), "t2_t1": r, "p_dep": p_dep}


def parametros_perfil(nombre: str, capa_ns: float = None) -> dict:
    """Parámetros del modelo `t1t2` para un perfil (p. ej. 'heron'); capa_ns cambia la duración de la capa."""
    if nombre not in PERFILES:
        raise ValueError(f"perfil desconocido: {nombre} (hay: {', '.join(PERFILES)})")
    f = PERFILES[nombre]
    res = parametros(f["t1_us"], f["t2_us"], capa_ns or f["capa_ns"], f["p_dep"])
    res["fuente"] = f["fuente"]
    return res


def meseta_estimada(gamma: float, p_dep: float = 0.0) -> float:
    """Estimación heurística (R12, H18) del daño residual de un ataque en la última capa de un circuito muy profundo con
    ruido no unital, para 3 cúbits y objetivo ZZZ con pruebas locales (δ = 0,02). Orden de magnitud, no cota."""
    if gamma <= 0:
        return 0.0
    return _A_MESETA * math.sqrt(gamma / 1e-3) / math.sqrt(1 + p_dep / gamma)
