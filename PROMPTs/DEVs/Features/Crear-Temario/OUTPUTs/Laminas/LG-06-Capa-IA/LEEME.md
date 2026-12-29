# LG-06 2.3 · La IA dentro de la aplicación vial — pizarra de la guía 6

**Qué es.** Una sola hoja, de arriba abajo, que reúne **los 9 capítulos y los 32 temas** de la guía 6 con el lenguaje del mapa-simple: un paso por capítulo, con su pregunta, el artefacto que deja, un ejemplo del caso vial, sus temas como conceptos, las ramas, las notas «qué no es», malo frente a bueno, las remisiones y la vuelta que se realimenta. Rehace la lámina 1.1 (un resumen de 10 preguntas sobre el dibujo de la LD-01), que pasó a `version-1.1/`, por el pedido de quien pidió del 2026-12-08 a las 20:41: «que queden como una pizarra que reúna todos los conceptos» (carta `EXP2/evidencia/018-carta-laminas-como-pizarra.md`).

**La 2.1** (fase 1325, carta `EXP2/evidencia/035` §2; quien pidió aprobó las pizarras el 2026-12-09 a las 10:55) suma lo nuevo de la guía 6 por la errata 2.1.3: en el paso 4, T-N12.3.5 con su título nuevo («Montar tu ecosistema de IA local con Compose») y T-N12.3.6 («Conectar el editor a tu servidor local (opcional)»); y **la zona «Tu ecosistema de IA local»**, entre la vuelta y el cierre. Va como zona y no como hoja aparte: es la lámina del concepto `BR/Guias/06-Capa-IA/Notas/Lamina-Ecosistema.concepto.md`, con sus seis preguntas y sus doce textos, dibujada con los bloques de la LG-06. Es genérica: «tu ecosistema de IA local», sin nada de una infraestructura propia. La definición, el SVG, los generadores y el LEEME de la 2.0 están en `version-2.0/`.

- **Archivos:** `LG-06.def.json` (la definición, fuente única), `Generadores/lg06.py` (el compositor), `Generadores/verificar_lg06.py` (el verificador), `LG-06.svg` (generado), `LG-06-pantalla.png` (2400 × 10922 px) y `LG-06.png` (impresión, 3600 × 16383 px). `recortes/comp-*` son los detalles que se miraron al componer, y `recortes/apl-*`, los de la aplicación. `version-1.1/` guarda la lámina anterior entera (definición, generadores, SVG, PNG, LEEME, revisión, aplicación y recortes). `Revision.md` y `Aplicacion.md` son los de la 2.0.
- **Fuentes del contenido (2.1):** para T-N12.3.5, T-N12.3.6 y la zona, el capítulo `BR/Guias/06-Capa-IA/U-N12.3.md` (partes 1 y 2 de cada tema) y el concepto de la lámina del ecosistema. El trazado todavía nombra T-N12.3.5 con el título viejo y no tiene T-N12.3.6: manda el capítulo.
- **Fuentes del contenido:** el trazado de la guía 6, `BR/Guias/06-Capa-IA/Trazado.md` (§1 ficha, §2 índice y preguntas, §4 remisiones, §5 plantillas, §6 concepto); `ART` 2.1.1, §5.6.1, que no cambió N12 respecto de la 2.1 (`CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md` no nombra N12) (cada línea «qué es · qué no es» de los temas, las unidades, los ejemplos comunes de T-N11.6.1); y, para los anillos y el ciclo, `CDF` §3.1 (L790-L826) y §7.1-§7.2 (L1596-L1640).
- **Molde:** `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`.

## El molde: qué tomó del mapa-simple

