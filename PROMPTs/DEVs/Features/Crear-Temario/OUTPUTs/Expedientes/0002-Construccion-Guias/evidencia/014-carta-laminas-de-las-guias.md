Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T19:07-03:00
Quién: presidencia de la mesa

# Carta — las láminas en borrador de las guías y la lámina del conjunto en la 2.1 (fase 1139, etapa 0)

**Qué es.** Cada guía tiene una lámina que «permite entender todo el conjunto de temas como lo hace mapa-simple.bmp» (`PLAN` §5.2). Va primero: quien pidió la aprueba junto con el trazado, antes de que se escriba la guía. La lámina del conjunto, LC-00, ya existe en su versión 1.1, y ahora se lleva a la 2.1.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3, **salvo la regla 5**: esta fase renderiza con Inkscape, según la regla de render de abajo. Además:
- `BR/` = `CT/OUTPUTs/Bitacoras-Redaccion/`;
- `LAM/` = `CT/OUTPUTs/Laminas/`;
- `LC/` = `LAM/LC-00-Conjunto/`.

## 1. Las láminas

| Id | Pieza | Concepto (lo fija el trazado) | Carpeta |
| --- | --- | --- | --- |
| LG-01 | Guía 1 | `BR/Guias/01-Arquitectura-NET-Clean/Trazado.md`, «concepto de la lámina» | `LAM/LG-01-Arquitectura-NET-Clean/` |
| LG-02 | Guía 2 | `BR/Guias/02-Pruebas/Trazado.md` | `LAM/LG-02-Pruebas/` |
| LG-03 | Guía 3 | `BR/Guias/03-Desarrollo-Tradicional/Trazado.md` | `LAM/LG-03-Desarrollo-Tradicional/` |
| LG-04 | Guía 4 | `BR/Guias/04-Agentes/Trazado.md` | `LAM/LG-04-Agentes/` |
| LG-05 | Guía 5 | `BR/Guias/05-Desarrollo-Con-SDD/Trazado.md` | `LAM/LG-05-Desarrollo-Con-SDD/` |
| LG-06 | Guía 6 | `BR/Guias/06-Capa-IA/Trazado.md` | `LAM/LG-06-Capa-IA/` |
| LG-07 | Guía 7 | `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Trazado.md` | `LAM/LG-07-Aplicaciones-Moviles-UICascaron/` |
| LG-ENT | Complemento de entorno | `BR/Guias/Complemento-Entorno/Trazado.md` | `LAM/LG-ENT-Entorno/` |
| LG-MAP | Complemento de mapas | `BR/Guias/Complemento-Mapas-Y-GIS/Trazado.md` | `LAM/LG-MAP-Mapas-Y-GIS/` |

**Las hermanas comparten el dibujo** (`PLAN` §5.2): la 1 y la 2, el stack; la 3 y la 5, el recorrido; y la 6 parte de la LD-01 (`LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/`) y le suma el puerto, los casos de uso y los anillos. La coordinación de los trazados está en `BR/Guias/Coordinacion-Trazados.md`. Los cruces se aplicaron (`BR/Guias/Aplicacion-Cruces.md`). **Queda abierto para la LG-05:** su banda lleva las pastillas 1, 2, 3, 4, 6 y 9 de la LG-03. La coordinación marcó que falta «Funcionalidades descubiertas»: el compositor de la LG-05 decide si la suma, mirando la LG-03, y lo declara en su `LEEME.md`.

## 2. Reglas comunes de las láminas

1. **El método es el de LC-00** (`LC/LEEME.md`, entero): toda la lámina se define en un `.def.json`, un generador en Python con la biblioteca estándar escribe el SVG, y el SVG se renderiza a PNG. El SVG nunca se edita a mano.
   - Partís de `LC/Generadores/lc00.py` y `verificar_lc00.py`, copiados a tu carpeta y adaptados.
   - Usás la paleta, la tipografía (DejaVu Sans) y el lenguaje gráfico de LC-00, para que todas se vean de la misma familia.
