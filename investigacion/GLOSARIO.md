# Glosario (para alguien de informática)

- **Cúbit:** la unidad de información cuántica. Mientras no se mide puede estar en una combinación
  ("superposición") de 0 y 1. n cúbits se describen con vectores o matrices de tamaño d = 2ⁿ.
- **Estado / matriz densidad ρ:** la descripción completa de los cúbits. Es una matriz d×d hermítica,
  semidefinida positiva y de traza 1. Piensa en ella como una "distribución de probabilidad cuántica".
- **Estado puro / mixto:** puro = conocemos el estado exactamente (ρ = |ψ⟩⟨ψ|). Mixto = hay
  incertidumbre clásica encima (mezcla de varios puros). El ruido convierte estados puros en mixtos.
  **I/d** es el estado "totalmente mezclado": ruido puro, sin información.
- **Observable y valor esperado ⟨O⟩ = Tr(Oρ):** una magnitud que se mide; su media sobre muchas
  repeticiones ("shots"). Va de −1 a 1 para los de abajo.
- **Paulis X, Y, Z:** las tres medidas básicas de un cúbit. ⟨Z⟩ dice si tiende a 0 o a 1; X e Y miden
  en otras "direcciones". **Z₁Z₂** mide la correlación entre dos cúbits (¿salen iguales o distintos?).
  Las **pruebas locales** miran cada cúbit por separado y no ven bien las correlaciones.
- **Puerta / unitario U:** una operación sin pérdida de información (matriz unitaria, reversible).
  **Puerta de Haar:** puerta elegida totalmente al azar (distribución uniforme sobre unitarios).
- **Canal cuántico:** cualquier operación física permitida, incluidas las ruidosas. Lineal, conserva
  la traza y la positividad. Se escribe con "operadores de Kraus".
- **Ruido despolarizante global:** con probabilidad p se pierde todo el estado y se sustituye por I/d.
  **Local:** lo mismo pero cúbit a cúbit, de forma independiente.
- **Amortiguamiento de amplitud (T1):** el cúbit se "relaja" de 1 a 0 (pierde energía). Es **no unital**:
  no deja fijo a I/d, empuja todo hacia |0⟩. Los despolarizantes son **unitales** (dejan fijo I/d).
- **Imagen de Heisenberg:** en vez de hacer evolucionar el estado hacia delante, se hace evolucionar el
  observable hacia atrás con el canal adjunto. Da el mismo número y permite tratar el resto del circuito
  como un observable modificado O_k.
- **Atacante unitario / mixto-unitario / canal general:** inserta una puerta; o elige al azar entre
  varias puertas; o hace cualquier operación física, incluso usando cúbits auxiliares propios.
  Cuanto más general, más fuerte.
- **Mayorización:** ρ "mayoriza" a σ si σ es "más desordenado" que ρ (sus autovalores están más
  repartidos). Un atacante mixto-unitario solo puede desordenar el estado, nunca ordenarlo: alcanza
  justo los σ mayorizados por ρ (teorema de Uhlmann).
- **SDP (programación semidefinida):** optimización convexa sobre matrices semidefinidas positivas.
  Resuelve exactamente "¿cuál es el peor estado posible que cumple estas restricciones?". Solucionadores
  usados: CLARABEL y SCS.
- **η = 1 − p:** fracción de "señal" que sobrevive a una capa de ruido global; tras L capas queda η^L.
- **Mayorización de vectores (λ ≺ μ) y sumas de Ky Fan:** ordenando de mayor a menor, λ ≺ μ si cada suma de los j
  primeros (suma de Ky Fan) de λ es ≤ que la de μ, con igual suma total. "λ está más repartido que μ".
- **Matriz doblemente estocástica:** matriz de números ≥ 0 cuyas filas y columnas suman 1 (una "mezcla" de
  permutaciones). Si D es doblemente estocástica, Dλ ≺ λ (teorema de Hardy–Littlewood–Pólya): mezclar desordena.
