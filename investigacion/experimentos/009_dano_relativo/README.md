# Experimento 009 — Daño relativo a la señal (H15) y corolario del Lema 1 con mitigación

**Iteración 14, 2026-12-03.** Sin simulaciones nuevas largas (≈ 1 min).

```
python -W ignore relativo.py     # (a) y (b) → salida.txt, resultados.json
python -W ignore corolario.py    # corolario con estado ideal fijo → salida_corolario.txt, corolario.json
```

## (a) Daño relativo con los circuitos del exp. 008 (n = 3, p = 0,1)
Peor daño D* = max_k D(k) (k ∈ {1, L/2, L}) frente a la señal honesta s = |⟨ZZZ⟩| ruidosa.
- **En los 60 circuitos D* > s**: el atacante puede mover el resultado más que todo el valor honesto.
- La mediana de D*/s no baja con L: Haar local 10,0 / 13,2 / 6,5; ladrillo local 5,7 / 11,5 / 67,0; Haar amort.
  7,9 / 8,6 / 8,7; ladrillo amort. 6,9 / 18,3 / 8,8 (L = 8 / 16 / 24).
- **Limitación:** en circuitos aleatorios ⟨ZZZ⟩ honesto es casi 0 (señal media 0,0006–0,07), así que esta razón es ruidosa
  y poco representativa de un algoritmo real con señal grande. Por eso (b).

## (b) Corolario del Lema 1 con mitigación (`demostraciones/corolario_lema1_mitigacion.md`)
Ruido global; daño sobre el valor corregido D₀(δ/η^L) para 10 estados ideales fijos (Haar y ladrillo, n = 3), L = 0..40:
- **no decreciente en 10/10**; p. ej. Haar 901: 0,72 (L = 0) → 0,86 (16) → 1,01 (24) → 1,21 (40) = daño sin pruebas.
- Satura en el daño sin pruebas hacia L = 32–40 (δ/η^L = 0,58–1,35).
- Control: qguard (`dano_ruido_global`) con L = 8 coincide con η^8·D₀(δ/η^8) con error 1,1·10⁻¹⁶.
- Nota: la primera versión de (b) en `relativo.py` comparaba circuitos distintos para cada L (las semillas dependen de
  L), y por eso no era monótona; se conserva en `salida.txt`, pero la comparación válida es `corolario.py`.
