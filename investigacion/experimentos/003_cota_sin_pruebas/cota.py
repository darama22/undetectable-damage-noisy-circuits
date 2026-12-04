"""
Experimento 003 (iteración 4): Lema 2 — daño sin pruebas en forma cerrada y monotonicidades.

T_mu(k)  = max(M_k - t_k, t_k - m_k),  M_k = Σ λ↓(ρ_k)·λ↓(O_k),  m_k = Σ λ↓(ρ_k)·λ↑(O_k),  t_k = Tr(O_k ρ_k)
T_gen(k) = max(λmax(O_k) - t_k, t_k - λmin(O_k))
con O_k = Φ_k†(O) (resto del circuito en imagen de Heisenberg). Afirmaciones a comprobar:
  (a) T es exactamente la SDP sin pruebas (δ = ∞);   (b) D(k; δ) ≤ T(k);
  (c) amplitud de O_k = λmax − λmin no decrece con k (cualquier ruido);
  (d) con ruido unital, las sumas de Ky Fan de λ↓(ρ_k) no crecen con k (el estado se desordena);
      con amortiguamiento pueden crecer.
  (e) ¿explica T(k) la forma de D(k)? (cociente D(L)/D(1) frente a T(L)/T(1), correlación).
  (f) Ruptura: ¿se mantiene H2 (D crece con k con amortiguamiento) con 3 cúbits?
Uso: python cota.py   (≈ 3-4 min)
"""
import json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, dano_en_capa
from qguard.dano import dano_maximo
from qguard.paulis import pauli, pruebas_locales

def cotas(c, O, k):
    rho = c.estado_antes_del_ataque(k); Ok = c.heisenberg(O, k)
    lr = np.sort(np.linalg.eigvalsh(rho))[::-1]; lo = np.sort(np.linalg.eigvalsh(Ok))
    t = np.trace(Ok @ rho).real
    M, m = float(lr @ lo[::-1]), float(lr @ lo)
    return {"T_mu": max(M - t, t - m), "T_gen": max(lo[-1] - t, t - lo[0]),
            "amplitud_Ok": lo[-1] - lo[0], "kyfan_rho": np.cumsum(lr)[:-1].tolist(), "lambda1": lr[0]}

out = {}; t0 = time.time()
EXP1 = os.path.join(AQUI, "..", "001_dos_cubits")
# --- (a): T = SDP sin pruebas, algunos casos ---
err_a = 0
for ruido in ("local", "amortiguamiento", "global"):
    c = circuito_aleatorio(2, 6, 3, ruido=ruido, p=0.1)
    for k in (1, 3, 6):
        T = cotas(c, pauli("ZZ"), k)
        rho = c.estado_antes_del_ataque(k); Ok = c.heisenberg(pauli("ZZ"), k)
        err_a = max(err_a, abs(dano_maximo(rho, Ok, [], 0.0, "mixto").valor - T["T_mu"]),
                    abs(dano_maximo(rho, Ok, [], 0.0, "general").valor - T["T_gen"]))
out["a_err_max_T_vs_SDP_sin_pruebas"] = err_a
print(f"(a) |T - SDP sin pruebas| max = {err_a:.2e}")

# --- (b)-(e): barridos del experimento 001 ---
res = {}
for ruido in ("global", "local", "amortiguamiento"):
    datos = json.load(open(os.path.join(EXP1, f"barrido_{ruido}.json")))
    L = datos["L"]; filas = []
    viol_b = viol_c = viol_d = 0; crece_kf = 0
    for s in range(1, 6):
        for p in (0.05, 0.1):
            c = circuito_aleatorio(2, L, s, ruido=ruido, p=p)
            Tk = [cotas(c, pauli("ZZ"), k) for k in range(1, L + 1)]
            D = [next(x for x in datos["datos"] if x["semilla"] == s and x["p"] == p and x["k"] == k)
                 for k in range(1, L + 1)]
            for k in range(L):
                viol_b += D[k]["mixto"] > Tk[k]["T_mu"] + 1e-6
                viol_b += D[k]["general"] > Tk[k]["T_gen"] + 1e-6
                if k:
                    viol_c += Tk[k]["amplitud_Ok"] < Tk[k-1]["amplitud_Ok"] - 1e-9
                    inc = any(a > b + 1e-9 for a, b in zip(Tk[k]["kyfan_rho"], Tk[k-1]["kyfan_rho"]))
                    crece_kf += inc
            Dm = np.array([d["mixto"] for d in D]); Tm = np.array([t["T_mu"] for t in Tk])
            filas.append({"semilla": s, "p": p, "D_mu_L/D_mu_1": Dm[-1]/Dm[0], "T_mu_L/T_mu_1": Tm[-1]/Tm[0],
                          "corr_D_T": float(np.corrcoef(Dm, Tm)[0, 1]) if Dm.std() > 1e-9 else None,
                          "D_mu_sobre_T_mu_medio": float((Dm/Tm).mean()),
                          "lambda1_rho_k1": Tk[0]["lambda1"], "lambda1_rho_kL": Tk[-1]["lambda1"],
                          "amplitud_O_k1": Tk[0]["amplitud_Ok"], "amplitud_O_kL": Tk[-1]["amplitud_Ok"]})
    res[ruido] = {"violaciones_D_mayor_que_T": int(viol_b), "violaciones_amplitud_decrece": int(viol_c),
                  "pasos_con_kyfan_creciente": int(crece_kf), "pasos_totales": 10 * (L - 1), "filas": filas}
    f = filas
    print(f"{ruido}: viol(b)={viol_b} viol(c)={viol_c} kyfan crece en {crece_kf}/{10*(L-1)} pasos | "
          f"D(L)/D(1) medio={np.mean([x['D_mu_L/D_mu_1'] for x in f]):.2f}  T(L)/T(1) medio={np.mean([x['T_mu_L/T_mu_1'] for x in f]):.2f} "
          f"| λ1(ρ) k=1→L: {np.mean([x['lambda1_rho_k1'] for x in f]):.3f}→{np.mean([x['lambda1_rho_kL'] for x in f]):.3f} "
          f"| amplitud O_k k=1→L: {np.mean([x['amplitud_O_k1'] for x in f]):.3f}→{np.mean([x['amplitud_O_kL'] for x in f]):.3f}")
out["barridos_001"] = res

# --- (f): 3 cúbits con amortiguamiento ---
f3 = []
for s in (11, 12):
    for p in (0.05, 0.1):
        c = circuito_aleatorio(3, 6, s, ruido="amortiguamiento", p=p)
        Dk = [dano_en_capa(c, k, "ZZZ", pruebas_locales(3), 0.02, "mixto").valor for k in range(1, 7)]
        Tk = [cotas(c, pauli("ZZZ"), k)["T_mu"] for k in range(1, 7)]
        f3.append({"semilla": s, "p": p, "D_k": Dk, "T_k": Tk, "D6/D1": Dk[-1]/Dk[0],
                   "viol_D_mayor_T": int(sum(d > t + 1e-6 for d, t in zip(Dk, Tk)))})
        print(f"(f) 3 cúbits s={s} p={p}: D(k)={np.round(Dk,4).tolist()}  D6/D1={Dk[-1]/Dk[0]:.2f}")
out["f_3cubits_amortiguamiento"] = f3
out["seg"] = time.time() - t0
json.dump(out, open(os.path.join(AQUI, "resultados.json"), "w"), indent=2, default=float)
print(f"total {out['seg']:.0f}s")
