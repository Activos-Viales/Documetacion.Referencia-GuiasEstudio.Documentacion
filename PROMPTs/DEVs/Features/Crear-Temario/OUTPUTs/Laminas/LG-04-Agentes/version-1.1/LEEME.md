# LG-04 · Guía 4 · Agentes, orquestación, skills y memoria — lámina de la guía

Una sola hoja que deja ver de un vistazo toda la guía 4. Arriba está la pregunta que abre el recorrido y el ejemplo común con sus dos tareas. Debajo vienen las ocho piezas, con la escalera de agencia al costado, y la bifurcación de la pregunta 9 en las dos familias de marcos. Abajo están la grilla de `Comparacion.md` y las salidas a las guías 5 y 6. A la derecha, las diez preguntas del recorrido bajan en orden, cada una con el artefacto que deja. Es un **borrador para la revisión de quien pidió** (versión 1.0, 2026-12-08; ver el control de cambios).

- **Archivos:** `LG-04.def.json` (la definición, fuente única), `LG-04.svg` (generado), `LG-04.png` (impresión, 4961 px de ancho: A3 apaisado a 300 ppp) y `LG-04-pantalla.png` (2400 px).
- **Fuentes:**
  - `BR/Guias/04-Agentes/Trazado.md`, §6 «El concepto de la lámina»: la pregunta de apertura, las diez preguntas con su artefacto, qué se ve primero, los 18 elementos con su texto exacto y el boceto;
  - el mismo trazado, §1 a §3: los nombres de los capítulos, «6 unidades, 17 temas» y el lenguaje de los ejemplos (LangChain y Agents SDK en Python; Microsoft Agent Framework en .NET), anclado en `ART` L1061 (entorno Python de los ejemplos de N11) y L1051 (T-N11.4.3: MAF por su NuGet `Microsoft.Agents.AI`);
  - `LC/LC-00.def.json`, bloque G4 (G4-PREG, G4-MARCOS-1, G4-MARCOS-2, G4-MON): los textos que tienen que coincidir;
  - `ART` 2.1: §0, para las siglas (MAF y MCP, con la definición de MCP de esa fila), y §5.4.1, T-N11.5.3 («BMAD 7 se instala con este formato: las dos filas no son independientes»), que sostiene la flecha de BMAD a Agent Skills.
- **Método:** el de LC-00 (`LC/LEEME.md`). La lámina se define en JSON, un compositor en Python con la biblioteca estándar escribe el SVG, Inkscape lo renderiza a PNG y un verificador lo controla. El SVG nunca se edita a mano. Paleta, tipografía (DejaVu Sans) y niveles de texto son los de LC-00. Lo único distinto es T0: 130 px en vez de 200, porque la hoja es A3.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados.

## Zonas

Lienzo de 4961 × 3508 px, fondo `#FAF7F0`, marco a 60 px. Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra | Elementos del concepto |
| --- | --- | --- | --- |
| Z0 Título | 120,120 – 4841,490 | Línea superior, título y la pregunta de apertura en un cartel verde a todo el ancho | 1, 2 |
| Z1 Ejemplo común | 120,510 – 3300,780 | El monumento del ejemplo común y las dos tareas como globos de diálogo: consultar y registrar, ILUSTRATIVO | 3 |
| Z2 Las ocho piezas | 120,800 – 3300,1630 | Grilla de 4 × 2 piezas, cada una con el capítulo que la explica, y la escalera de agencia de cuatro escalones | 4 a 12 |
| Z3 Bifurcación | 120,1650 – 3300,2330 | El cartel de la pregunta 9, con dos flechas a las ramas: «Cap. 4 · vive dentro de mi aplicación» y «Cap. 5 · trabaja sobre mi proyecto». En la rama derecha, la flecha de BMAD Method a Agent Skills | 13 a 16 |
| Z4 La grilla | 120,2350 – 3300,3240 | `Comparacion.md`: el texto del concepto, una tabla vacía de seis filas (blancas, construir; grises, organizar) por nueve columnas, y la nota de las columnas que no están | 17 |
| Z5 Salidas | 120,3260 – 3300,3388 | Las dos salidas, a la guía 5 y a la guía 6 | 18 |
| R1 El recorrido | 3340,510 – 4841,2730 | Las diez preguntas numeradas con su artefacto, en el orden del trazado y agrupadas por capítulo, unidas por el eje | tabla del §6 |
| R2 Leyenda | 3340,2750 – 4841,3160 | Leyenda y siglas (IA, MCP, SDK, MAF, SDD) | — |
| Rótulo | 3340,3180 – 4841,3388 | «LG-04 · borrador para la revisión de quien pidió · 2026-12-08 · A3 apaisado · generada desde `LG-04.def.json`» | — |

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg04.py                     # LG-04.def.json -> LG-04.svg
python3 Generadores/verificar_lg04.py           # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-04.svg --export-type=png --export-filename=LG-04.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-04.svg --export-type=png --export-filename=LG-04-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-04.def.json`. Los tipos de caja, la disposición (`pila`, `fila`, `grilla`, `rect`, `rel`), las conexiones y las cadenas funcionan como en LC-00.
- **Tipos nuevos** en la definición: `pieza`, `escalon`, `tarea`, `rama`, `chip`, `celda`, `cabcol`, `filamarco`, `salida` y `capitulo`.
- **Dos formas nuevas** en el compositor:
  - `d_celda` dibuja la celda vacía de la grilla, con un trazo gris de «por completar». Se anota como decoración, así que el verificador comprueba que no cruce texto.
  - `d_tarea` dibuja el globo de diálogo de cada tarea.
