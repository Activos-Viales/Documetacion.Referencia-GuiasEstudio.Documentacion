# LG-02 · Guía 2 · Pruebas: ¿qué prueba lleva cada capa? — pizarra 2.1

## Qué es

Es una sola hoja, de arriba abajo, que reúne **todos los capítulos y todos los temas** de la guía 2 con el lenguaje del mapa-simple. Arriba están el arco de la guía y la pregunta que la abre. Debajo, la guía baja en **ocho pasos**, uno por unidad (U-N5.1 a U-N5.8). Cada paso tiene tres columnas:

- **a la izquierda,** «Paso n», su pregunta y sus temas;
- **en el centro,** el artefacto que deja, en una caja gris monoespaciada con la flecha al paso siguiente;
- **a la derecha,** el ejemplo del caso vial y las notas al costado.

Es un **borrador para la revisión de quien pidió** (versión 2.0, 2026-12-08). Rehace la lámina 1.1 como pizarra, por pedido de quien pidió (carta `EXP2/evidencia/018-carta-laminas-como-pizarra.md`, fase 1187).

- **Archivos:**
  - `LG-02.def.json`: la definición, fuente única;
  - `LG-02.svg`: generado;
  - `LG-02-pantalla.png`: 2400 × 8444 px;
  - `LG-02.png`: impresión, 3600 × 12666 px;
  - `recortes/`: los detalles que se miraron al componer (`c00` a `c05`), al revisar (`rev20-…`) y al aplicar (`apl20-…`);
  - `version-1.1/`: lo de la 1.1 (definición, SVG, PNG, generadores, `LEEME.md`, `Revision.md`, `Aplicacion.md` y sus recortes).
- **Fuentes:**
  - `CT/OUTPUTs/Bitacoras-Redaccion/Guias/02-Pruebas/Trazado.md`: §2 (unidades, temas y orden), §1 (prerrequisitos), §4 (remisiones), §5 (campos de las dos plantillas) y §6 (concepto 1.1: título, apertura, corte, bifurcación y semáforo);
  - `ART` 2.1.1 §5.2.1 (L902-L972): la línea «qué es · qué no es» de cada tema, las preguntas identificadoras, la metodología (escribir, ver en rojo, corregir), las preguntas guía y la tabla «Las pruebas por línea»;
  - Plan de Trabajo de la PPS (`FPT`): la definición de terminado (L1555-L1567, los seis puntos; su resumen en los anexos, `PA:L239`), las reglas del dato (L1607-L1619: «La base rechaza una geometría fuera de la provincia») y el alta desde QGIS (L1663-L1670: el tramo sin ruta o código queda «incompleto de forma automática —y ninguna cuenta cambia ese estado a mano—»);
  - `ART` T-N9.3.4 (reglas espaciales en la base: fuera de la provincia, tramo incompleto), para la regla del tramo cuando el alta entra por QGIS;
  - los dobles, según Meszaros vía Fowler: https://martinfowler.com/articles/mocksArentStubs.html, consultada el 2026-12-08. Las citas que se tradujeron son: «Stubs provide canned answers to calls made during the test», «Fake objects actually have working implementations, but usually take some shortcut which makes them not suitable for production» y «Mocks are … objects pre-programmed with expectations which form a specification of the calls they are expected to receive». La traducción es propia;
  - el molde: `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`.
- **Investigación propia:** 0 búsquedas y 1 página abierta, la de Fowler. Hizo falta porque la rama de los dobles define stub, fake y mock, y `ART` sólo los nombra.
- **Alcance:** no nombra infraestructura propia, hosts ni servicios privados.

## Molde

Lo que pide la carta 018 §1 y dónde está:

| # | Del mapa-simple | En la pizarra |
| --- | --- | --- |
| 1 | Una frase con el arco de la guía | Debajo del título: «cómo se decide qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo…» (`ART:L904`). Debajo va el cartel de T-N5.1.1 |
| 2 | Un descenso por pasos (pregunta, artefacto y ejemplo) | Los ocho pasos, en el orden de la §2 del trazado. La flecha central une los 11 artefactos y la caja de vuelta, del paso 1 al paso 8 |
| 3 | Todos los temas, con su id en chico y una línea | 24 temas. Los que tienen pregunta identificadora propia la llevan debajo, en gris |
| 4 | Ramas | Niveles (paso 1), dobles (paso 2), base de prueba (paso 4), la pantalla (paso 5) y de dónde sale el caso, B o C (paso 6) |
| 5 | Notas al costado con «qué no es» | Por ejemplo, la misma regla con dos salidas, el semáforo, «Qué no es» (paso 3), la prueba de arquitectura y la aceptación. Además, las preguntas guía de `ART` |
| 6 | Malo frente a bueno | Pasos 1, 4, 5, 6 y 8, con el tema que da el criterio |
| 7 | Lo que contiene un artefacto | Las plantillas del caso y del plan con sus campos, y los seis puntos de terminado |
| 8 | Ciclos que se realimentan | El ciclo escribir, ver en rojo y corregir (paso 2), y la vuelta del pipeline en rojo al paso 2, por el carril entre el centro y la derecha |
| 9 | Remisiones | Etiquetas «→ guía n, id» en cada paso, sin explicarlas |