- **Desigualdad de traza de von Neumann:** Tr(AB) ≤ Σ λ↓_i(A) λ↓_i(B). El máximo se alcanza alineando los autovectores
  de mayor autovalor de ambas matrices. Dice cuánto puede "empujar" un estado sobre un observable.
- **Amplitud de un observable amp(O) = λ_max − λ_min:** el rango de valores que puede tomar ⟨O⟩. Para Z₁Z₂ es 2.
- **Canal unital / adjunto unital:** unital = deja fija la identidad (I/d sigue siendo I/d). El adjunto de cualquier
  canal que conserva la traza es unital; por eso al ir "hacia atrás" el observable nunca se ensancha.
- **Atacante "aleatorio por shot":** el proveedor ejecuta el circuito miles de veces (shots); en cada una puede insertar
  una puerta distinta elegida al azar. En promedio eso es exactamente un canal mixto-unitario. Es fácil de implementar,
  así que el atacante mixto-unitario no es teórico: es realista.
- **Norma de Hilbert–Schmidt ‖A‖₂ y norma de traza ‖A‖₁:** dos formas de medir el "tamaño" de una matriz: ‖A‖₂ = raíz de
  la suma de |a_ij|²; ‖A‖₁ = suma de los valores absolutos de los autovalores (para matrices hermíticas). ‖ρ − I/d‖₁ mide
  lo lejos que está un estado del "ruido puro" I/d: si es 0, no queda nada que manipular con un ataque mixto.
- **Desigualdad de Cauchy–Schwarz para matrices:** |Tr(AB)| ≤ ‖A‖₂·‖B‖₂ (como |u·v| ≤ |u||v| con vectores).
- **Mitigación de errores por reescalado:** si se sabe que el ruido encoge el resultado por un factor η^L, se divide el
  valor medido por η^L para recuperar el ideal. Funciona, pero multiplica también los errores (y las trampas) por 1/η^L,
  y hacen falta muchos más shots (∝ η^{−2L}) para la misma precisión.
- **T1 y T2:** los dos tiempos que caracterizan un cúbit real. **T1** (relajación): cuánto tarda |1⟩ en caer a |0⟩
  (amortiguamiento, no unital). **T2** (coherencia): cuánto dura una superposición antes de perder su fase. Siempre
  T2 ≤ 2·T1; la parte de T2 que no viene de T1 es el **desfase puro**, que es unital (no cambia las poblaciones de 0 y 1).
  En chips IBM Heron, T1 ≈ 160–250 µs y T2 ≈ 130–250 µs.
- **Paseo aleatorio y ley de la raíz cuadrada:** si a cada paso sumas un empujón pequeño (γ) en una dirección al azar y a
  la vez "frenas" un poco (perdiendo una fracción ≈ γ de lo acumulado), acabas a una distancia típica ≈ √γ del origen, no
  ≈ γ. Es la idea detrás de que el daño residual con amortiguamiento escale como √γ.
- **QAOA (algoritmo cuántico aproximado de optimización):** alterna capas que "premian" las buenas soluciones (aquí,
  rotaciones ZZ en cada arista del grafo) con capas mezcladoras (rotaciones X), con ángulos ajustados para minimizar un
  coste. En **MaxCut** el coste C = Σ Z_iZ_j suma −1 por cada arista cortada y +1 por cada arista sin cortar; en el triángulo el mejor corte corta 2 de 3 aristas y deja C = −1.
- **SWAP:** la puerta que intercambia dos cúbits. Cumple SWAP = (I + XX + YY + ZZ)/2 y solo tiene autovalores +1 y −1, de
  donde sale que ⟨XX⟩ + ⟨YY⟩ + ⟨ZZ⟩ ≤ 1 en cualquier estado (Lema 4).
- **Estado gato (GHZ):** superposición de dos configuraciones opuestas, como (|0101⟩ + |1010⟩)/√2. Sus marginales de pocos
  cúbits no distinguen entre "gatos" parecidos, así que muchas pruebas baratas no ven la diferencia entre el mejor y el
  peor corte.
