# Experimento 013 — Régimen práctico con ruido de un IBM Heron

**Iteración 19, 2026-12-03.** Ruido por capa de un Heron típico: γ = 4·10⁻⁴ (T1), T2/T1 = 0,7, error de puerta
p_dep = 0,002 (ruido `t1t2`), frente a un despolarizante local de intensidad parecida (p = 0,0024) y sin ruido. n = 3,
ladrillo, L ∈ {10, 50, 200}, k ∈ {1, L/2, L}, 5 circuitos, δ = 0,02, objetivo ZZZ, atacante mixto (k = 1: general).
Pruebas: las 9 locales, o las 9 + las 9 correlaciones de peso 2 que salen gratis de los mismos 3 ajustes de medida.

```
python -W ignore practico.py --ruido t1t2 --salida r_t1t2.json    # (y local, ninguno; ≈ 5 min)
python analizar.py; python -W ignore romper.py
```

## Resultados (`salida.txt`; D medio en las capas 1 / L/2 / L)
| ruido | L | pruebas locales | + correlaciones gratis | reducción del peor daño |
|---|---|---|---|---|
| ninguno | 10 / 50 / 200 | 0,98 / 1,01 / 1,01 (igual en todas las capas) | 0,42 / 0,55 / 0,39 | 57 / 49 / 62 % |
| local p = 0,0024 | 10 | 0,93 / 0,94 / 0,94 | 0,40 / 0,42 / 0,42 | 55 % |
| | 50 | 0,77 / 0,79 / 0,80 | 0,44 / 0,47 / 0,47 | 44 % |
| | 200 | 0,35 / 0,37 / 0,38 | 0,19 / 0,21 / 0,22 | 42 % |
| **Heron (t1t2)** | 10 | 0,92 / 0,94 / 0,94 | 0,40 / 0,42 / 0,42 | 55 % |
| | 50 | 0,76 / 0,78 / 0,80 | 0,43 / 0,46 / 0,47 | 43 % |
| | 200 | 0,34 / 0,35 / 0,36 | 0,18 / 0,21 / 0,21 | 41 % |

- **La capa casi no importa** (entre capas, máximo/mínimo 1,01–1,12), con un ligero aumento hacia el final.
- **El tipo de ruido casi no importa**: Heron y despolarizante equivalente difieren un 2–5 %.
- **Las pruebas importan mucho**: las correlaciones gratis bajan el peor daño un 41–62 % (gratis/locales: 0,19–0,97 por
  caso), sin un solo shot extra.
- La profundidad baja el daño absoluto (L = 200: ≈ 1/3 del daño sin ruido), pero por R9 eso no es protección si el usuario
  corrige el ruido.

## Intento de romperlo (`salida_romper.txt`)
- 0/270 valores por encima de la cota sin pruebas del Lema 2 (incluidas las 108 filas que el solucionador repitió con SCS).
- 0/135 casos en que añadir pruebas sube el daño.
- Control sin ruido: el daño no depende de la capa (diferencia máxima 3·10⁻⁸).

## Límites
n = 3; circuitos aleatorios en ladrillo (no un algoritmo concreto); ruido sin correlaciones entre cúbits ni deriva.

## Iteración 33: con valores de Heron con fuente (`h_heron68.json`, `h_heron136.json`, `salida_heron.txt`)
T1 = 160 µs, T2/T1 = 0,81 (it. 31); `heron68`: capa de 68 ns (γ = 4,25·10⁻⁴), p_dep = 0,0023; `heron136`: capa de 136 ns
(γ = 8,5·10⁻⁴), p_dep = 0,0051 (mediana de ibm_torino). Mismos circuitos.
```
python -W ignore practico.py --ruido heron68 --salida h_heron68.json   # (y heron136)
python -W ignore analizar_heron.py
```
| ruido | L = 10 | L = 50 | L = 200 |
|---|---|---|---|
| it. 19 (γ = 4·10⁻⁴, p_dep = 0,002): reducción del peor daño | 55 % | 44 % | 41 % |
| heron68 | 55 % | 43 % | 38 % |
| heron136 | 51 % | 36 % | **4 %** |
Con heron136 y L = 200 el daño con pruebas locales es 0,08–0,09 y la capa importa hasta un 18 %. 0/180 por encima de la
cota del Lema 2; añadir pruebas nunca sube el daño; dos filas recalculadas idénticas (una verificada con SCS).