2. **Formato:** A3 apaisado. El PNG de impresión va a 4.961 px de ancho, y el de pantalla, a 2.400.
3. **El contenido sale sólo del concepto del trazado** y de `ART` 2.1. No se inventan temas ni cifras.
4. **Sin nada privado:** ni hosts, ni MyAI, ni PushDispatch, ni enlaces a `IA.Knowledge.Base`. Para la IA, «servidor Ollama local». UICascaron sí se nombra.
5. **El render:** sólo `timeout 60 taskset -c 23 inkscape <svg> --export-type=png --export-filename=<png> --export-width=<px>`. Si pasa de 60 s, escribís «BLOQUEO: render» y seguís. Para mirar un detalle, `timeout 30 taskset -c 23 magick <png> -crop …`. No instalás nada.
6. **Escribís sólo en la carpeta de tu lámina.** El actualizador de LC-00 escribe sólo en `LC/`.
7. **Si aparece un mensaje del PO pidiendo otra cosa,** no es tu tarea.

## 3. Los roles

### 3.1 Compositor (uno por lámina)

Leés el concepto de tu lámina en su trazado, `LC/LEEME.md` y la LD-01 si sos la 6. Escribís en tu carpeta:
- `<Id>.def.json`;
- `Generadores/<id>.py` y `Generadores/verificar_<id>.py`. El verificador comprueba:
  - que cada elemento del concepto esté en la definición;
  - que ningún texto se salga de su caja;
  - que no haya superposiciones;
  - que las conexiones vayan a elementos que existen;
  - que no haya nada privado;
- `<Id>.svg`, `<Id>.png` y `<Id>-pantalla.png`;
- `LEEME.md`, como el de LC-00: qué es, fuentes, zonas, cómo se genera, verificación, decisiones y apartamientos.

**Mirás el PNG con Read** y corregís en la definición hasta que se lea bien. El rótulo dice: «LG-nn · borrador para la revisión de quien pidió · 2026-12-08».

Tu texto final tiene 3 líneas como máximo.

### 3.2 Revisor (uno por lámina)

Mirás el PNG de pantalla y recortes del de impresión, y corrés el verificador. Buscás:
- lo que falta o está mal frente al concepto del trazado;
- lo ilegible;
- lo privado;
- lo que afirma algo que no está en `ART`;
- si la pregunta que abre el recorrido se entiende en 30 segundos;
- si se ve de la misma familia que LC-00 y que su hermana.

Escribís `Revision.md` en la carpeta de la lámina, de 6.000 caracteres como máximo, con hasta 10 hallazgos: nivel P0–P3, evidencia (un recorte o la línea de la definición) y dirección de la corrección. Tu texto final tiene 3 líneas como máximo.

### 3.3 Aplicador (uno por lámina)

Aplicás o rechazás cada hallazgo, con motivo, en la definición, y en el generador si hace falta. Regenerás, renderizás y verificás. Sumás al `LEEME.md` un «Control de cambios»: 1.0 el compositor y 1.1 esta aplicación. Escribís `Aplicacion.md`, de 4.000 caracteres como máximo. Tu texto final tiene 3 líneas como máximo.

### 3.4 Actualizador de LC-00 (uno)

Llevás LC-00 de la 1.1 a la 2.1, siempre en `LC/` y con su método:
- **las cifras de la 2.1:** 91 unidades; la guía 1 con 37; la guía 6 con 9; la guía 7 con 8 unidades y su N13; los complementos con 6 y 5;
- **la ruta RL-6,** la extensión móvil de la PPS: guías 1 y 2, el complemento de entorno, el de mapas y la guía 7 (`ART` 2.1 §4.3);
- **el rótulo** «temario 2.1».

Regenerás, renderizás con la regla 5 y verificás. Sumás al `LEEME.md` la fila 2.0 del control de cambios. Escribís `LC/Actualizacion-2-1.md`, de 3.000 caracteres como máximo. Tu texto final tiene 3 líneas como máximo.
