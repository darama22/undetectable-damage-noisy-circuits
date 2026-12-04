# Experimento 006 — Atacante de una sola puerta frente a puerta aleatoria por shot (H3)

**Iteración 9, 2026-12-03.** 2 cúbits, L = 10, p = 0,1, δ = 0,02, pruebas locales, objetivo ZZ; 3 ruidos × 3 circuitos ×
k ∈ {1, 5, 10}. Mixto-unitario: SDP exacta (qguard). Unitario: no convexo → dos optimizadores independientes (SLSQP con
restricciones; penalización creciente + L-BFGS-B), con 10 y 25 reinicios cada uno y semillas distintas.

```
python -W ignore unitario.py --ruido amortiguamiento --p 0.1 --semillas 3 --reinicios 25 --salida r_amortiguamiento_s3.json
```
(9 procesos en paralelo, ≈ 10 min; el script es reanudable: si se corta, se relanza y salta lo ya hecho.)

## Resultados (cociente D_unitario / D_mixto)
| ruido | k = 1 (estado puro) | k = 5 | k = 10 | media |
|---|---|---|---|---|
| global | 1,000 / 0,998 / 1,000 | igual que k = 1 (Lema 1) | igual | 0,999 |
| local | 1,000 / 0,952 / 0,937 | 1,000 / 0,985 / 0,967 | 1,000 / 1,000 / 1,000 | 0,982 |
| amortiguamiento | 1,000 / 0,886 / **0,771** | 1,000 / 0,974 / 0,965 | 1,000 / 1,000 / 1,000 | 0,955 |

- Los 4 cálculos del unitario (2 métodos × 2 números de reinicios) coinciden en las 27 filas (discrepancia máxima < 10⁻⁴):
  la diferencia con el mixto **no es un fallo del optimizador**.
- Caso de CONTEXTO.md (amortiguamiento, p = 0,1, semilla 3, k = 1): 0,1297 frente a 0,1683, reproducido.
- La diferencia es mayor cuando el estado atacado es puro (k = 1) y desaparece en k = L (9/9 casos, pureza 0,28–0,38).
- Primer intento perdido al apagarse el ordenador (sin datos guardados); relanzado con el script reanudable.
