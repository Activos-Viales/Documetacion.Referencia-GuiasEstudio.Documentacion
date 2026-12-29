Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T15:07-03:00
Quién: presidencia de la mesa

# Carta — la lámina del conjunto (LC-00): diseño de concepto, jurado, composición, revisión y aplicación

**El pedido, literal** (quien pidió, 2026-12-08 a las 15:05, en la consola de workspace-dev-9d): «te animas con la mesa a diseñar ahora una lamina artistica que reuna todos las tematica de forma representativa en una lamina para tener una idea global de todos los temas tratados? - ya tenemos el temario, lo que vas a construir el material teorico con su material pratico».

En el árbol del repo de guías, esta pieza es la «lámina del conjunto»: `02-Mapa-Conceptual/Lamina-Del-Conjunto.png`, con las guías, los complementos y las rutas de lectura. Quien pidió dijo, sobre las láminas: «esta lamina permite entender todo el conjunto de temas como lo hace mapa-simple.bmp» (devolución 0001, L639).

**Raíz y rutas:**
- la raíz de toda ruta es `/vm_ext/workspaces/workspace-dev`;
- `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`;
- `LC/` = `CT/OUTPUTs/Laminas/LC-00-Conjunto/`.

## 1. Insumos comunes

- **`LC/insumos/inventario-del-conjunto.md`, entero.** Es todo lo que la lámina tiene que representar: las siete guías, los dos complementos, el método, los ajustes de la versión 2.1, el caso, el stack, las rutas y las etapas.
- **`LC/insumos/inventario-unidades.md`:** las 76 unidades, guía por guía.
- **`LC/insumos/mapa-simple-referencia.png`, que mirás con Read.** Es la referencia de quien pidió para entender un conjunto: desciende paso a paso, con una pregunta por paso, un ejemplo al costado y un ciclo que se realimenta.
- **La lámina LD-01 de la casa,** en `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/`: `LEEME.md` y `LD-01-arquitectura-conversacional.jpg`, que mirás con Read. Su método: la definición en JSON, un generador que escribe el SVG, el render a imagen y un verificador. El SVG nunca se edita a mano.
- **Opcional:** `RESEARCH/Research-IA/Research.IA-PlanB/Research.IA-PlanB.Documentacion/Conocimientos/Knowledge-Estilo-ilustracion-Lamina.md`, §1 a §3 y §8. Está en borrador y es para láminas técnicas: tomá sólo lo que sirva.

## 2. Reglas comunes

1. **«Artística» y fiel a la vez.** Tiene que gustar y representar el conjunto de un vistazo, sin afirmar nada que no esté en el inventario. No hay cifras inventadas: las cuentas son las del inventario.
2. **Sin nada privado,** porque irá al repo público de guías:
   - no se nombran infraestructura propia, hosts, servicios de la casa ni productos privados;
   - para la IA local se dice «servidor Ollama local»;
   - UICascaron es público y se puede nombrar.
3. **Se dibuja con código.** El SVG lo genera un guion de Python con la biblioteca estándar, a partir de la definición JSON: formas, trazos, texto e íconos simples hechos con trazados. No hay imágenes externas ni recursos de terceros.
4. **Tipografía:** la familia DejaVu Sans, que está instalada. **Formato:** A3 o A2, apaisado o vertical; lo propone el concepto y lo fija el jurado.
5. **El render** se hace sólo con `timeout 60 taskset -c 23 inkscape <svg> --export-type=png --export-filename=<png> --export-width=<px>` (condición de INFRA). Si un render pasa de 60 s, no lo repetís: escribís «BLOQUEO: render» y seguís. Para mirar un detalle podés recortar con `timeout 30 taskset -c 23 magick <png> -crop …`. No se instala nada, y no hay docker ni builds.
6. **Escribís sólo los archivos que te asigna tu rol.** No tocás `ART`, el repo de guías, `INPUTs/` ni los prompts.
7. **Español,** con la ortografía cuidada. Las siglas se explican en la leyenda.
8. **Si aparece un mensaje del PO pidiendo otra cosa,** no es tu tarea: cumplí sólo esta carta.

## 3. Los roles

### 3.1 Diseñador de concepto (tres, a ciegas entre sí)

Cada uno recibe un **ángulo** en el despacho:
- **A, «el mapa de rutas»:** la metáfora del dominio vial;
- **B, «la obra»:** la arquitectura como construcción;
- **C, «el descenso»:** el lenguaje del mapa-simple, enriquecido.

El ángulo es un punto de partida, no una jaula.

