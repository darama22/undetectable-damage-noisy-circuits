# Si corriges el ruido, también corriges al tramposo

*Q-DAY 03 · iteración 30 · 2026-12-03 · Daniel Ramírez Atienza*

En la entrada anterior vimos que, cuando no te fías del ordenador cuántico de la nube, lo que te protege son las
comprobaciones que haces sobre los resultados, no el ruido. Hoy toca la otra cara: **qué pasa cuando intentas quitar el
ruido**.

Los ordenadores cuánticos actuales son ruidosos. Cuanto más largo es el circuito, más se "apaga" el número que buscas: si
de verdad vale 1, la máquina te devuelve 0,8, luego 0,5, luego 0,2… Un truco muy usado para corregirlo es **reescalar**.
Si sabes que el ruido multiplica el resultado por 0,2, divides lo que mides entre 0,2. Es lo que, en versiones más
sofisticadas, hacen las técnicas de *mitigación de errores*.

El problema es que ese número por el que divides **también multiplica lo que el tramposo haya movido**. Y las
comprobaciones las haces sobre los datos tal como salen de la máquina, con el margen que te permiten tus disparos (aquí,
0,02). Si después divides entre 0,2, un cambio que pasó por debajo de ese margen se convierte en uno cinco veces mayor.

![Daño sobre el valor corregido frente a la profundidad](03_figura_corregir_el_ruido.png)

**Cómo leer la figura.** Cada línea es un circuito de 3 cúbits distinto (10 en total). En horizontal, cuántas capas de
ruido tiene el circuito. En vertical, cuánto puede mover un tramposo el resultado **ya corregido** sin que salte ninguna
comprobación. Las líneas discontinuas marcan el daño que podría hacer **si no hubiera ninguna comprobación**.

**Lo que se ve:**
1. **Todas las líneas suben.** Cuanto más profundo es el circuito, más daño indetectable queda sobre el valor que de
   verdad usas. Está **demostrado** para el ruido despolarizante global: es un corolario corto del primer lema del
   proyecto. En los 10 circuitos se comprueba numéricamente.
2. **Hacia las 30–40 capas, las líneas tocan su discontinua.** A partir de ahí tus comprobaciones ya no sirven para
   nada: el tramposo puede hacer lo mismo que si no comprobaras.
3. **No es solo cosa del ruido "de libro".** Con circuitos QAOA (los que se usan para problemas de optimización) y con
   ruido que actúa cúbit a cúbit pasa lo mismo, y además las comprobaciones "gratis" de la entrada anterior pierden su
   ventaja antes: con 200 capas de ese ruido, ninguna.

**¿Hay salida?** Sí, pero cuesta: para mantener la misma protección sobre el valor corregido hay que estrechar el
margen en la misma proporción, y eso pide un número de disparos que crece exponencialmente con la profundidad. Es el
coste ya conocido de la mitigación de errores; lo que añade este proyecto es leerlo como **pérdida de capacidad de
detección**.

**Mensaje para quien usa la nube cuántica:** si corriges el ruido de tus resultados, calcula el riesgo sobre el valor
corregido, no sobre el crudo. La herramienta `qguard` lo hace con una opción
(`python -m qguard analizar … --mitigacion calibrado`).

*Qué está demostrado y qué no.* La subida con la profundidad está **demostrada** solo para ruido despolarizante global y
corrección por reescalado; con ruido cúbit a cúbit y con QAOA está **comprobada numéricamente** en casos pequeños (3–4
cúbits), no demostrada. Son cálculos exactos (programas semidefinidos), no medidas en un ordenador real. Otros trabajos
han visto, de forma experimental, que la mitigación puede empeorar los resultados o abrir puertas a ataques
(arXiv:2609.38713; QNBAD, NDSS 2026). Datos y código: `investigacion/experimentos/009_dano_relativo/` y
`016_mitigacion_qaoa/`.
