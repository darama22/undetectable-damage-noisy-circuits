"""Interfaz de línea de comandos.

Ejemplos:
  python -m qguard analizar --aleatorio 2 8 --semilla 1 --ruido amortiguamiento --p 0.1 --objetivo ZZ
  python -m qguard analizar --circuito mi_circuito.json --delta 0.01 --atacante mixto general --json salida.json
  python -m qguard global --aleatorio 3 6 --semilla 11 --p 0.05 --objetivo ZZZ --delta 0.01
  python -m qguard recomendar --aleatorio 2 8 --semilla 1 --ruido amortiguamiento --p 0.1 --max-extra 2
  python -m qguard cota --aleatorio 3 6 --semilla 1 --ruido amortiguamiento --p 0.1
  python -m qguard profundidad --n 20 --p 0.01 --eps 0.05      # Lema 3 sin simular (ruido despolarizante)
  python -m qguard analizar --aleatorio 3 8 --semilla 2 --ruido global --p 0.05 --objetivo ZZZ --mitigacion global
  python -m qguard pauli --circuito qaoa.json --objetivo "ZZII+IZZI+IIZZ+ZIIZ" --gratis   # ataques de Pauli (sin SDP)
  python -m qguard cota --circuito qaoa.json --objetivo "ZZI+IZZ+ZIZ" --pruebas XXI IXX XIX YYI IYY YIY   # Lema 4
  python -m qguard analizar --aleatorio 3 20 --perfil heron                  # ruido t1t2 con valores de Heron con fuente
  python -m qguard analizar --aleatorio 3 20 --t1-us 200 --t2-us 150 --capa-ns 100 --p-dep 0.003   # tus datos
"""
import argparse
import json
import sys

from .ataques_pauli import buscar_ataques_pauli, informe_ataques_pauli
from .circuito import Circuito, analizar, circuito_aleatorio, dano_ruido_global
from .hardware import PERFILES, parametros, parametros_perfil
from .informe import informe_markdown
from .mitigacion import MODOS, analizar_mitigado, aviso_ruido_total, informe_mitigacion, senal_restante
from .paulis import pruebas_locales
from .recomendar import (correlaciones_gratis, cota_lema3_sin_simular, cota_lema4, cota_ruido_unital, cota_sin_pruebas, informe_recomendacion,
                         profundidad_minima, recomendar)


def _hardware(a) -> None:
    """--perfil o --t1-us/--t2-us/--capa-ns: rellena --ruido t1t2, --p, --t2-t1 y --p-dep (it. 32)."""
    tiempos = (a.t1_us, a.t2_us, a.capa_ns)
    if a.perfil is None and all(v is None for v in tiempos):
        return
    if a.ruido not in (None, "t1t2"):
        sys.exit("--perfil y --t1-us/--t2-us/--capa-ns usan el ruido t1t2; quita --ruido o pon --ruido t1t2")
    if a.p != 0.0 or a.t2_t1 != 1.0:
        sys.exit("--perfil y --t1-us/--t2-us/--capa-ns calculan γ y T2/T1: no pongas también --p ni --t2-t1")
    if a.perfil is not None:
        if a.t1_us is not None or a.t2_us is not None:
            sys.exit("con --perfil solo se puede cambiar --capa-ns")
        q = parametros_perfil(a.perfil, a.capa_ns)
        if a.p_dep == 0.0:
            a.p_dep = q["p_dep"]
        print(f"Perfil {a.perfil}: γ = {q['p']:.3g} por capa, T2/T1 = {q['t2_t1']:.2f}, p_dep = {a.p_dep} ({q['fuente']})")
    else:
        if any(v is None for v in tiempos):
            sys.exit("indica a la vez --t1-us, --t2-us y --capa-ns")
        q = parametros(*tiempos, a.p_dep)
        print(f"Ruido t1t2 desde tiempos: γ = {q['p']:.3g} por capa, T2/T1 = {q['t2_t1']:.2f}, p_dep = {a.p_dep}")
    a.ruido, a.p, a.t2_t1 = "t1t2", q["p"], q["t2_t1"]


