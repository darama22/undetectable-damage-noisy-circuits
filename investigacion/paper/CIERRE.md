# Cierre del paper: corrección tras la revisión (iteración 42, 2026-12-03)

Corrección del paper sin investigar nada nuevo, tras la lectura de un revisor. La versión anterior se conserva en
`paper_final_v1_it39.md`.

## 1. Verificación de las 31 referencias

**Cómo se verificó:**
- **Con arXiv:** las 29 referencias con identificador de arXiv se comprobaron en su página de arXiv (título, autores,
  fecha de la primera versión y "journal reference", si la hay). También se leyó el resumen de las que el paper
  describe, para comprobar que la descripción cuadra.
- **Con la web del editor o del congreso:** la [21] (NDSS), la versión de revista de la [4] (copia de los autores) y la
  revista de la [28] (repositorio de la TU Wien, que da el DOI de la revista).
- **La [31]:** la página de IBM responde.

**Columnas de la tabla:**
- **Título:** ✔ = coincidía; ✘ = estaba mal o era una descripción.
- **Autores:** "faltaban" = el paper no los daba.
- **Corrección:** lo que se cambió.

| Ref. | Identificador | Título | Autores | Revista / año verificados | Corrección |
|---|---|---|---|---|---|
| [1] | arXiv:2402.01552 | ✘ (descripción) | faltaban (Roy, Das, Ghosh) | arXiv 2024 | título exacto; descripción ajustada al resumen (troyano H o X en varias posiciones, sin cambiar la profundidad, más un clasificador) |
| [2] | arXiv:2502.08880 | ✘ (otro subtítulo) | faltaban (John, Golla, Wang) | arXiv 2025 | título exacto ("Controlled Activation…"); la descripción "puertas en huecos libres" no salía del resumen: ahora "troyano que se activa solo con ciertas entradas" |
| [3] | arXiv:2605.25066 | ✘ (incompleto) | ✔ | arXiv 2026 | título completo |
| [4] | arXiv:2408.11203 | ✘ ("QuanGuard" es el nombre de la versión de revista) | faltaban dos (Wu, Hu, Li) | ICCAD 2024; revista: IEEE Trans. Comput. 75(3), 2026, con otro título | se citan las dos versiones con su título; texto: "Wu, Hu and Li [4]" |
| [5] | arXiv:2510.08548 | ✘ (se usaba el nombre de un recurso del resumen, "Secure Delegated Observable Estimation") | faltaban (Yang, Kashefi, Ollivier) | arXiv 2025 | título exacto: "Verifiable blind observable estimation" (el revisor tenía razón) |
| [6] | arXiv:2005.01510 | ✘ (incompleto) | ✔ | arXiv 2020 | título completo, iniciales comprobadas |
| [7] | arXiv:2607.25704 | ✔ | faltaba la inicial de Yang | arXiv 2026 | inicial añadida |
| [8] | arXiv:2209.11872 | ✘ (descripción) | ✔ | arXiv 2022 | título exacto; "manipulación oculta en las tasas de error" no salía del resumen: ahora "manipula parámetros de entrada y resultados de medida" |
| [9] | arXiv:2305.01826 | ✔ | ✔ | arXiv 2023 | año añadido |
| [10] | arXiv:2504.07875 | ✘ (descripción) | faltaban (Tan, Choudhury, Basu, Szefer) | arXiv 2025 | título exacto; "QAOA de 4 cúbits con cuatro pulsos" no salía del resumen: ahora "cambia la distribución de salida en IBM y Rigetti" |
| [11] | arXiv:2609.17150 | ✘ (incompleto, con "(…)") | faltaban tres | arXiv 2026 | título y autores completos; la descripción "sin ruido de hardware" no salía del resumen y se quita |
| [12] | arXiv:2611.26436 | ✔ | faltaban (Gragera Garces, Heunen, Marina) | arXiv 2026 | autores; la descripción se ajusta al resumen (un nodo que miente no se distingue del ruido de lectura) |
| [13] | arXiv:2611.05722 | ✔ (con mayúsculas corregidas) | ✔ | arXiv 2026 | — |
| [14] | arXiv:1811.09709 | ✔ | ✔ | New J. Phys. 21, 113038 (2019) | revista añadida |
| [15] | arXiv:2409.03995 | ✔ | ✔ | Adv. Quantum Technol. 9(2), e00337 (2026) | — |
| [16] | arXiv:2511.22844 | ✔ | faltaban (Broadbent, Nevin) | arXiv 2025 | autores |
| [17] | arXiv:2110.09793 | ✔ | ✔ (inicial de Kottmann añadida) | Phys. Rev. Research 4, 033217 (2022) | — |
| [18] | arXiv:2406.01470 | ✘ (descripción inventada: "SDP-based infidelity thresholds") | faltaban (Zhang, Li, Liu, Shang) | Adv. Quantum Technol. 8, 2400575 (2025) | título exacto: "Verification of entangled states under noisy measurements"; se quita "SDP" de la descripción |
| [19] | arXiv:2510.22418 | ✔ | faltaba (Miranskyy) | arXiv 2025 | autor |
| [20] | arXiv:2609.38713 | ✔ | ✔ | arXiv 2026 | — |
| [21] | NDSS 2026 (no está en arXiv) | ✔ (salvo "Zero Noise", sin guion) | iniciales añadidas (C. Chu, Q. Lou, F. Chen, L. Jiang) | página del NDSS Symposium 2026 | — |
| [22] | arXiv:0707.4428 | ✘ (abreviado) | ✔ | Phys. Rev. Lett. 100, 050501 (2008) | título y revista |
| [23] | arXiv:0808.0859 | ✘ (abreviado) | ✔ | Phys. Rev. A 79, 032326 (2009) | título y revista |
| [24] | arXiv:0809.4394 | ✔ | faltaban (Parashar, Rana) | Phys. Rev. A 80, 012319 (2009) | autores y revista |
| [25] | arXiv:quant-ph/0405165 | ✔ | ✔ | Phys. Rev. Lett. 94, 060501 (2005) | revista |
| [26] | arXiv:quant-ph/0409132 | ✔ | ✔ | AIP Conf. Proc. 734, 234 (2004) | revista |
| [27] | arXiv:2403.13927 | ✘ (incompleto) | faltaban (7 autores) | Nature Physics 22, 751 (2026) | título, autores y revista |
| [28] | arXiv:2601.16317 | ✘ (descripción) | iniciales añadidas | **Phys. Rev. Lett. 137, 190401 (2026), DOI 10.1103/wg2x-z2vm**: confirmado en el repositorio de la TU Wien | título exacto. **La cita a PRL es correcta**: el revisor no la encontró porque arXiv no la recoge en su "journal reference" (allí pone un informe de RIKEN) |
| [29] | arXiv:2606.20123 | ✔ | ✔ | arXiv 2026 | — |
| [30] | arXiv:2407.17405 | ✔ | faltaban 10 | PRX Quantum 6, 020360 (2025) | autores y revista |
| [31] | documentación de IBM | ✔ | — | página accesible (diciembre 2026) | — |

