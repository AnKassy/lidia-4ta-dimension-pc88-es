# Guía de juego — Lidia, la chica de la 4ta dimensión (versión en español)

**Contiene spoilers.**

## 1. Información básica

- **Estructura:** 8 programas encadenados (`LDA`, `LDA-1B`, `LDA-2A`, `LDA-2B`, `LDA-3A`, `LDA-3B`, `LDA-4A`, `LDA-4B`). Cada uno carga el siguiente al terminar.
- **Comandos de texto:** valen en mayúsculas, minúsculas o con inicial mayúscula. Basta un fragmento de la palabra (mínimo 2 letras en `LDA-3B`), porque el juego busca el texto dentro de la palabra esperada.
- **Contraseñas:** siempre en MAYÚSCULAS.
- **Gafas 3D (anaglifo rojo/azul):** el juego las pide antes de `LDA-1B` y `LDA-2B`. `LDA-2B` sugiere también papel y lápiz para dibujar el mapa del bosque (aquí tienes la ruta ya resuelta).
- **Modo de alta velocidad:** al arrancar cada programa «A» aparece «¿Cambiar al modo de escritura de alta velocidad? (y/n)». Es un ajuste de velocidad de dibujo; lo habitual es Y, y si ves fallos gráficos en tu emulador prueba N. 🔎

## 2. Mapa del juego

| Programa | Qué ocurre | Qué hacer | Clave al final |
|---|---|---|---|
| `LDA` | Introducción, nombre, misión en la Base Science Object | Escribir tu nombre | — |
| `LDA-1B` | Otra dimensión, Pigmon, laboratorio de tu padre | Responder tres preguntas (no bloquean) | `BERMUDAS` |
| `LDA-2A` | Sala de ordenadores del laboratorio | Consultar `BERMUDA`, `DENEB` y `TOPIA` | — |
| `LDA-2B` | Bosque laberinto y rescate de Lidia | Ruta `F I D D I D I` y escribir `AYUDAR` | `5D` |
| `LDA-3A` | Estación espacial, secuestro de Lidia, llegada a la ciudad espacial | Solo la clave y pulsar espacio | — |
| `LDA-3B` | Confrontación con César Jack | Conversar con las palabras correctas | `TOPIA` |
| `LDA-4A` | Lidia cuenta toda la historia; instrucciones del combate | Solo la clave y pulsar espacio | — |
| `LDA-4B` | Combate final, despedida y créditos | Derribar 30 OVNIs | — |

## 3. Paso a paso

### LDA

1. «Eres el protagonista del juego…»: pulsa espacio y escribe tu nombre (no puede quedar vacío). Aparecerá después en «Presentando a *tu nombre* en…».
2. Aparece «¿Ver explicación? (Y/N)». La explicación recuerda que, a partir de la segunda partida, puedes empezar desde cualquier programa que termine en A (`LDA`, `LDA-2A`, `LDA-3A`, `LDA-4A`) con la clave que da el programa anterior.

### LDA-1B

Pigmon te hace tres preguntas. Ninguna respuesta te bloquea: solo cambia lo que dice después.

| Pregunta | Efecto |
|---|---|
| «Y tú, ¿quién eres?» | Vale cualquier texto (no vacío) |
| «¿Conoces este planeta?» | Si tu respuesta contiene `SI`, Pigmon reacciona con sorpresa |
| «¿Por qué has venido aquí?» | `BERMUDAS` → «Ya veo.»; cualquier otra cosa → «¿De verdad?» |

Al final se muestra «Clave del siguiente programa: `BERMUDAS`». Anótala: `LDA-2A` la pide siempre, incluso si juegas del tirón.

### LDA-2A

Escribe la clave `BERMUDAS`.

> 🔎 Tras 4 intentos fallidos, el quinto salta a una línea inexistente y el programa se detiene con un error de BASIC, aunque ese quinto intento sea correcto. Si te pasa, tendrás que reiniciar.

En «¿Qué deseas saber?» consulta, en cualquier orden, estas tres palabras: **`BERMUDA`, `DENEB` y `TOPIA`**.

La sala **no termina** al conseguirlas: sigue hasta las 20 consultas. El cierre se activa cuando, con 20 o más, escribes algo que el ordenador no conoce (si sigues usando palabras conocidas, continúa). Así que, tras las tres imprescindibles, gasta las consultas que falten con cualquier palabra desconocida.

- **Con las tres:** el ordenador se estropea, hay un accidente y pasas a `LDA-2B`.
- **Si falta alguna:** «Todavía no comprendes bien la situación» y un menú: (1) volver al principio del juego, (2) volver a la sala de ordenadores.

Respuestas del ordenador:

| Escribes | Responde | Nota |
|---|---|---|
| `BERMUDA` | DENEB | Necesaria |
| `DENEB` | PLANETA TOPIA | Necesaria |
| `TOPIA` | 5TA DIMENSION | Necesaria |
| `AQUI` | PLANETA TOPIA | |
| `LIDIA` | DENEB | |
| `TRIANGULO` | AGUJERO NEGRO | |
| `NEGRO` | AGUJERO BLANCO | |
| `BLANCO` | 5TA DIMENSION | |
| `CESAR` | DOMINIO | |
| `PADRE` | S O S | |
| `SOS` | CESAR | |
| `NOTA` | ENERGIA | |
| (cualquier otra) | «Sin datos» o «NO.» | Desde la consulta 10 responde LIDIA, que es una pista |