Lo que decidió quien pidió también está:
- **P3:** el stack va en estratos, en el paso 1;
- **P5:** el artefacto va siempre en la caja central monoespaciada.

## Zonas

El lienzo mide 2400 px de ancho y 8444 de alto. Fondo blanco, DejaVu Sans y DejaVu Sans Mono.

| Zona | Lugar | Qué muestra |
| --- | --- | --- |
| Cabecera | arriba, a todo el ancho | Sobretítulo, título, arco y cartel de apertura |
| Encabezados | debajo | «Paso, pregunta y temas», «Lo que deja (el artefacto)» y «En el caso vial · notas al costado» |
| Izquierda | x 50–910 | Por paso, «Paso n: nombre», la unidad y su marca, la pregunta, los temas, las ramas, el corte en estratos (paso 1) y el ciclo (paso 2) |
| Centro | x 960–1540 | Los artefactos y la flecha central. Al final, la caja «se realimenta» |
| Carril | x 1580 | La vuelta del paso 8 al paso 2 |
| Derecha | x 1620–2350 | El ejemplo, la cita, malo frente a bueno, las notas y las remisiones |
| Pie | abajo, a todo el ancho | «Las pruebas por línea» (B y C), la leyenda y el rótulo |

Cada paso termina en una línea fina, como en el mapa-simple. El alto de cada paso es el de su columna más alta.

## Cobertura

| Paso | Unidad | Temas |
| --- | --- | --- |
| 1 | U-N5.1 | T-N5.1.1, T-N5.1.2, T-N5.1.3, T-N5.1.4 |
| 2 | U-N5.2 | T-N5.2.1, T-N5.2.2, T-N5.2.3 |
| 3 | U-N5.3 | T-N5.3.1 |
| 4 | U-N5.4 | T-N5.4.1, T-N5.4.2, T-N5.4.3 |
| 5 | U-N5.5 | T-N5.5.1, T-N5.5.4, T-N5.5.2, T-N5.5.3 (orden de la §2) |
| 6 | U-N5.6 | T-N5.6.1, T-N5.6.2, T-N5.6.3, T-N5.6.4 |
| 7 | U-N5.7 | T-N5.7.1, T-N5.7.2, T-N5.7.3 |
| 8 | U-N5.8 | T-N5.8.1, T-N5.8.2 |