**Lo que queda sin comprobar del todo:**
- **[4], versión de revista:** solo se ha visto la copia de los autores y el resultado de un buscador, no la página de
  IEEE Xplore.
- **[21]:** se ha comprobado con la página del NDSS, no con las actas.
- **[12], apellido de la primera autora:** arXiv lo da como "Garces, Maria Gragera"; se ha escrito "M. Gragera Garces"
  (apellido compuesto). Hay que confirmarlo con el PDF.

**Lección:** en las iteraciones anteriores varias descripciones de trabajos ajenos salieron de memoria y no del resumen.
Ahora todas se han contrastado con el resumen. Lo que el paper dice de [3] (su Teorema 5.1) viene de leer el texto
completo en la it. 30 y no se ha vuelto a comprobar.

## 2. Otros cambios

**Abstract.** Pasa de 363 a 226 palabras.

**Modelo, nuevo párrafo "Where the reference values come from":**
- **Qué reconoce:** suponer que el usuario conoce los valores honestos es una limitación fuerte.
- **De dónde pueden salir esos valores:**
  - simetrías del problema;
  - circuitos espejo o de Clifford;
  - marginales de pocos cúbits que se pueden simular;
  - ejecuciones de confianza anteriores.
- **Cómo hay que leer las cifras:** son lo mejor que puede esperar un usuario que tenga esas referencias.

**Estructura.**
- **Cuerpo:** quedan cuatro resultados principales:
  - 4.1: las comprobaciones de un cúbit son débiles;
  - 4.2: la defensa gratis, con el Lema 4 y cómo se apaga con el ruido;
  - 4.3: el contraejemplo del estado gato;
  - 4.4: el ruido no protege.
- **Apéndice C:** pasan aquí el atacante unitario frente al mixto (C.1), la meseta √γ con el Lema 2 (C.2) y la capa más
  vulnerable (C.3).
- **Apéndice B:** sus remisiones se han actualizado.

**Lema 4.** El texto dice ahora que la identidad XX + YY + ZZ = 2·SWAP − I es conocida y que lo nuevo es su uso como
garantía de las comprobaciones gratis. Se dice también en Limitaciones.

**Forma.**
- Se quita "Final version"; ahora pone "Preprint".
- Quedan dos huecos para rellenar, **[EMAIL]** y **[REPOSITORY URL]**: en la cabecera y en Data and Code Availability.
- Las opciones de `qguard` en español (`--perfil`, `--capa-ns`, `--mitigacion`) se explican en inglés.

## 3. Pendiente para Daniel antes de enviarlo

1. **Huecos:** rellenar [EMAIL] y [REPOSITORY URL].
2. **Uso de IA:** decidir si se añade una declaración de uso de herramientas de IA, si el sitio donde se envíe la pide.
   Es una decisión del autor.
3. **Agradecimientos:** añadirlos si procede.
4. **Revisión:** que lo lea un profesor.
