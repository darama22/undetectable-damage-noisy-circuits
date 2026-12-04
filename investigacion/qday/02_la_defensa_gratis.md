# ¿Qué protege de verdad cuando no te fías del ordenador cuántico? Las pruebas, no el ruido

*Q-DAY 02 · iteración 20 · 2026-12-03 · Daniel Ramírez Atienza*

Imagina que mandas un circuito a un ordenador cuántico en la nube. No puedes ver lo que hace la máquina: solo te
devuelve números. Para quedarte tranquilo, haces unas comprobaciones baratas. Por ejemplo, miras si cada cúbit, por
separado, da lo que debería dentro de un margen (aquí, 0,02). Si todo cuadra, aceptas el resultado.

La pregunta de este proyecto es **cuánto puede cambiar un proveedor tramposo el número que te importa sin que ninguna de
esas comprobaciones salte**. Lo llamamos *máximo daño indetectable*. El número que nos importa aquí es una correlación
entre los tres cúbits, que va de −1 a +1.

![Daño indetectable con pruebas locales y con correlaciones gratis](02_figura_pruebas_gratis.png)

**Cómo leer la figura.** Cada barra es el mayor cambio que pasa todas las comprobaciones, en la capa más dañina del
circuito, con la media de 5 circuitos de 3 cúbits.
- Barras rojas: solo se comprueba cada cúbit por separado.
- Barras azules: además se comprueban las correlaciones entre parejas de cúbits que salen **gratis** de las mismas
  medidas. No hacen falta más disparos, solo hacer más cuentas con los datos que ya tienes.
- Tres paneles: circuitos de 10, 50 y 200 capas.
- En cada panel hay tres tipos de ruido: sin ruido, un ruido "de libro" (despolarizante) y uno parecido al de los
  procesadores IBM Heron actuales.

**Lo que se ve:**
1. **Con comprobaciones solo locales, el tramposo tiene mucho margen.** Puede mover la correlación casi 1 de un rango de
   2 sin que nada salte (con 10 capas).
2. **Añadir las correlaciones gratis quita entre el 41 % y el 62 % del peor caso**, con cualquier ruido y profundidad. Es
   la defensa más barata que existe.
3. **El tipo de ruido casi no importa** (la barra "despol." y la "Heron" son casi iguales, un 2–5 % de diferencia). Tampoco
   importa mucho en qué capa ataque: como mucho un 12 %.
4. **Que el daño baje con 200 capas no es una buena noticia.** El ruido borra la trampa, pero borra igual la señal que
   buscabas. Si corriges el ruido reescalando el resultado, la trampa vuelve a crecer con la profundidad. Eso está
   demostrado para el ruido despolarizante global.

**¿Y el ruido de relajación (T1)?** En iteraciones anteriores vimos que ese ruido deja una "puerta trasera" al final de
circuitos muy largos. Es un resto de daño que no desaparece con la profundidad. Su tamaño crece como la raíz cuadrada de
la relajación por capa. Con los valores de los procesadores actuales sale muy pequeño (≈0,006), por debajo del margen de
las comprobaciones. Es un efecto real pero, hoy, menor.

**Mensaje para quien usa la nube cuántica:** no cuentes con que el ruido te proteja. Calcula también las correlaciones
que ya tienes en los datos. La herramienta `qguard` de este proyecto hace esa cuenta para tu circuito y te recomienda qué
comprobación añadir y cuántos disparos cuesta.

*Qué está demostrado y qué no.* Las cifras de la figura son **cálculos numéricos exactos** (programas semidefinidos) en
circuitos aleatorios pequeños (3 cúbits), no medidas en un ordenador real. Los parámetros "tipo Heron" salen de
artículos y documentación que aún tengo que contrastar con una calibración concreta. Datos y código:
`investigacion/experimentos/013_regimen_practico/`.

> **Corrección (iteración 33).** "Con cualquier ruido y profundidad" era demasiado. Repetido con valores de Heron sacados
> de fuentes concretas y una capa el doble de larga (más ruido por capa), la defensa gratis sigue quitando 51 % con 10 capas
> y 36 % con 50, pero solo un **4 % con 200 capas**: cuando el circuito está casi del todo desordenado, las correlaciones de
> dos cúbits se apagan antes y ya no vigilan nada. El daño en bruto es entonces pequeño (0,09), pero si corriges el ruido
> vuelve a crecer (Q-DAY 03). La frase correcta es: con ruido total moderado.
