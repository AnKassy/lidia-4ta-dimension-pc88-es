# Lidia, la chica de la 4ta dimensión — traducción al español (NEC PC-8801)

Parche de traducción al español de *Lidia, la chica de la 4ta dimensión* (四次元少女リディア, *Yojigen Shōjo Lydia*),
una aventura de texto con gráficos de **Champion Soft** (1984) para **NEC PC-8801**. Investigas una desaparición en
el Triángulo de las Bermudas; algunas escenas usan pseudo-3D (el original traía gafas 3D). El juego es íntegramente
japonés. La ficha completa (desarrollador, fecha, formato, fuentes) está en [`docs/MANIFEST.md`](docs/MANIFEST.md) §1;
también en [VNDB](https://vndb.org/v9537).

> **Este repositorio no incluye el juego.** Solo contiene el parche y las herramientas para construirlo.
> Necesitas tu propia copia de `YSL.d88` (8 programas: `LDA`, `LDA-1B`, `LDA-2A`, `LDA-2B`, `LDA-3A`, `LDA-3B`,
> `LDA-4A`, `LDA-4B`).

## Estado

- Versión del parche: **0.1.0**.
- Traducido todo el texto de los 8 programas BASIC. Lo que no cubre está en [`docs/MANIFEST.md`](docs/MANIFEST.md) §4.
- Probado en el emulador **QUASI88**. Si ves texto cortado, desbordado o una contraseña que no funciona,
  abre un *issue* indicando el programa y la pantalla.

<img width="640" height="400" alt="YSL_es0000" src="https://github.com/user-attachments/assets/a193e65f-c1f8-45be-a5e9-3eaa569fdb9e" />
<img width="640" height="400" alt="YSL_es0001" src="https://github.com/user-attachments/assets/74ff961e-762f-475b-8e6e-072309736c1c" />
<img width="640" height="400" alt="YSL_es0002" src="https://github.com/user-attachments/assets/697907a5-c20b-4604-9c6b-5145bcccd7cb" />
<img width="640" height="400" alt="YSL_es0003" src="https://github.com/user-attachments/assets/e7410742-1f06-4f4d-b593-24cf085a450d" />

## Cómo usarlo

Necesitas Python **3.7 o superior** (solo biblioteca estándar) y tu `YSL.d88` **original, sin modificar**
(los SHA-256 esperados, de entrada y de salida, están en [`docs/MANIFEST.md`](docs/MANIFEST.md) §1).

```bash
python3 parche_YSL_es.py YSL.d88                # crea YSL_es.d88 junto al original
python3 parche_YSL_es.py YSL.d88 salida.d88     # o con el nombre que elijas
python3 parche_YSL_es.py --info                 # muestra las contraseñas y el disco esperado
```

El original nunca se modifica. Si el disco no es el esperado, el script se detiene y no escribe nada.

Abre `YSL_es.d88` en un emulador de PC-8801 como **QUASI88** (hacen falta las ROM del sistema, que no se
distribuyen aquí). En las [*Releases*](../../releases) también hay un parche `.ips` equivalente, por si prefieres
aplicarlo con tu herramienta habitual (solo sobre el `YSL.d88` original).

## Cosas que debes saber al jugar

- **Contraseñas entre programas.** El juego pide una clave al pasar de una parte a otra. En esta traducción son
  palabras en español, en **MAYÚSCULAS y sin tildes**:

  | Paso | Contraseña |
  |---|---|
  | `LDA-1B` → `LDA-2A` | `BERMUDAS` |
  | `LDA-2B` → `LDA-3A` | `5D` |
  | `LDA-3B` → `LDA-4A` | `TOPIA` |

  Las contraseñas originales en katakana ya no funcionan.
- **Comandos de texto.** Las palabras que se teclean (`AYUDAR`, `NOMBRE`, `TOCAR`, `MATAR`, `SALVAR`…) son español;
  se aceptan en mayúsculas, minúsculas y con la inicial en mayúscula. Las respuestas `Y`/`N` no cambian.
- **Sin tildes ni eñes.** El PC-8801 no las tiene en este modo de texto, así que se transliteran al construir.
  Es una limitación del hardware, no de la traducción (tabla en [`docs/MANIFEST.md`](docs/MANIFEST.md) §2).
- **Algunas pantallas harán scroll antes** que en el original, porque el español es más largo que el japonés
  (lista en [`docs/MANIFEST.md`](docs/MANIFEST.md) §4).
- **¿Atascado?** [`docs/GUIA_JUEGO.md`](docs/GUIA_JUEGO.md) es una solución paso a paso (con spoilers).

## Para traductores: reconstruir el parche

Las herramientas están en `herramientas/`. Los cuatro scripts y los `.tsv` deben quedarse juntos en esa
carpeta, y tu `YSL.d88` original tiene que estar también ahí:

```bash
cd herramientas
cp /ruta/a/tu/YSL.d88 .          # tu copia original
python3 construir.py YSL.d88 \
    --traduccion traduccion.tsv --diccionarios diccionarios.tsv \
    --claves claves.tsv --parches parches.tsv --out YSL_es.d88
```

Genera `YSL_es.d88`, `YSL_es.ips`, un informe y la traducción efectiva. Si algo no cuadra termina con error y no
escribe el disco (detalles y opciones en [`docs/MANIFEST.md`](docs/MANIFEST.md) §5).

Autotests:

```bash
python3 construir.py YSL.d88 --traduccion traduccion.tsv --test
python3 reinyectar.py YSL.d88 --test
```

`traduccion.tsv` **no contiene el texto original**, sino una huella (`Hash`) de cada cadena: las herramientas leen
el texto de tu `YSL.d88`. El flujo de trabajo completo está en [`docs/GUIA.md`](docs/GUIA.md).

## Contenido del repositorio

| Archivo | Para qué sirve |
|---|---|
| `parche_YSL_es.py` | Parche de un solo archivo para usuarios finales |
| `herramientas/construir.py` | Punto de entrada: orquesta las demás herramientas |
| `herramientas/inventario.py`, `reinyectar.py`, `entrada.py` | Lectura del disco y las cadenas; reinyección del texto e IPS; lógica de entrada y contraseñas |
| `herramientas/*.tsv` | Datos de la traducción (`traduccion`, `diccionarios`, `claves`, `parches`); formato en [`docs/MANIFEST.md`](docs/MANIFEST.md) §5 |
| [`docs/MANIFEST.md`](docs/MANIFEST.md) | Datos técnicos: ficha del juego, hashes, codificación, decisiones |
| [`docs/GUIA.md`](docs/GUIA.md) | Guía de trabajo para traductores (borrador) |
| [`docs/GUIA_JUEGO.md`](docs/GUIA_JUEGO.md) | Solución del juego (spoilers) |
| [`LICENSE`](LICENSE) | Licencia MIT |

## Créditos

- **Juego original:** Champion Soft (1984). Todos los derechos del juego pertenecen a sus titulares.

  Pantalla de staff, tal como aparece, errores incluidos:

  ```
  Produced by      K.Shiraki          Music by         Pasoconics
  Directed by      K.Fukumoto         Sound by         P.Shaina
  Screen Play by   B.Computei         Writted by       K.Ozaki
  Art Directed by  B.Computei         Character by     K.Yasui
  Edit by          M.Biccs            Scriped by       B.Kaomitei
  3D Screen by     K.Fukumoto         Main Program by  K.Morita
  Record by        K.Nishihira        Illustration by  ING
  ```

- **Traducción y herramientas:** AnKassy Localization.

## Aviso legal y licencia

Este es un proyecto de aficionados, sin ánimo de lucro y sin vinculación con los titulares del juego original.
No se distribuye el juego ni ningún disco; el parche solo funciona sobre una copia que ya poseas.

Las herramientas y la traducción se publican bajo la licencia indicada en [`LICENSE`](LICENSE).
