# Experimento 001 — Daño máximo indetectable por capa, 2 cúbits

Experimento previo al bucle de investigación (anterior a la iteración 1). Los archivos se han movido
aquí sin cambiar su contenido. Descripción completa del modelo y resultados en `CONTEXTO.md`, sección 4.

- `max_dano.py`: cálculo de D(k) (atacantes unitario, mixto-unitario y canal general).
- `figura.py`: genera `figura_dano_por_capa.png` a partir de los `barrido_*.json`.
- `barrido_local.json`, `barrido_global.json`, `barrido_amortiguamiento.json`: L = 20, δ = 0,02,
  semillas 1–5, ejecutados con `--sin_unitario`.

Reproducir (ejemplo):
```
python max_dano.py --L 20 --ps 0.01 0.05 0.1 --semillas 1 2 3 4 5 --sin_unitario --ruido amortiguamiento --salida barrido_amortiguamiento.json
python figura.py
```

Comprobaciones posteriores sobre estos datos:
- Iteración 1: los 400 valores de `barrido_global.json` coinciden con el Lema 1 (error ≤ 9,1·10⁻⁸).
- Iteración 1: en k = 1, general = mixto en los tres barridos (≤ 3,2·10⁻⁸), como predice la Observación del Lema 1.
