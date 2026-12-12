# MANIFEST — Traducción al español de «Lidia, la chica de la 4ta dimensión» (PC-88)

> Los datos de esta ficha se han extraído de los propios archivos del proyecto y de una
> compilación real.

## 1. Identificación

| Campo | Valor |
|---|---|
| Juego | **Lidia, la chica de la 4ta dimensión** (título original 四次元少女リディア, *Yojigen Shōjo Lydia*; pantalla de título, `LDA:4040`: «4 ジゲン ショウジョ リディア») |
| Otros nombres | Yojigen Shōjo Lydia, Yojigenshoujo Lidia |
| Desarrollador y editor | Champion Soft (チャンピオンソフト), la empresa que después pasó a ser Alice Soft |
| Lanzamiento | Febrero de 1984 (9 de febrero según EveryGameGoing; MobyGames lo fecha en 1983) |
| Género | Aventura de texto con gráficos fijos; algunas pantallas con pseudo-3D (el original traía gafas 3D). Contiene algunas imágenes eróticas |
| Formato comercial | 4 cintas de casete, ¥4.800 (8-bits.info); EveryGameGoing lo lista en disco de 5,25" |
| Código interno | `LDA` (programas `LDA.BAS`, `LDA-1B` … `LDA-4B`) |
| Plataforma | NEC PC-8801 (8-bits.info lo marca como PC-8801/SR), programas en N88-BASIC tokenizado |
| Créditos del original | Banner del cargador: `SPECTACLE SUPER VISION` / `CHAMPION SOFT 84.2` (staff completo en el README) |
| Imagen de disco | `YSL.d88`, 348 848 bytes, 8 programas BASIC |
| Cabecera D88 | nombre vacío, sin protección contra escritura, tipo de medio `0x00` (2D) |
| Región | Japón |
| Versión del original | Sin metadatos de versión en la imagen |
| Idioma destino | Español |
| Fecha del parche | 2026-12-12 (versión y autoría: ver README) |

Las filas de desarrollador, otros nombres, fecha, género y formato **no salen del disco**: proceden de bases de datos
externas (§6) y la fecha tiene fuentes discordantes. La imagen `YSL.d88` es la única fuente de todo lo demás.

### Checksums

SHA-256 del `.d88` original (comprueba que tu imagen es exactamente esta antes de parchear):

```
8f0eda442e9000a4b292ccd5a039dc34f483303356397d435836b86b040c95f1  YSL.d88
```

```bash
echo "8f0eda442e9000a4b292ccd5a039dc34f483303356397d435836b86b040c95f1  YSL.d88" | sha256sum -c
```

Salidas de referencia con los TSV actuales:

| Archivo | SHA-256 |
|---|---|
| `YSL_es.d88` | `5ed34b73e33ad3284c9d907368de5c94aa854e6e41ebae2d3265f2bfed7966f9` |

## 2. Codificación de texto

### Lo que usa realmente este proyecto

No hay tabla personalizada: el juego usa **JIS X 0201 estándar**, y el código lo asume así.

- `0x20–0x7E` → ASCII.
- `0xA1–0xDF` → katakana de ancho medio, `U+FF61–U+FF9F` (desplazamiento fijo `0xFEC0`).
  `decode_pc88` (`inventario.py`) lo hace vía `cp932`; `encode_pc88` (`reinyectar.py`) es su inverso exacto.
- Cualquier otro byte (`0x80–0x9F`, `0xA0`, `0xE0–0xFF`: semigráficos y símbolos propios del PC-88) **no se
  interpreta**: se muestra y se reinyecta como escape literal `<XX>` (p. ej. `1001<F2>`, que por contexto
  se tradujo como «año»; el glifo no se ha contrastado con la ROM de caracteres).
- `"` no puede aparecer dentro de una cadena BASIC.

La hipótesis de orden estándar se apoya en que todo el katakana decodificado forma japonés coherente y en que
951 de 951 offsets del inventario coinciden con los bytes del `.d88`. Eso valida las posiciones y la lectura del
texto, pero no sustituye una comprobación visual en emulador. Si otro juego usara un orden distinto, bastaría
cambiar `decode_pc88` y `encode_pc88`.

### Tabla half-width katakana → Unicode (byte alto en filas, bajo en columnas)