| Rasgo del mapa-simple (carta 018 §1) | Dónde está en la LG-06 |
| --- | --- |
| 1. Frase del arco arriba | Debajo del título: «cómo se le suma a la aplicación de la guía 1 un asistente conversacional que se puede defender pieza por pieza…» (Trazado §1, «Qué deja») |
| 2. Descenso por pasos | 9 pasos, en el orden de la §2 del trazado (U-N12.9 en el 3.º). Izquierda: «Paso n: nombre», el id y la pregunta identificadora. Centro: el artefacto (caja gris, monoespaciado) y la flecha al paso siguiente. Derecha: el ejemplo, entre comillas, con barra y su marca |
| 3. Todos los temas | Dentro de su paso, a la izquierda: título, id en chico y una línea «qué es · no es» de `ART` §5.6.1 |
| 4. Ramas | Paso 1, «No / Sí» (la rama «no» a trazos, termina); paso 2, los anillos concéntricos; paso 3, las tres superficies; paso 4, los tres proveedores; paso 5, la escalera de conocimiento; paso 6, sólo lectura / escritura; paso 7, garantía / conducta; paso 8, inyección (LLM01) / agencia excesiva (LLM06); paso 9, agregada / modificada por la IA / modificada por otro motivo (`ART` T-N12.8.1) |
| 5. Notas al costado | Inspector, el turno, cómo se lee, «El código elige; el modelo redacta» (con «No es»), rótulo de origen, primero sin modelo, proveedor · modelo · adaptador, ids retirados, el autor, el umbral, la telemetría, el integrador, lo que deja, lo que queda fuera |
| 6. Malo frente a bueno | Pasos 1, 3, 4, 5, 6, 7 y 8, cada uno con el tema del que sale el criterio |
| 7. Lo que contiene un artefacto | Cada caja central lista sus campos (los de las plantillas de Trazado §5 donde las hay) |
| 8. Ciclo que se realimenta | «Medición en uso (etapa 7 del CDF)» al pie del descenso, con la flecha de vuelta por el borde derecho hasta el paso 2 y la palabra «se realimenta» (`CDF:L1605`, ciclo de la frontera; `ART` T-N12.2.1) |
| 9. Remisiones | Etiquetas chicas al pie de cada paso («→ guía 1, U-N1.2 · U-N1.3 · U-N1.5»), sin explicarlas. Cubren la tabla «Lo que la guía 6 toma» de Trazado §4, fila por fila, y las remisiones hacia adelante (3) y (1) de Trazado §2 («→ paso 4, T-N12.3.1 (streaming)», «→ paso 6, T-N12.5.3») |

**Estilo:** fondo blanco, texto negro, cajas gris claro (`#EEEEEE` y `#F6F6F6`), líneas finas grises, DejaVu Sans y DejaVu Sans Mono. Cuerpo de 22 a 25 px en la versión de pantalla; ids y marcas, 20 px.

## Zonas

Lienzo de 2400 px de ancho; el alto lo da el contenido (10922 px). Tres columnas fijas: izquierda 60–880, centro 920–1480 y derecha 1520–2340; la vuelta que se realimenta corre por x = 2372.

| Zona | Qué muestra |
| --- | --- |
| Cabecera | Título y frase del arco |
| Entrada | Inspector (izq.), el turno (centro, monoespaciado), cómo se lee y «Datos inventados · todo corre también sin modelo» (der.) |
| Pasos 1 a 9 | Uno por capítulo, separados por un filete. Cada fila: paso + temas · artefacto + rama · ejemplo + notas + malo/bueno + remisiones |
| Vuelta | Lo que deja la guía (izq.), «Medición en uso» (centro) y «se realimenta» con su explicación (der.) |
| Zona del ecosistema (2.1) | «Tu ecosistema de IA local», con la pregunta que abre («¿Está listo mi servidor?»). Izquierda: las seis preguntas en orden, «Tu aplicación va afuera» y «Sin números medidos». Centro, encadenado: el modelo, `compose.yaml`, quién llega (aplicación, editor y `curl`, en rama), el gateway, la máquina con la red interna y el motor (anillos), «¿Listo?» (No, a trazos: falta el modelo → perfil descarga; Sí), tokens por segundo y el editor. Derecha: el ejemplo de la prueba de vida (`SALIDA.md`, paso 2), «Qué no es», dos malo/bueno y remisiones |
| Cierre | Fuera de esta guía, leyenda con siglas, rótulo con las cuentas |

