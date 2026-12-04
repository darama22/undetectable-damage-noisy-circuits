# Q-DAY 01 — ¿Dónde esconde mejor una trampa un ordenador cuántico ruidoso?

*Daniel Ramírez Atienza · diciembre de 2026 · entrada divulgativa del proyecto de investigación.*

Hoy casi nadie tiene un ordenador cuántico en casa: se usan **en la nube**. Mandas tu circuito (tu "programa
cuántico") a un proveedor, él lo ejecuta y te devuelve los resultados. Pero ¿y si el proveedor, o alguien que se ha
colado en su sistema, mete una operación de más en tu circuito para cambiarte el resultado?

## Las comprobaciones baratas no bastan
Lo que un usuario normal puede hacer es **comprobar unas cuantas cosas**: medir algunos valores cuya respuesta ya conoce
y mirar que salgan bien, con un margen de error (en nuestro caso 0,02). Si todo cuadra, se fía del resultado.

La pregunta de este proyecto es: **¿cuánto puede cambiarte el resultado que te importa un atacante sin que ninguna de
esas comprobaciones lo note?** A ese número lo llamamos *daño máximo indetectable*.

Primera sorpresa: si solo compruebas cada cúbit por separado (lo más sencillo), el atacante puede cambiar una
**correlación** entre dos cúbits en 0,85, en una escala que va de −1 a 1. Casi la mitad de todo el rango, y sin que
salte ninguna alarma. Es como revisar que cada dado de una pareja no esté trucado, pero no mirar si caen siempre iguales.

## El ruido cambia las reglas
Los ordenadores cuánticos actuales tienen **ruido**: errores que se van acumulando paso a paso. El ruido estropea el
cálculo, pero también estropea la trampa del atacante. ¿Le conviene atacar al principio del circuito o al final?

![Daño máximo indetectable según la capa del ataque](01_figura_dano_por_capa.png)

La figura lo responde. Cada panel es un tipo de ruido; el eje horizontal dice **en qué paso (capa) del circuito ataca**;
el vertical, **cuánto daño consigue sin ser detectado**. Cada color es una cantidad de ruido distinta.

- **Izquierda (ruido "global"):** las líneas son totalmente planas. Da igual dónde ataque. Lo hemos **demostrado**:
  atacar tarde deja menos ruido para borrar la trampa, pero el estado que encuentra está más "gastado", y los dos
  efectos se compensan exactamente.
- **Centro (ruido local, cúbit a cúbit):** casi plano. Pasa algo muy parecido.
- **Derecha (amortiguamiento, el cúbit "pierde energía" y vuelve a 0):** las líneas **suben**. Aquí al atacante le
  conviene atacar **al final**: con p = 0,1 consigue más del doble de daño que si ataca al principio. La razón (que
  hemos demostrado solo en parte) es que este ruido "vuelve a ordenar" el estado, y un estado ordenado se deja
  manipular más.
- **Línea discontinua:** un atacante con más recursos (cúbits auxiliares propios) gana siempre atacando tarde.

Lo hemos comprobado también con 3 y 4 cúbits: el efecto del amortiguamiento se mantiene.

## ¿Y qué hago si soy el usuario?
1. **Mira también las correlaciones que ya tienes.** Con las mismas mediciones que haces para comprobar cada cúbit puedes
   calcular gratis algunas correlaciones. Solo con eso, el peor daño baja entre un 19 % y un 51 %.
2. **Si tu máquina sufre sobre todo amortiguamiento, desconfía más del final del circuito.**
3. **Usa una herramienta que te lo calcule.** Estamos haciendo `qguard`, un programa en Python que, dado tu circuito, el
   ruido y tus comprobaciones, te dice cuánto daño puede pasar en cada capa y qué comprobación extra te conviene añadir.

## Lo que todavía no sabemos
Todo esto está hecho con circuitos pequeños (2–4 cúbits), aleatorios y simulados en un ordenador normal. Falta probarlo
con circuitos "de verdad" (los que se usan en química o en optimización), con el ruido real de un procesador y con más
cúbits. Y las comprobaciones, aunque ayudan, no eliminan del todo el daño: sigue pudiendo pasar un cambio de 0,25–0,5.