| | x0 | x1 | x2 | x3 | x4 | x5 | x6 | x7 | x8 | x9 | xA | xB | xC | xD | xE | xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Ax** | · | ｡ | ｢ | ｣ | ､ | ･ | ｦ | ｧ | ｨ | ｩ | ｪ | ｫ | ｬ | ｭ | ｮ | ｯ |
| **Bx** | ｰ | ｱ | ｲ | ｳ | ｴ | ｵ | ｶ | ｷ | ｸ | ｹ | ｺ | ｻ | ｼ | ｽ | ｾ | ｿ |
| **Cx** | ﾀ | ﾁ | ﾂ | ﾃ | ﾄ | ﾅ | ﾆ | ﾇ | ﾈ | ﾉ | ﾊ | ﾋ | ﾌ | ﾍ | ﾎ | ﾏ |
| **Dx** | ﾐ | ﾑ | ﾒ | ﾓ | ﾔ | ﾕ | ﾖ | ﾗ | ﾘ | ﾙ | ﾚ | ﾛ | ﾜ | ﾝ | ﾞ | ﾟ |

`·` = sin asignar (`0xA0`). `0xDE` (ﾞ) y `0xDF` (ﾟ) son signos sueltos: «ガ» se guarda como `B6 DE`.

### Texto en español

El PC-88 no tiene tildes ni eñe en este modo de texto, así que el constructor **translitera por defecto**
(`reinyectar.TRANSLIT`):

| Origen | Salida | | Origen | Salida |
|---|---|---|---|---|
| á é í ó ú ü (y mayúsculas) | a e i o u u | | `¿` `¡` | se eliminan |
| ñ / Ñ | n / N | | `“ ” « »` | se eliminan |
| `’` | `'` | | `—` / `…` | `-` / `...` |

Cualquier otro carácter no representable aborta la compilación. En el TSV se puede escribir con tildes
(109 traducciones las llevan) y se eliminan al construir. Dos textos usan «anho» a mano para «año»
(p. ej. «Era Espacial: anho 1001.»). `--sin-translit` desactiva la transliteración.

Las contraseñas y las palabras de los diccionarios de `INSTR` van siempre en **MAYÚSCULAS ASCII sin tildes**.

## 3. Decisiones de traducción

### Registro y estilo

- Tuteo («Pulsa la tecla espacio», «escribe tu nombre», «Eres el protagonista del juego»).
- Mensajes de sistema en español: `PUSH SPACE KEY` → `PULSA LA TECLA ESPACIO`, `PUSH RETURN KEY` →
  `PULSA LA TECLA ENTER`, `REPLAY ? ( Y/N )` → `REPETIR? (Y/N)`.
- Las teclas de respuesta `Y`/`N` **no se tocan**: el programa las compara literalmente (`LDA:140`).
- Los créditos `CHAMPION SOFT` y `SPECTACLE SUPER VISION` se mantienen sin traducir.
- Los comentarios `REM` y los `DATA` no se traducen (excepto los DATA de contraseñas).

### Contraseñas y entrada del jugador

El juego tiene tres contraseñas entre programas (una cadena `DATA` ofuscada con `CHR$(A - I - (I MOD 2))` más
una constante de comprobación). `construir.py` las regenera y comprueba:

| Paso | Original | Suma de comprobación (original → actual) |
|---|---|---|
| `LDA-1B → LDA-2A` | バミューダ | 1427 → 635 |
| `LDA-2B → LDA-3A` | 5ジゲン | 1115 → 125 |
| `LDA-3B → LDA-4A` | トピアセイ | 1191 → 399 |

Las contraseñas actuales están en el README.

Los comandos con `INSTR` (43 entradas en `diccionarios.tsv`) pasaron de sinónimos en katakana a palabras españolas
(`AYUDAR`, `NOMBRE`, `TOCAR`, `MATAR`, `SALVAR`, `PENSAMIENTO`…). Se generan las tres variantes de caja
(mayúsculas, minúsculas y capitalizada) porque `INSTR` distingue mayúsculas.

## 4. Diferencias respecto al original

Resultado de la compilación de referencia: **293 textos aplicados, 203 líneas modificadas, 0 líneas divididas,
9 sectores extra, clústeres nuevos 8, 9 y 134** (390 registros en el `.ips`).

1. **Nada se acorta automáticamente.** Ninguna herramienta recorta texto. Lo que se comprueba es que cada línea
   quede en ≤ 255 bytes (la más larga: `LDA-3A:1860`, 253 bytes) y se aborta si algo desborda donde la posición
   es conocida. El texto en español es más largo que el japonés en unas 200 de las 246 cadenas traducidas
   (cálculo aproximado), así que los programas crecen: se amplía la cadena de clústeres de la FAT (3 copias) usando
   solo clústeres libres y sin mover datos existentes.
2. **Se pierden tildes, eñes y signos de apertura** (§2). Es una limitación del hardware, no de la traducción.
3. **Contraseñas y comandos pasan a ASCII latino** (§3.3). Las contraseñas antiguas en katakana ya no funcionan.
4. **Ajuste de línea automático**: el constructor inserta espacios para que ninguna palabra se parta en la
   columna 80 (la consola salta a la columna 0 al llegar al borde).