En total, 8 unidades y 24 temas. El verificador los lee de la §2 del trazado, no de esta tabla.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg02.py            # LG-02.def.json -> LG-02.svg
LG02_PRIVADOS="…" python3 Generadores/verificar_lg02.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-02.svg --export-type=png --export-filename=LG-02-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-02.svg --export-type=png --export-filename=LG-02.png --export-width=3600
```

- **Toda corrección va en `LG-02.def.json`.** Cada paso tiene tres listas de bloques: `izq`, `cen` y `der`. Los tipos de bloque son `cabeza`, `tema`, `rama`, `estratos`, `ciclo`, `artefacto`, `vuelta`, `ejemplo`, `cita`, `malobueno`, `nota` y `remisiones`.
- **Composición automática.** El compositor apila los bloques, parte los renglones y calcula el alto de cada paso. La flecha central une, en orden, cada `artefacto` y `vuelta`. `realimenta` dice de dónde sale la vuelta y adónde llega.
- **Sólo la biblioteca estándar de Python.** Los anchos por carácter son los de DejaVu, tomados de la 1.1 (leídos de los TTF), con un margen del 3 %.
- **Malo frente a bueno:** si una columna tiene más de un ítem, el generador le pone viñeta y separación a cada uno.
- **Renders:** pantalla, 7,1 s; impresión, 5,9 s (2.0); después de la aplicación, 1,7 s y 3,0 s. Quedan dentro de los 60 s de la regla 5.

## Verificación

`verificar_lg02.py` importa la misma maquetación que dibuja y tiene once controles:
1. **Cobertura** frente a la §2 del trazado. Cada unidad tiene que estar como cabeza de paso y cada tema como bloque `tema`: nombrarlo en un texto no alcanza.
2. **Orden** de los pasos y de los temas.
3. **Molde:**
   - el arco;
   - en cada paso, «Paso n», la pregunta, el artefacto, el ejemplo y las remisiones;
   - en la lámina, al menos una rama, una nota, un malo frente a bueno, los estratos, el ciclo, la vuelta y «se realimenta».
4. **Texto dentro de su caja.**
5. **Superposiciones,** y cada hija dentro de su madre.
6. **Conexiones** que existen y tocan sus cajas.
7. **Ningún texto bajo 22 px.**
8. **Contraste** WCAG 2.1 ≥ 4,5:1, con la fórmula de LC-00.
9. **Ninguna línea ni barra sobre un texto.**
10. **Cada ejemplo con «ILUSTRATIVO» o con su «Fuente:».**
11. **Lo privado:**
    - en lo dibujado, ninguna IP, URL ni ruta de máquina;
    - en la definición, ningún término de la variable `LG02_PRIVADOS`. Esa lista no se escribe en el archivo.

**Resultado de la 2.0: verde en los once controles.** Se pasaron 10 términos privados. Son 87 cajas visibles, 475 renglones y 51 trazos. **Después de la aplicación:** verde en los once, con 15 términos privados; 91 cajas, 508 renglones y 51 trazos.

**Prueba aislada del verificador (R4).** Se corrió sobre copias alteradas de la definición en un directorio temporal, y cada alteración dio rojo en su control:

| Alteración | Control en rojo |
| --- | --- |
| Quitar T-N5.5.3 | 1 y 2 |
| Cambiar de lugar los pasos 3 y 4 | 2 |
| Una palabra de 52 caracteres en un artefacto | 4 y 9 |
| El carril de la vuelta en x 1300 | 9 (41 cruces) |
| Letra chica a 20 px | 7 |
| Un término de la lista privada en un ejemplo | 11 |
| Un ejemplo sin marca | 10 |
| Sin la caja de vuelta | 3 |
| Gris `#AAAAAA` | 8 |
| La columna central montada sobre la izquierda | 5 |

El control 6 no se probó con una alteración.

**Medición del ancho estimado (R4).** No se trasladó el factor de la 1.1: se volvió a medir. Se compararon los 475 renglones con la caja que da Inkscape (`--query-all`), sólo los de 6 caracteres o más. La relación entre el ancho real y el estimado fue:

| Tipografía | Renglones | Mínimo | Mediana | Máximo |
| --- | --- | --- | --- | --- |
| Sans | 268 | 0,915 | 0,958 | 0,968 |
| Sans negrita | 81 | 0,921 | 0,961 | 0,968 |
| Mono | 49 | 0,922 | 0,956 | 0,962 |
| Mono negrita | 32 | 0,911 | 0,956 | 0,967 |

El estimador nunca se quedó corto.

## Decisiones