### LDA-2B

Tras el aviso de las gafas 3D y los controles, en cada cruce el juego pregunta «¿Hacia dónde avanzamos?».

- **Teclas:** F = frente, I = izquierda, D = derecha (también en minúscula).

**Ruta correcta: `F`, `I`, `D`, `D`, `I`, `D`, `I`**

Al salir aparece una chica tendida en la arena y el juego pregunta «¿Qué hacer?»:

| Escribes | Resultado |
|---|---|
| `AYUDAR` | Única opción que avanza la historia |
| `NOMBRE` | Respuesta humorística |
| `TOCAR` | Respuesta humorística |
| `LIDIA` | Te confirma quién es |

### LDA-3A

Centro de información, catapulta, escena de las duchas y secuestro de Lidia. Tu nave es atraída hacia una ciudad espacial.

### LDA-3B

No hay forma de «ir rápido»: hay que decir lo adecuado en cada etapa.

| Etapa | Pregunta | Qué escribir para avanzar |
|---|---|---|
| 1 | «Hablemos, ¿no?» | `SENTIDO` |
| 2 | «Por eso, hablemos.» | `LIDIA` y `PAZ` (en cualquier orden) |
| 3 | «Hablemos más.» | `PENSAMIENTO` y `LIDIA` (en cualquier orden) |
| 4 | «¿Qué vas a hacer?» | `SALVAR` |
| 5 | «¿Crees que puedes?» | `SECRETO` |
| 6 | Pregunta final | `5D` |

Palabras que solo provocan una respuesta de César y no hacen avanzar:

- **Etapa 1:** `LIDIA`, `TIERRA`, `MATAR`, `IDIOTA`, `QUEHAGO`.
- **Etapa 2:** `SALVAR`, `PROPOSITO`.
- **Etapa 4:** `NO`, `DETENTE`, `GOLPEAR`, `MUERE`.
- **Etapa 5:** `PUEDO`.
- **Etapa 6:** `BERMUDAS`, `DENEB`, `AGUJERONEGRO`, `AGUJEROBLANCO`.

Después Lidia y tú huyen a la nave y aparece «Clave del siguiente programa: `TOPIA`».

### LDA-4A

Lidia te explica por qué César se opuso a tu padre y qué está pasando.

### LDA-4B

Minijuego:

- **Mover la nave:** teclado numérico, 4 izquierda y 6 derecha.
- **Disparar:** barra espaciadora.
- **5 derribos recibidos:** GAME OVER.
- **30 OVNIs derribados:** SUCCESS.

Al terminar aparece «REPETIR? (Y/N)».

> 🔎 El código decide el final leyendo un valor que el minijuego deja en memoria. Con la victoria ves la despedida de Lidia (revela que es la reina del Triángulo Espacial de Deneb) y los créditos; con la derrota ves una pantalla de fin y el programa se detiene.

## 4. Contraseñas

| Paso | Contraseña |
|---|---|
| `LDA-1B` → `LDA-2A` | `BERMUDAS` |
| `LDA-2B` → `LDA-3A` | `5D` |
| `LDA-3B` → `LDA-4A` | `TOPIA` |

Se comprueban con una suma de los códigos de las letras, así que solo valen en mayúsculas.

## 5. Finales y fallos

**Final bueno:** ganas el combate de `LDA-4B`. Despedida de Lidia y créditos.

**Fines de juego.** Solo hay dos, con el mismo cartel grande. El programa se detiene y hay que recargarlo.

| Dónde | Cómo provocarlo |
|---|---|
| `LDA-3B`, ultimátum de César | Escribe `REGRESAR`. Salen estrellas y el cartel de fin |
| `LDA-4B`, combate final | Deja que te derriben 5 veces y responde N a «REPETIR?». |

**Fallos que no son finales** (te devuelven a una escena anterior):

- **Bosque de `LDA-2B`:** siempre vuelves a la entrada. Empieza con F y sigue estas teclas:

  | Teclas | Qué pasa |
  |---|---|
  | `F I I` | Te atrapa un monstruo (escena 1) |
  | `F D D` | Te atrapa un monstruo (escena 5) |
  | `F D I` | «Qué desastre. En fin, empecemos desde el principio.» |
  | `F I D I` | Te atrapa un monstruo (escena 4) |
  | `F I D D I I` | Te atrapa un monstruo (escena 3) |
  | `F I D D D` | «Qué lástima, una trampa!»: pide «cargar desde el principio» |

- **Sala de ordenadores (`LDA-2A`):** llegar a 20 consultas sin las tres palabras (`BERMUDA`, `DENEB`, `TOPIA`) lleva al menú «(1) desde el principio / (2) desde la sala de ordenadores».
- **Cualquier programa «A»:** tras 4 contraseñas incorrectas, el quinto intento detiene el programa con un error de BASIC (aunque sea la contraseña buena). 🔎