- Las demás formas de LC-00 siguen en el compositor sin usarse.
- Los escalones se ubican con `rel`, desde la esquina inferior izquierda de la escalera: cada uno sube 104 px y se corre 120 px a la derecha.
- Los renders tardaron 0,67 s (pantalla) y 1,39 s (impresión) en la 1.0, y 1,21 s y 1,39 s en la 1.1, dentro de la condición de 60 s.

## Verificación

`verificar_lg04.py` usa la misma maquetación que dibuja. Conserva los diez controles de LC-00 y suma uno:

1. **Inventario:** 39 entradas, cada una con su id y los fragmentos de texto que tiene que contener:
   - los 18 elementos del concepto, con su texto exacto (el 3 en tres nodos y el 18 en dos);
   - las diez preguntas con su artefacto;
   - las seis filas y las diez columnas de la grilla;
   - el rótulo.
2. **Texto dentro de su caja.**
3. **Superposiciones:** ninguna hermana pisa a otra y cada hija queda dentro de su madre.
4. **Conexiones:** cada una apunta a ids que existen y sus extremos tocan esas cajas. Están las 12 esperadas: las dos de la bifurcación, la de BMAD y los nueve tramos del eje del recorrido.
5. **Contraste WCAG ≥ 4,5:1.**
6. **Ningún texto bajo 46 px.**
7. **Ninguna línea sobre un texto.**
8. **`sobre`.**
9. **Puertos.**
10. **Decoraciones.**
11. **Coincidencia con LC-00** (nuevo): BIF, RAMA-I-M y RAMA-D-M tienen el mismo texto que G4-PREG, G4-MARCOS-1 y G4-MARCOS-2, y MON comparte con G4-MON «Ejemplo común: el asistente de inspección de tramos». Lee `../LC-00-Conjunto/LC-00.def.json`, así que si la 2.1 de LC-00 cambia ese bloque, el control lo detecta.

Además busca lo privado. Siempre busca direcciones IP, rutas de máquina y URL. También busca los términos que se le pasen en la variable `LG04_PRIVADOS`, separados por comas. Esa lista no se escribe en el archivo porque irá a un repositorio público.

**Resultado de la versión 1.1: verde** (178 formas, 143 renglones, 12 trazos, 39 entradas). **Resultado de la versión 1.0: verde** en los once controles y en lo privado, corrido con la lista de lo privado de la carta (hosts, MyAI, PushDispatch, la base de conocimientos y «de la casa»). Son 178 formas, 142 renglones, 12 trazos y 39 entradas de inventario.

El estimador de ancho es el de LC-00, medido allí contra Inkscape: la relación real/estimado quedó entre 0,909 y 0,969. **No se volvió a medir en esta lámina.** Los recortes del PNG de impresión (la relación BMAD → Agent Skills y las preguntas 9 y 10) no muestran texto cortado.

## Decisiones y apartamientos