| # | Qué | Motivo |
| --- | --- | --- |
| D1 | El concepto 1.1 del trazado (§6: sondas, escalera y cinta) se reemplaza por el molde del mapa-simple | Lo pide la carta 018: la 1.1 resumía el recorrido y no reunía todos los temas |
| D2 | De la 1.1 se conservan el título, el cartel de apertura, el corte de la guía 1 (con las flechas Panel, WebAPI e Infrastructure → Application → Domain, en estratos), la bifurcación B/C, la frase de la pirámide y el semáforo «¿Se vio fallar una vez?» | Son el texto que fija el trazado y P3 |
| D3 | El informe de aceptación (U-N5.6) va al final del paso 7, después del registro de defectos, con «se escribe al cerrar el compromiso». El paso 6 lo anuncia en la nota «Qué no es la aceptación» | Revisión 2.0, H1: en el paso 6, la flecha lo ponía antes del plan. Es el orden del trazado §6 («la aceptación va al final, porque su informe junta el de usabilidad»). Los pasos siguen en el orden de la §2 |
| D4 | Fondo blanco, cajas gris claro, sólo DejaVu Sans y DejaVu Sans Mono. No se usa la paleta de color de LC-00 | El estilo que pide la carta 018 es el del mapa-simple, y prevalece sobre la regla de la carta 014 |
| D5 | Cuerpo de 24 px; ids, preguntas de los temas, marcas y remisiones de 22 px | Es el mínimo de la carta. Ningún texto baja de 22 px |
| D6 | Ejemplos: la regla «sin ruta o código → incompleto» sale del Plan; el valor `RN99990020` es el sintético del ejemplo trabajado de `ART:L232`. La clasificación de los pasos 1 y 6 y los ejemplos de los pasos 3, 5 y 8 van ILUSTRATIVO | Regla 1 de la carta 002: nada inventado sin marca |
| D7 | Paso 4: dos ejemplos. EJ-N5.8 (esencial: fecha, autor y suplantación) va ILUSTRATIVO; EJ-N5.13, marcado complementario, lleva la cita literal de N9 §6 y su «Fuente:» | Revisión 2.0, H5: la unidad es esencial con la cuenta de la app, y la cita era una paráfrasis entre comillas |
| D12 | El punto 2 de terminado se deja con el texto del Plan («en la capa de aplicación»), y una nota dice que el Plan no separa Domain de Application: queda como pregunta abierta para la guía | Revisión 2.0, H3: `ART` no lo resuelve, y una glosa propia sería inventada |
| D13 | Glosas en el lugar: DAL, PostGIS, «del Plan» (Plan de Trabajo), compromiso, C2, SDD, spec, `TC-` y `RF-` | Revisión 2.0, H4, con las glosas de V-NOV (trazado §2). «Compromiso» sale de `ART:L131`; C2, de `ART:L175`; spec, de T-N8.1.1 |
| D8 | La traducción de stub, fake y mock es propia y se marca así en la lámina | R3: la página se abrió y la cita literal está arriba |
| D9 | La vuelta grande baja por un carril propio (x 1580) desde «se realimenta», debajo del pipeline, hasta el artefacto del paso 2 | Así no cruza ningún texto. Como en el mapa-simple, la línea larga muestra que el ciclo vuelve |
| D10 | No se dibujan las versiones de las herramientas, los escenarios E1 a E7 ni las rutas de lectura | No son conceptos de un paso. Siguen en el trazado (§1) y en `ART` §5.2.1. La revisión puede pedirlos |
| D11 | El borde punteado marca lo opcional: el artefacto E2E | Leyenda de la 1.1, «Punteada: opcional» |

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición: el corte con sondas, la escalera y la cinta. Está en `version-1.1/` |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de la revisión 1.1. Está en `version-1.1/Aplicacion.md` |

| 2.0 | 2026-12-08 | compositor, revisor y aplicador (carta 018, §3) | La pizarra con el molde del mapa-simple: ocho pasos, 24 temas y la vuelta. Aplicación de `Revision.md`: H1 (el informe de aceptación al final del paso 7), H2 (la regla del tramo también en la base, si el alta entra por QGIS; EJ-N5.7 en el rótulo), H3 (nota del punto 2 de terminado), H4 (glosas), H5 (ejemplos EJ-N5.8 y EJ-N5.13), H6 (poscondiciones), H7 (viñetas en el generador), H8 (remisiones a las guías 5 y 6) y H9 (`FPT` en las fuentes). Ninguno rechazado. Detalle en `Aplicacion.md` |
| 2.1 | 2026-12-12 | compositor txt (D39) y compositor de las marcas (D45) | Las marcas «A CONSTRUIR» de EJ-N5.7 a EJ-N5.13 pasan a «(existente)» (ver «Lam4»). Rótulo «LG-02 2.1 · pizarra · 2026-12-12» (decía «2.0 · 2026-12-08» después del cambio del 12/12). La definición suma `excepciones_a_construir`: la nota N7 nombra EJ-N5.14, que tiene salida, y la guía 1, pero la marca es la versión en .NET 10. El lienzo sigue en 2400 × 8444 |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`.

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D16: el control 11 da rojo «SIN LISTA» si `LG02_PRIVADOS` está vacía.

## Lam4 (D39: ejemplos construidos)

2026-12-12, compositor txt. Las marcas «A CONSTRUIR» de EJ-N5.7 (X2), 5.8 (X4), 5.13 (X4b), 5.11 (X5), 5.9 (X6), 5.10 (A7b y X7) y 5.12 (X8) pasan a «(existente)», la forma de X3, porque cada ejemplo tiene su `SALIDA.md` en `Ejemplos/02-Pruebas/`. Quedan la nota N7 (la versión .NET 10 de EJ-N5.14 sigue a construir) y T-N5.2.3 (el temario la mantiene «A CONSTRUIR»). El verificador no mira estas marcas: una marca «A CONSTRUIR» repuesta en X2 da verde; no se sumó control. El lienzo sigue en 2400 × 8444.


## Marcas (D45)

2026-12-12, compositor de las marcas. Desde ahora `verificar_todas.py` corre, además del verificador de esta carpeta, el control de las marcas «A CONSTRUIR» (`armado/laminas/marcas.py`): una marca repuesta en X2 da rojo y nombra la caja y el ejemplo. Antes de esta versión, 1 marca en rojo (N7); después, ninguna, con la excepción de N7 escrita en la definición.