def _circuito(a) -> Circuito:
    _hardware(a)
    if a.circuito:
        c = Circuito.cargar(a.circuito)
        if a.ruido:
            c = Circuito(c.puertas, ruido=a.ruido, p=a.p, t2_t1=a.t2_t1, p_dep=a.p_dep)
        return c
    if a.aleatorio:
        n, L = a.aleatorio
        return circuito_aleatorio(n, L, a.semilla, ruido=a.ruido or "ninguno", p=a.p, t2_t1=a.t2_t1, p_dep=a.p_dep)
    sys.exit("indica --circuito ARCHIVO.json o --aleatorio N L")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="qguard", description="Auditoría defensiva de circuitos cuánticos ruidosos")
    sub = ap.add_subparsers(dest="orden", required=True)
    for nombre, ayuda in (("analizar", "daño máximo indetectable capa a capa"),
                          ("global", "atajo exacto del Lema 1 (ruido despolarizante global)"),
                          ("recomendar", "pruebas extra que más reducen el peor daño, con coste en shots"),
                          ("cota", "cota instantánea sin pruebas por capa (Lema 2, sin SDP)"),
                          ("pauli", "ataques de Pauli que mueven el objetivo sin mover las pruebas (sin SDP)")):
        s = sub.add_parser(nombre, help=ayuda)
        s.add_argument("--circuito", help="JSON con {'ruido','p','puertas':[{'re','im'}]}")
        s.add_argument("--aleatorio", type=int, nargs=2, metavar=("N", "L"), help="circuito de Haar aleatorio")
        s.add_argument("--semilla", type=int, default=1)
        s.add_argument("--ruido", choices=["global", "local", "amortiguamiento", "t1t2", "ninguno"])
        s.add_argument("--t2-t1", type=float, default=1.0, help="cociente T2/T1 para --ruido t1t2 (IBM Heron ≈ 0,6–1,1)")
        s.add_argument("--p-dep", type=float, default=0.0, help="error despolarizante de puerta por capa para --ruido t1t2")
        s.add_argument("--p", type=float, default=0.0)
        s.add_argument("--perfil", choices=sorted(PERFILES), default=None,
                       help="ruido t1t2 con valores de un procesador con fuente (heron: T1 160 µs, T2 130 µs, capa 68 ns, p_dep 0,0023)")
        s.add_argument("--t1-us", type=float, default=None, help="T1 en µs (con --t2-us y --capa-ns: ruido t1t2 desde tiempos)")
        s.add_argument("--t2-us", type=float, default=None, help="T2 en µs")
        s.add_argument("--capa-ns", type=float, default=None, help="duración de una capa en ns")
        s.add_argument("--objetivo", default=None, help="Pauli o suma de Paulis, p. ej. ZZ o \"ZZI+IZZ-0.5*ZIZ\" (por defecto Z en todos)")
        s.add_argument("--pruebas", nargs="*", default=None, help="cadenas de Pauli (por defecto X,Y,Z locales)")
        s.add_argument("--delta", type=float, default=0.02)
        s.add_argument("--json", help="guarda el resultado en este archivo")
        if nombre == "analizar":
            s.add_argument("--atacante", nargs="+", default=["mixto"], choices=["mixto", "general"])
            s.add_argument("--mitigacion", choices=MODOS, default=None,
                           help="daño sobre el valor corregido por reescalado (R9, R17): global = (1−p)^L; calibrado = ruidoso/ideal")
        if nombre == "pauli":
            s.add_argument("--k", type=int, default=None, help="capa del ataque (por defecto la última)")
            s.add_argument("--max-peso", type=int, default=None)
            s.add_argument("--gratis", action="store_true", help="añade las correlaciones gratis a las pruebas")
        if nombre == "recomendar":
            s.add_argument("--max-extra", type=int, default=1)
            s.add_argument("--sin-gratis", action="store_true")
            s.add_argument("--presupuesto-fijo", action="store_true")
            s.add_argument("--z", type=float, default=3.0)
    s = sub.add_parser("profundidad", help="Lema 3 sin simular: cota del daño con ruido despolarizante y L mínima")
    s.add_argument("--n", type=int, required=True)
    s.add_argument("--p", type=float, required=True)
    s.add_argument("--L", type=int, default=None, help="profundidad del circuito (para dar la cota)")
    s.add_argument("--eps", type=float, default=None, help="daño tolerable (para dar la L mínima)")
    s.add_argument("--json")
    a = ap.parse_args(argv)
    if a.orden == "profundidad":
        res = {"n": a.n, "p": a.p, "aviso": "solo ruido despolarizante (global o local); no vale para amortiguamiento"}
        print("Lema 3 (solo ruido despolarizante; objetivo de Pauli; atacante mixto o unitario; cota floja):")
        if a.L is not None:
            res["L"], res["cota"] = a.L, float(cota_lema3_sin_simular(a.n, a.L, a.p))
            triv = " (trivial: el daño de un Pauli nunca supera 2)" if res["cota"] >= 2 else ""
            res["trivial"] = res["cota"] >= 2
            print(f"  con L = {a.L}: D(k) ≤ {res['cota']:.4g} en todas las capas{triv}")
        if a.eps is not None:
            res["eps"], res["L_minima"] = a.eps, profundidad_minima(a.n, a.p, a.eps)
            print(f"  para garantizar D ≤ {a.eps} hace falta L ≥ {res['L_minima']}")
        if a.json:
            with open(a.json, "w", encoding="utf-8") as fh:
                json.dump(res, fh, indent=2, ensure_ascii=False)
        return res
    c = _circuito(a)
    objetivo = a.objetivo or "Z" * c.n
    pruebas = a.pruebas if a.pruebas is not None else pruebas_locales(c.n)

    if a.orden == "global":
        r = dano_ruido_global(c, objetivo, pruebas, a.delta)
        res = {"n": c.n, "L": c.L, "p": c.p, "delta": a.delta, "objetivo": objetivo, "pruebas": pruebas,
               "dano_maximo_todas_las_capas": r.valor, "incidencias_solver": len(r.incidencias)}
        print(f"Lema 1: D(k) = {r.valor:.6f} para todas las capas k = 1..{c.L}")
    elif a.orden == "recomendar":
        res = recomendar(c, objetivo, pruebas, a.delta, a.max_extra, not a.sin_gratis, a.presupuesto_fijo, a.z)
        print(informe_recomendacion(res))
        if c.ruido != "ninguno":
            res["senal_restante"] = senal_restante(c, objetivo)
            av = aviso_ruido_total(res["senal_restante"])
            if av:
                print("\n" + av)
    elif a.orden == "pauli":
        if a.gratis:
            pruebas = list(pruebas) + [P for P in correlaciones_gratis(c.n, objetivo) if P not in pruebas]
        res = buscar_ataques_pauli(c, objetivo, pruebas, a.delta, a.k, a.max_peso)
        print(informe_ataques_pauli(res, a.delta))
    elif a.orden == "cota":
        res = {"capas": [{"k": k, "cota_mixto": cota_sin_pruebas(c, objetivo, k, "mixto"),
                          "cota_general": cota_sin_pruebas(c, objetivo, k, "general")} for k in range(1, c.L + 1)]}
        print("Cota sin pruebas (Lema 2): D(k) ≤ ... para cualquier conjunto de pruebas y δ")
        for f in res["capas"]:
            print(f"  k = {f['k']:2d}: mixto ≤ {f['cota_mixto']:.4f}   general ≤ {f['cota_general']:.4f}")
        if c.ruido in ("global", "local"):
            res["cota_lema3"] = cota_ruido_unital(c, objetivo)
            print(f"Lema 3 (ruido despolarizante): mixto ≤ {res['cota_lema3']:.4f} en todas las capas")
        elif c.ruido in ("amortiguamiento", "t1t2"):
            print("Aviso (R8, R12): con ruido no unital el daño de las últimas capas no se apaga del todo, pero el residuo "
                  "escala como √γ y es pequeño con ruido de chips actuales; lo que más ayuda son las pruebas de correlación.")
        l4 = cota_lema4(c, objetivo, pruebas, a.delta)
        res["lema4"] = l4
        if l4["cota"] is not None:
            print(f"Lema 4 (identidad del SWAP; cualquier atacante y capa): D ≤ {l4['cota']:.4f} "
                  f"(términos cubiertos: {', '.join(l4['cubiertos'])})")
        else:
            g = [P for P in correlaciones_gratis(c.n, objetivo) if P not in pruebas]
            l4g = cota_lema4(c, objetivo, list(pruebas) + g, a.delta)
            res["lema4_con_gratis"] = l4g
            if l4g["cota"] is not None:
                print(f"Lema 4: con estas pruebas no aplica; si añades las correlaciones gratis, D ≤ {l4g['cota']:.4f} "
                      f"en cualquier capa y con cualquier atacante (términos cubiertos: {', '.join(l4g['cubiertos'])})")
    else:
        if a.mitigacion:
            if "mixto" not in a.atacante:
                sys.exit("--mitigacion necesita el atacante mixto")
            res = analizar_mitigado(c, objetivo, pruebas, a.delta, a.mitigacion, tuple(a.atacante))
            res["senal_restante"] = res["mitigacion"]["factor"] if a.mitigacion == "calibrado" else senal_restante(c, objetivo)
            print(informe_markdown(res)); print(informe_mitigacion(res))
        else:
            res = analizar(c, objetivo, pruebas, a.delta, tuple(a.atacante))
            res["senal_restante"] = senal_restante(c, objetivo) if c.ruido != "ninguno" else None
            print(informe_markdown(res))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=2, ensure_ascii=False)
    return res


if __name__ == "__main__":
    main()