| # | Concepto (trazado §6) | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| D1 | Formato A2 de LC-00 | A3 apaisado, 4961 × 3508. T0 a 130 px; los demás niveles, como en LC-00 (mínimo 46 px) | Lo fija la carta (regla 2). Con 130 px, el título del elemento 1 entra en un renglón |
| D2 | El título y la pregunta, arriba en el boceto | Van a todo el ancho de la hoja. El recorrido de las diez preguntas, que el boceto no ubica, ocupa una columna a la derecha | El concepto pide «las preguntas en orden, con su artefacto» y LC-00 las dibuja como un descenso. A3 no da alto para ponerlas abajo |
| D3 | «la fila de las ocho piezas» | Grilla de 4 × 2. Cada pieza lleva arriba el capítulo que la explica (Cap. 1, 2 o 3, según el índice del trazado, §2) | En una sola fila, cada pieza quedaría en unos 280 px y su texto ocuparía seis renglones. El capítulo une la pieza con el recorrido |
| D4 | Escalera: un solo texto, «0 Llamada única · 1 Con herramientas · 2 Workflow · 3 Agente» | Cuatro escalones, cada uno con su parte del texto, y el título «Escalera de agencia · quién decide el próximo paso» | Se dibuja como escalera. El verificador busca las cuatro partes. El subtítulo repite la pregunta 3, cuyo artefacto es la «Decisión de escalón». El subtítulo se aparta del de la fuente, «Escalera de agencia · ¿qué puede hacer el modelo?» (`AIL:L804`): es un apartamiento declarado. Sin las flechas 0 → 1 → 2 → 3 de `AIL:L809`: la forma de escalera ya da el orden |
| D5 | Elemento 16, «Flecha entre ramas» | La flecha va **dentro de la rama derecha**: de BMAD Method a Agent Skills, con el rótulo «BMAD 7 se instala como skills» encima | Los dos marcos son de la misma familia, la de organizar. `ART` §5.4.1 (T-N11.5.3) dice «BMAD 7 se instala con este formato», el de Agent Skills. Una flecha entre las dos ramas uniría marcos que no se relacionan |
| D6 | Elementos 14 y 15 | Textuales de G4-MARCOS-1 y G4-MARCOS-2. En la rama izquierda se suma una línea con el lenguaje de cada ejemplo (Python y .NET, trazado §3) | Equilibra las dos ramas sin agregar temas. **Apartamiento declarado de la regla 3** (no es uno de los 18 elementos): se ancla en `ART` L1061 (Python, entorno de los ejemplos de N11) y L1051 (T-N11.4.3, MAF por su NuGet). `ART` no dice «C#», por eso dice «.NET» |
| D7 | Grilla de `Comparacion.md` | Texto exacto del elemento 17 y, debajo, la tabla con las nueve columnas como encabezado y seis filas vacías, con «por completar» | El encabezado repite las columnas del texto 17, pero así la tabla se lee sin ir y volver. Las filas usan «Agents SDK» y «MAF» (la sigla está en la leyenda) para que el nombre entre en 420 px |
| D8 | — | Nota bajo la grilla: «Filas blancas: construir · grises: organizar · celdas por completar en el cap. 6 · sin columna para modelo y contexto, subagente ni MCP» | El trazado lo marca en «qué se ve primero». Explica por qué hay ocho piezas y nueve columnas que no se corresponden una a una, y que las celdas vacías se llenan en el cap. 6 (T-N11.6.2, `ART` L1056). Los rótulos de fila se acortaron para que la nota entre en un renglón |
| D12 | — | Leyenda: «placa negra del recorrido = artefacto que deja la respuesta» | Las salidas a las guías 5 y 6 también son barras negras, pero no son artefactos; empiezan con «→ Guía n» y se leen solas |
| D13 | — | Los diez círculos del recorrido miden 82 px (eran 70) | El 10 llenaba el círculo de borde a borde. Bajar el cuerpo no se puede: ya está en 46 px, el mínimo. La pregunta 1 pasó a dos renglones |
| D9 | Ejemplo común (elemento 3) | Se rotula «ILUSTRATIVO: datos inventados», y las tareas se titulan «Tarea 1 · consultar» y «Tarea 2 · registrar» | Lo pide el concepto (ILUSTRATIVO). Los verbos salen del trazado, §1 (consulta para consultar, carga para registrar) |
| D10 | — | Los títulos de las tareas van en verde oscuro (`preg`) y no en el verde de la IA | `ia` (#009E73) sobre blanco da 3,42:1, por debajo de 4,5:1 |
| D11 | Línea superior | «Guías de estudio · Activos viales · lámina de la guía 4 · 6 unidades, 17 temas» | Cuentas del trazado (§2, «Seis capítulos y diecisiete secciones»). Es la misma primera línea de LC-00 |

**Hermanas:** no tiene (trazado §6). La familia con LC-00 se mantiene con la misma paleta, los mismos carteles verdes de pregunta, las placas negras de artefacto con el eje, el monumento del ejemplo común y los mismos bordes de zona.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto del trazado, §6. Generador y verificador copiados de LC-00 1.1 y adaptados: dos formas nuevas y un control nuevo, la coincidencia con LC-00. Verificador de once controles, en verde |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de `Revision.md`: H1, H2, H4 y H5 aplicados; H3 aplicado sólo como declaración en D4; H6 rechazado. Detalle en `Aplicacion.md` |