5. **Parches de bytes sueltos** (`parches.tsv`): cuatro, todos de posicionamiento con `LOCATE` — `LDA-4A:1410`
   (70 → 66, tres veces, para que el texto no quede pegado al borde derecho) y `LDA-2B:1630` (10 → 5, para
   centrar un texto de 29 columnas en `WIDTH 40`).
6. **Avisos de maquetación conocidos** (no impiden compilar):
   - Ocupan una fila más que el original y harán scroll antes: `LDA:1460`, `1470`, `1590`, `1600`, `1620`,
     `2030`, `2100`; `LDA-1B:1400`; `LDA-3B:1130:1`; `LDA-4A:1620:1` y `1630:0`.
   - Han perdido la sangría original (el original empezaba con espacios y la traducción no): `LDA:620`, `640`,
     `4040`, `5030`; `LDA-1B:1870`; `LDA-2A:170`, `200`, `1750` (×3), `1760`, `1770`, `1780`.
   - La contraseña antigua en katakana aparece también en textos de prosa; el constructor avisa de que deben
     coincidir con la nueva: `LDA:1450`, `1470`, `1590`, `1620`, `1630`, `2040` (Bermudas), `LDA-3B:1310:1` y
     `1330:0` (5D), `LDA-4A:1400:1` (Topia).
7. **Alcance**: solo se cubren las cadenas de los 8 programas `.BAS` (951 filas inventariadas). El texto que
   viniera dentro de código máquina o de gráficos no está inventariado. De las 247 cadenas marcadas para
   traducir, 246 están traducidas; la restante (`LDA:910:0`) es el símbolo `・` y se deja igual.

## 5. Requisitos, reproducción y formato de datos

**Solo biblioteca estándar de Python; no existe `requirements.txt`.**

- Módulos usados: `argparse`, `csv`, `hashlib`, `os`, `re`, `shutil`, `struct`, `sys`, `unicodedata`,
  `collections`, `io`, `contextlib`.
- **Python mínimo: 3.7** (`str.isascii()` en `construir.py`). Probado con Python 3.12.3. Funciona en cualquier
  sistema operativo; los cuatro scripts deben estar en el mismo directorio porque se importan entre sí
  (`construir` → `entrada`, `inventario`, `reinyectar`).
- Los comandos para aplicar el parche y reconstruirlo están en el README; el flujo de trabajo, en `GUIA.md`.

### Comportamiento de `construir.py`

Genera `YSL_es.d88`, `YSL_es.ips`, `YSL_es_informe.tsv` y `YSL_es_traduccion_efectiva.tsv`. Si hay incoherencias
(diccionario que se pisa, contraseña que no cuadra, texto que desborda) termina con código 1 y no escribe el disco,
salvo con `--continuar`.

Otras opciones: `--estado` (textos pendientes por programa), `--pendientes pendientes.tsv`,
`--glosario glosario.tsv`, `--margen-der N`, `--sin-wrap`, `--sin-translit`, `--max-line N`.

### Formato de los datos

- **`traduccion.tsv`**: inventario de 951 cadenas con la columna `Traduccion`. **No contiene el texto original**:
  en lugar de `Hex`/`Raw`/`Normalizado` lleva `Hash` (SHA-256 recortado a 16 caracteres). Las herramientas leen el
  texto del `YSL.d88` original del usuario, comprueban que coincide con `Hash` y se niegan a seguir si el disco no
  es el correcto. `inventario.py --publicar` genera este TSV desde un inventario de trabajo completo.
- **`diccionarios.tsv`**: palabras españolas aceptadas por cada `INSTR` (43 entradas).
- **`claves.tsv`**: las 3 contraseñas entre programas.
- **`parches.tsv`**: 4 parches de bytes sueltos (`LOCATE`, ver §4.5).
- **`parche_YSL_es.py`** comprueba CRC32 y SHA-256 del disco de entrada y del de salida (valores en §1).
- **`YSL.d88`**: imagen original; no se modifica y **no se distribuye**.

## 6. Fuentes de los datos externos (§1)

- VNDB: <https://vndb.org/v9537> (referencia del proyecto; no se pudo consultar de forma automatizada, así que los
  campos de §1 deben contrastarse con ella).
- LaunchBox Games Database: desarrollador, editor, nombres alternativos y descripción.
- 8-bits.info (PC-8801): fecha, precio, formato de cinta y plataforma.
- EveryGameGoing: fecha exacta y formato en disco.
- MobyGames: ficha de Champion Soft (fecha discordante).
- gamepres.org (reseña en japonés): relación con Alice Soft, gafas 3D y estructura del producto.