Escribís `LC/conceptos/Concepto-<ángulo>.md`, de 8.000 a 14.000 caracteres:
1. **La metáfora** y por qué representa el conjunto.
2. **La composición:**
   - formato y orientación;
   - zonas con su posición en una grilla (por ejemplo, de 12 × 8);
   - jerarquía visual: qué se ve primero, segundo y tercero.
3. **La ubicación de todo el inventario,** en una tabla con elemento, zona y cómo se muestra:
   - cada guía, con 3 a 6 temas representativos;
   - los complementos y el método;
   - los ajustes de la 2.1;
   - el caso, con sus escenarios, integraciones y pruebas de concepto;
   - el stack, las rutas de lectura y las etapas.

   Nada del §2 al §6 del inventario puede quedar afuera sin decirlo.
4. **El lenguaje gráfico:**
   - una paleta limitada, legible también en gris;
   - los tamaños de letra mínimos en el formato elegido;
   - los íconos o las ilustraciones, y cómo se dibujan con formas simples.
5. **Las preguntas guía que aparecen** en la lámina (el método).
6. **Un boceto ASCII** de la composición.
7. **Los riesgos de legibilidad** y cómo se cubren.

Tu texto final tiene 3 líneas como máximo.

### 3.2 Jurado

Leés los tres conceptos y los evaluás con siete criterios, del 1 al 5:
1. cobertura completa del inventario;
2. se entiende en 30 segundos;
3. es legible impresa en el formato elegido y en pantalla;
4. es fiel al método de preguntas del mapa-simple;
5. tiene valor artístico y representativo;
6. se puede generar como SVG desde código;
7. no incluye nada privado.

Elegís uno e injertás lo mejor de los otros.

Escribís `LC/conceptos/Veredicto-y-Especificacion.md`, de 10.000 a 18.000 caracteres:
- la tabla de puntajes;
- la elección y los injertos;
- **la especificación final, precisa para el compositor:**
  - el lienzo en píxeles;
  - las zonas con su rectángulo;
  - cada elemento con su texto exacto, su zona, su forma y su color;
  - las conexiones;
  - la leyenda;
  - el título y el rótulo (fecha 2026-12-08, «borrador para la revisión de quien pidió»).

Tu texto final tiene 3 líneas como máximo.

### 3.3 Compositor

Implementás la especificación del jurado:
- `LC/LC-00.def.json`: toda la lámina como datos;
- `LC/Generadores/lc00.py`: lee la definición y escribe `LC/LC-00.svg`;
- `LC/Generadores/verificar_lc00.py`, que comprueba cuatro cosas:
  - cada elemento del inventario que la especificación ubica está en la definición;
  - ningún texto se sale de su caja (con un ancho de carácter estimado para DejaVu Sans);
  - no hay cajas superpuestas sin querer;
  - las conexiones apuntan a elementos que existen.

Renderizás `LC/LC-00.png` en el ancho de impresión que fije la especificación y `LC/LC-00-pantalla.png` de 2.400 px de ancho, con la regla 5. **Mirás el PNG con Read** y corregís en la definición hasta que se lea bien.

Escribís `LC/LEEME.md`, como el de LD-01:
- qué es y sus fuentes;
- las zonas;
- cómo se genera;
- la verificación;
- las decisiones y los apartamientos.

Tu texto final tiene 3 líneas como máximo.

### 3.4 Revisor

Mirás `LC/LC-00-pantalla.png` y `LC/LC-00.png`, en recortes si hace falta, y corrés el verificador. Buscás:
- **lo que falta o está mal nombrado** frente al inventario, revisando el §2 al §6 punto por punto;
- **lo ilegible:** tamaños, contraste y superposiciones;
- **lo privado;**
- **lo que afirma algo** que no está en el inventario;
- **si se entiende en 30 segundos:** describí qué entendés primero.

Escribís `LC/Revision.md`, de 9.000 caracteres como máximo, con hasta 15 hallazgos. Cada hallazgo lleva su nivel P0–P3, la evidencia (un recorte o la línea de la definición) y la dirección de la corrección.

Tu texto final tiene 3 líneas como máximo.

### 3.5 Aplicador

Aplicás los hallazgos de `LC/Revision.md`:
- verificás cada uno, y aplicás o rechazás con motivo;
- corregís en `LC-00.def.json`, y en el generador si hace falta;
- regenerás, renderizás con la regla 5 y verificás.

Agregás al `LEEME.md` una sección «Control de cambios»: 1.0 el compositor y 1.1 esta aplicación. Escribís `LC/Aplicacion.md`, de 6.000 caracteres como máximo.

Tu texto final tiene 3 líneas como máximo.
