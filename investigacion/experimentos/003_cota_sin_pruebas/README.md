# Experimento 003 — Lema 2: daño sin pruebas, monotonicidades y H2 con 3 cúbits

**Iteración 4, 2026-12-03.** Demostración en `../../demostraciones/lema2_cota_sin_pruebas.md`. Usa `qguard`.

```
python -W ignore cota.py                     # ~30 s → resultados.json
python -W ignore control_local_3cubits.py    # ~1 min → control_local_3cubits.json
```
Salida completa en `salida.txt`.

| Comprobación | Resultado |
|---|---|
| (a) T (forma cerrada) = SDP sin pruebas, 9 casos × 2 atacantes | error ≤ 5,1·10⁻⁹ |
| (b) D(k; δ = 0,02) ≤ T(k), barridos de 001 (1200 pares) | 0 violaciones |
| (c) amp(O_k) no decrece con k (570 pasos) | 0 violaciones |
| (d) Ky Fan de ρ_k crece de k a k+1 | global 0/190, local 0/190, **amortiguamiento 57/190** |
| (e) D(20)/D(1) frente a T(20)/T(1), media de 10 circuitos | global 1,00/1,00; local 1,11/1,03; amortiguamiento 1,96/1,54 |
| (f) 3 cúbits, L = 6, δ = 0,02, ZZZ, D(6)/D(1) | amortiguamiento 1,15–1,48; local 1,09–1,30; global 1,00 |

(f) por semilla y p (amortiguamiento / local): s11 p0,05: 1,18/1,16; s11 p0,1: 1,48/1,30; s12 p0,05: 1,15/1,09;
s12 p0,1: 1,36/1,17. El amortiguamiento crece más en los 4 casos, pero la diferencia es menor que con 2 cúbits y L = 20.