## Cobertura

| Paso | Unidad | Temas |
| --- | --- | --- |
| 1 | U-N12.1 | T-N12.1.1, T-N12.1.2, T-N12.1.3 |
| 2 | U-N12.2 | T-N12.2.1 a T-N12.2.4 |
| 3 | U-N12.9 | T-N12.9.1 a T-N12.9.5 |
| 4 | U-N12.3 | T-N12.3.1 a T-N12.3.6 (la 6, desde la 2.1, por el capítulo) |
| 5 | U-N12.4 | T-N12.4.1 a T-N12.4.3 |
| 6 | U-N12.5 | T-N12.5.2, T-N12.5.3 (T-N12.5.1 y T-N12.5.4 no existen: nota al costado) |
| 7 | U-N12.6 | T-N12.6.1 a T-N12.6.4 |
| 8 | U-N12.7 | T-N12.7.1 a T-N12.7.4 |
| 9 | U-N12.8 | T-N12.8.1, T-N12.8.2 |

9 unidades y 32 temas, los mismos que la §2 del trazado y su cuenta de la §3 («32 temas (3 + 4 + 5 + 5 + 3 + 2 + 4 + 4 + 2)»). El verificador los lee del trazado, no de una lista copiada. **Desde la 2.1 son 33:** el verificador suma los encabezados `### T-N12.k.j` del capítulo U-N12.3 (errata 2.1.3). El título del capítulo manda sobre el del trazado, y el único id nuevo tiene que ser T-N12.3.6; si suma otro, o ninguno, da rojo.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg06.py                     # LG-06.def.json -> LG-06.svg
LG06_PRIVADOS='<términos separados por coma>' python3 Generadores/verificar_lg06.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-06.svg --export-type=png --export-filename=LG-06-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-06.svg --export-type=png --export-filename=LG-06.png --export-width=3600
```

- Toda corrección va en `LG-06.def.json`. Cada paso tiene `izq`, `centro` y `der`, listas de bloques: `tema`, `artefacto`, `nota`, `ejemplo`, `malobueno`, `etiquetas`, `texto`, `fila` (rama con hijos; `termina` la deja a trazos), `anidado` (anillos) y `escalera`. Un párrafo es un texto o una lista de `[estilo, texto]`.
- El compositor usa sólo la biblioteca estándar. Parte los renglones con la tabla de anchos de DejaVu de `lc00.py` (más 3 %). La columna del centro se encadena sola: cada bloque baja al siguiente y el último de un paso, al primero del siguiente.
- **Render medido** (2026-12-08, `timeout 60 taskset -c 23`): pantalla 3,5 s y 5,8 s; impresión a 3600 px, 10,0 s y 13,3 s. Tras la aplicación: pantalla 1,8 s e impresión 3,2 s. Dentro de los 60 s: no hay BLOQUEO.

## Verificación

`verificar_lg06.py` importa el compositor y comprueba once cosas sobre lo que se dibuja: (1) **cobertura** contra la §2 del trazado: cada U-N12.k y cada T-N12.k.j presente, dentro de su unidad, sin ids de más y en el mismo orden; cada tema con el título de la §2 (sin los acentos graves) y una línea «qué es · no es» de 20 caracteres o más que dice qué no es, salvo T-N12.6.2, excepción declarada porque su ficha no trae negación (`ART:L583`); (2) **molde**: arco, nombre y pregunta por paso, artefacto primero en el centro (gris y sólo monoespaciado), ejemplo primero a la derecha con su marca, remisiones en cada paso, al menos una rama, un malo/bueno, una nota «No es:» y la vuelta «se realimenta» en su bloque; (3) 25 **textos clave** del concepto de Trazado §6; (4) el **rótulo** exacto; (5) texto dentro de su caja; (6) superposiciones y columnas; (7) conexiones a ids que existen; (8) ninguna línea sobre un texto; (9) cuerpo ≥ 22 px y nada bajo 20 px; (10) contraste ≥ 4,5:1; (11) lo privado: IP, rutas de máquina, URL y los términos de `LG06_PRIVADOS`, que no se escriben en el archivo porque el material irá a un repositorio público.

**Control 12 (2.1), la zona del ecosistema:** artefacto primero al centro, ejemplo con marca primero a la derecha, remisiones, una rama, una nota «No es:» dentro de la zona y los doce textos exactos del concepto, que el verificador lee del concepto (no de una lista copiada). En el control 11, la única IP admitida es `127.0.0.1`, la de la propia máquina: el concepto la pide («sólo 127.0.0.1») y no identifica a nadie.

**Resultado de la 2.1: verde** en los doce controles, con diez términos en la variable: 9 unidades y 33 temas, 123 cajas, 593 renglones y 124 trazos; 2400 × 10920 px (impresión, 3600 × 16380). **Prueba aislada** (siete copias de la definición, fuera de la carpeta), las siete en rojo con salida 1, cada una en su control: sin la zona (12); el gateway con otro texto (12); otra IP en una nota (11); sin T-N12.3.6 (1); T-N12.3.5 con el título viejo (1); la zona sin ejemplo (12); la zona sin «No es:» (12).

**Resultado de la 2.0 aplicada: verde** en los once controles, con 9 unidades y 32 temas, 96 cajas, 493 renglones y 98 trazos (la del compositor: 88, 453 y 77).

**Prueba de que el verificador muerde** (mutaciones sobre una copia de la definición, una por vez): quitar T-N12.3.2, sumar un tema inventado, quitar el ejemplo del paso 3, bajar el cuerpo a 18 px, poner el texto en gris claro, meter un término privado, cambiar el rótulo, invertir el orden de dos pasos, quitar «se realimenta» del bloque de la vuelta, ensanchar una columna hasta pisar a la vecina, correr la vuelta sobre la columna derecha y sacar el texto de su caja. Las doce dan **rojo** con el control que corresponde. La primera versión de la prueba de la vuelta dio verde porque la leyenda también dice «se realimenta»: el control pasó a mirar el bloque de la vuelta. **Aplicación (H7):** tres mutaciones más sobre una copia fuera de la carpeta, una por vez: cambiar el título de T-N12.6.4, vaciar la línea de T-N12.4.3 y quitarle la negación a la de T-N12.3.2. Las tres dan **rojo** en el control 1; quitarle una frase a T-N12.6.2, la excepción, da verde, como se declara.

## Decisiones y apartamientos

| # | Qué | Decisión | Motivo |
| --- | --- | --- | --- |
| D1 | El dibujo de la LD-01 (ocho zonas, el puerto al centro) | Se deja: la 2.0 usa el molde del mapa-simple. El puerto queda como artefacto del paso 1 («Diagrama de capas con el puerto») y el turno, como nota de entrada | La carta 018 §1 fija el molde; el concepto de Trazado §6 sigue en las preguntas y en 25 textos que el verificador busca |
| D2 | Dos artefactos en el paso 1 | «La decisión» y «Diagrama de capas con el puerto», unidos por la rama No / Sí | Trazado §6 da dos preguntas a U-N12.1 (1 y 2) |
| D3 | Ramas | Hijos en fila con corchete arriba y junta abajo; la rama que termina, a trazos. Los anillos, concéntricos; la escalera, en escalones | Es la forma del mapa-simple (épicas, historias) y de los anillos de `CDF` Figura 3.1 |
| D4 | La vuelta que se realimenta | De «Medición en uso (etapa 7 del CDF)» al paso 2, por el borde derecho | `CDF:L1605`: «El regreso de E7 a E2. Lo que la medición muestra … vuelve al mapa de anillos y la frontera se corre»; `ART` T-N12.2.1: «la etapa 7 vuelve a la 2» |
| D5 | Ejemplos | Todos ILUSTRATIVOS. Los de los pasos 1, 4 y 6 son el enunciado común de `ART` T-N11.6.1 («¿Qué defectos abiertos tiene el tramo T-12?», «Anotá un bache en el km 3,2 del mismo tramo»); en el 4, el objeto `{ tramo…, severidad: null }` no es del enunciado sino la salida estructurada de T-N12.3.2 (EJ-N12.25, `ART:L1186`, `L1227`), y la marca lo dice; el del anillo 3 («¿Cómo pido viáticos para la inspección?», paso 2) es propio y sigue `CDF` tabla 3.1 («orienta y deriva, sin inventar el procedimiento ajeno»); el del 3, la historia de `ART` §5.6.1; «No está en la ayuda» es de `CDF` §3.1. Los demás («¿Qué es una fisura?», el instructivo, la descripción con inyección, la fila de delta) son propios y van marcados | Carta 018 §1.2: entre comillas y marcado ILUSTRATIVO cuando no sale de una fuente |
| D6 | Superficies de la consola (992 y 561–991 px) y Gemini por el cliente de OpenAI | Se muestran como en `ART` T-N12.9.3 y T-N12.3.4, con su marca: la hoja inferior lleva «criterio del material · SIN VERIFICAR» y la caja de Gemini, «SIN VERIFICAR en .NET» | Trazado §3 (`TR:L133`) y §9 (`TR:L284`, `L295`) dejan la hoja inferior «como criterio del material, SIN VERIFICAR» y el SDK .NET de OpenAI contra el endpoint compatible de Gemini SIN VERIFICAR (`ART:L1188`) |
| D7 | Umbral ≥ 90 % | Nota «El umbral es del proyecto», como criterio del material | Trazado §3, «Ancla pública»: el umbral va como criterio del material |
| D8 | Siglas y paquetes | En la leyenda: CDF, V2, RAG, ADR, OWASP con LLM01 y LLM06, k de M, DoD n, I0 a I7 y chip de contexto. En las cajas de proveedor, «paquete OllamaSharp», «cliente de OpenAI» y «paquete Anthropic»; los nombres completos, en la nota «Proveedor · modelo · adaptador» (`Microsoft.Extensions.AI.OpenAI`, `ART:L1188`) | Un novato que baja la pizarra no tiene `ART` §0 a mano |
| D9 | P3 y P4 (stack en estratos, banda de disciplinas) | No aplican | Son de las láminas 1, 2 y 3 |
| D10 | Lo privado | Ningún host, ni producto propio, ni conocimiento interno; la IA local es «servidor Ollama local» | Carta 018 §2 |
| D11 | Tamaño | 2400 × 8403 px (pantalla); sin bandas | Carta 018 §1: tamaño libre; las bandas eran para la guía 1 |
| D12 | La zona del ecosistema (2.1) | Zona aparte, después de la vuelta y antes del cierre, con la forma de un paso pero sin número: no entra en el descenso ni en la vuelta | Es una lámina más de la guía 6 (errata 2.1.3) y la carta 035 deja elegir zona u hoja; como zona, la guía sigue con una sola hoja. No tiene número porque el capítulo 4 ya es U-N12.3 |
| D13 | Ejemplo de la zona | El de la prueba de vida: `/api/version` contesta y `/api/tags` da la lista vacía, «encendido no es listo», con su fuente (`SALIDA.md`, paso 2, citado en U-N12.3 parte 2) | Es la pregunta que abre el concepto. Sin la versión ni números medidos: el concepto dice «Sin números medidos en la lámina: los valores viven en la guía» |

**Lo que puede cambiar la pizarra** (Trazado §9): si el piloto adopta PP-4 (el escenario conversacional propio), cambian el paso 9 y la nota del integrador.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta `EXP2/evidencia/014`, §3.1) | Primera composición, sobre la LD-01 (ver `version-1.1/LEEME.md`) |
| 1.1 | 2026-12-08 | aplicador (carta `EXP2/evidencia/014`, §3.3) | Revisión H1 a H8 aplicada (ver `version-1.1/Aplicacion.md`) |
| 2.0 | 2026-12-08 | compositor (carta `EXP2/evidencia/018`, §3) | Rehecha como pizarra con el molde del mapa-simple: 9 pasos, 32 temas, artefacto central monoespaciado, ramas, notas, malo/bueno, remisiones y la vuelta que se realimenta. Compositor y verificador nuevos (once controles, con cobertura contra el trazado), en verde; doce mutaciones, en rojo. Borrador para la revisión |
| 2.0 | 2026-12-08 | aplicador (carta `EXP2/evidencia/018`, §3) | Revisión 2.0 aplicada: H1 a H8 los ocho (ver `Aplicacion.md`). SIN VERIFICAR en la hoja inferior y en Gemini; remisiones completas según Trazado §4 y la (3) hacia adelante; paquetes con nombre completo y leyenda con DoD, I0 a I7, LLM01/LLM06 y chip de contexto; marca doble en el ejemplo del paso 4; ramas en los pasos 8 y 9; anillo 3 en el ejemplo del paso 2; el verificador exige título y línea por tema; temario 2.1.1. Verde en los once controles; 2400 × 8744 px |
| 2.1 | 2026-12-09 | constructor (carta `EXP2/evidencia/035` §2, fase 1325) | Paso 4: T-N12.3.5 con el título y la línea del capítulo, T-N12.3.6 nuevo, y la remisión «→ abajo, «Tu ecosistema de IA local»». Zona nueva del ecosistema de IA local (D12, D13). En el generador, `zonas` y `fila_de_zona`; en el verificador, la cobertura con el capítulo, el control 12 y `127.0.0.1` admitida en el 11; acepta una definición como argumento. Verde en los doce; siete mutaciones en rojo. 2400 × 10920 px; renders de 2,2 s (pantalla) y 3,9 s (impresión). Recortes `recortes/a13-*` |
| 2.3 | 2026-12-15 | compositor (extensión, pieza §3.3) | **Sólo el paso 5 (U-N12.4) y el rótulo.** Entran T-N12.4.4 «Dos modelos y un almacén» y T-N12.4.5 «Búsqueda híbrida con RRF» con su línea «qué es · no es» (temario 2.2, §5.6.1, sin citas); el peldaño «RAG con citas (fragmentos)» abre la rama «¿quién da los vectores?» · «¿dónde quedan?» · «¿cómo se busca?»; debajo, «Ficha de la recuperación» con sus filas ampliadas (Modelo de embeddings, Almacén, Consulta); a la derecha, el ejemplo ILUSTRATIVO FL-3 → términos / «grietas a lo largo de la calzada» → coseno y el malo/bueno promediar / fusionar por puesto. Fuentes: `Cohesion/G6-EMB/Diseno.md` §2 y §5, el capítulo `06-Capa-IA/U-N12.4.md` (T-N12.4.3 parte 7, T-N12.4.4 y T-N12.4.5) y el temario 2.2; el anclaje de los dos temas no tiene P0 y su P1 (la revisión que cita EJ-N12.27) no toca la lámina. Rótulo «9 capítulos · 35 temas · 28 ejemplos». Generador sin cambios. Verificador: cobertura de 35 (T-N12.4.4 y .5 valen en la §2 o sumados por el capítulo) y control 14 (a–g), en rojo contra `version-2.2/` y en verde; 16 fallas plantadas, cada una en rojo en su regla. 2400 × 11698 px (impresión 3600 × 17547); render 2,4 s y 4,2 s. Recortes `recortes/comp-23-*`; la 2.2 entera, en `version-2.2/` |
| 2.3 | 2026-12-15 | aplicación de la revisión (`G6-EMB/Poster/Revision.md`, H9) | La fila «Consulta» de la ficha suma «¿qué cuenta como evidencia?», que el capítulo (T-N12.4.5) dice que esa fila suma. Una línea más: el paso 5 mide 1356 px y el corrimiento declarado pasa de +776 a +805 (lo aprobado no se mueve; lo de abajo baja lo declarado). Verificador: 14h, la fila «Consulta» pregunta por cada cosa que el capítulo enumera, leída del capítulo; en rojo contra la 2.3 anterior y en verde ahora (también con `verificar_todas`; con la lista vacía, rojo). 2400 × 11727 px (impresión 3600 × 17591); render 2,2 s y 3,9 s. Recortes `recortes/apl-23-*` |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. **2.2. Nota 1 de la 1325:** el gateway va dentro de «Tu máquina», con un tipo nuevo del generador, `recuadro` (rótulo arriba y bloques encadenados adentro); el control 12 lo exige (falla plantada: el gateway afuera, rojo). **Nota 2:** las medidas de este LEEME son las de los PNG. El control 1 acepta T-N12.3.6 en el trazado (la errata ya lo llevó). `LG06_PRIVADOS` vacía da rojo (antes, aviso).

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D14: la marca de E-3 dice «la historia del temario (N12)», sin «ART §». La docstring de `b_recuadro` deja de citar la nota del verificador. SVG y PNG regenerados.

## Fase 1400 (D34: sin el trazado)

2026-12-10, armador de láminas del retrabajo. La marca de E-7 cita «(T-N12.6.3)», donde la guía comenta la plantilla de la batería, y el cierre dice «Contenido: los capítulos y temas de la guía 6, …». Cambia el SVG en esas dos líneas (mismo alto). El verificador suma un control: ni la definición (sus valores; una ruta a `Trazado.md` es metadato que el armado poda) ni el SVG citan el trazado. Fallas plantadas en copias, en rojo; con la lista vacía, rojo.

## La 2.3: apartamientos del diseño (`Diseno.md` §5)

| # | Especificado | Hecho | Motivo |
| --- | --- | --- | --- |
| A1 | «el artefacto que ya existe: Ficha de la recuperación, con tres filas ampliadas» | Caja gris nueva en la lámina con las tres filas y «y sus otras ocho filas (T-N12.4.3)» | La ficha existe en la guía (T-N12.4.3, parte 7, once filas), no en la lámina; sin la cuenta se leería como una ficha de tres filas. El control 14c lee las filas y las ampliadas del capítulo |
| A2 | La línea «qué es · no es» de §2 | La de la fila del temario sin las citas a `AIL`; `Microsoft.Extensions.VectorData` en monoespaciado | Como las líneas vigentes de los temas; el control 14a la compara con la fila |
| A3 | «la fisura FL-3» → términos | «¿Qué dice el manual sobre la fisura FL-3?», con su marca ILUSTRATIVO | Es la pregunta literal del escenario E1 de T-N12.4.5 |
| A4 | Malo: «promediar puntajes» | «normalizar el coseno y la cuenta de términos y promediar los puntajes: mezcla escalas distintas» | T-N12.4.5, parte 2 («Qué no es») y parte 5 |
| A5 | La fórmula | `1/(60 + puesto)` con espacios duros | Que el renglón no la parta |
| A6 | Rótulo | Además de las cuentas: «el temario 2.2» (antes 2.1.1) y el capítulo U-N12.4 como fuente | Cambió la fuente |
| A7 | Sin mover lo aprobado | Pasos 1 a 4 y lo ya aprobado del paso 5, iguales; del paso 6 al cierre, corrimiento vertical de **+805 px** (el paso 5 pasa de 551 a 1356 px; +776 y 1327 antes de la revisión); la remisión del paso 5 baja dentro de su paso | El paso 5 sólo puede crecer hacia abajo; el control 14g lo compara con `version-2.2/` y el corrimiento declarado |
