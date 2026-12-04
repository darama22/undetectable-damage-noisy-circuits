# Experimento 008 — Profundidad: ¿se apaga el daño indetectable? (H13, H14, Lema 3)

**Iteración 12, 2026-12-03.** n = 3, p = 0,1, δ = 0,02, pruebas locales, objetivo ZZZ, atacante mixto-unitario (k = 1:
SDP general, exacta por R2). L ∈ {8, 16, 24}, k ∈ {1, L/2, L}, 5 circuitos por caso (semillas 1000L + 300 + 1..5; los
mismos circuitos para los dos ruidos dentro de cada tipo). Dos tipos de circuito: capas de Haar sobre todo el registro
y ladrillo de puertas de 1 y 2 cúbits. Cada fila guarda también la cota sin pruebas del Lema 2 (T_mu).

```
python -W ignore profundidad.py --tipo ladrillo --ruido local --salida r_ladrillo_local.json   # (×4, en paralelo, ≈ 3 min)
python analizar.py; python romper.py; python -W ignore cota_mezcla.py; python figura.py
```

## D(L)/D(1) (media de 5 circuitos; `salida.txt`)
| tipo | ruido | L = 8 | L = 16 | L = 24 |
|---|---|---|---|---|
| Haar | local | 1,25 | 1,16 | 1,20 |
| Haar | amortiguamiento | 1,57 | 2,92 | **7,00** |
| ladrillo | local | 1,65 | 1,46 | 1,39 |
| ladrillo | amortiguamiento | 1,67 | 2,79 | **6,42** |

- Emparejado (mismo circuito), amortiguamiento > local en el cociente: L = 8: 5/5 (Haar), 3/5 (ladrillo); **L = 16 y 24: 20/20**.
- **Daño absoluto en la última capa** (`salida_romper.txt`): con amortiguamiento se mantiene (L = 24: 0,21–0,29); con ruido
  local se apaga (L = 24: 0,005–0,010). En la primera capa se apaga con los dos.
- H13 (el ladrillo mezcla menos y por eso el ruido local depende más de k): el cociente con ladrillo y ruido local baja
  1,65 → 1,46 → 1,39 al crecer L, hacia el de Haar (≈ 1,2), pero con mucha dispersión (1,05–1,85 en L = 24). Apoyo débil.

## Intento de romperlo y mecanismo
- 0 violaciones de la cota del Lema 2 en las 120 filas con k > 1.
- `cota_mezcla.py`: la cota D_mu(k) ≤ amp(O_k)·‖ρ_k − I/d‖₁ (el ataque mixto-unitario deja fijo I/d) se cumple en 180/180
  (D/cota = 0,19–0,60). Sus factores lo explican todo: amp(O_1) se apaga con los dos ruidos; ‖ρ_L − I/d‖₁ se apaga con
  ruido local (0,31 → 0,05 → 0,008) pero **no** con amortiguamiento (0,57 → 0,35 → 0,27, Haar).
- `salida_lema3.txt`: el Lema 3 (`demostraciones/lema3_ruido_unital_apaga.md`) se cumple en 90/90 filas con ruido local;
  es flojo (D/cota = 0,01–0,14).
