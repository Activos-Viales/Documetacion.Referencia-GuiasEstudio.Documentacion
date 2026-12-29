Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T00:04-03:00
Quién: presidencia de la mesa

# Carta — la versión 2.1.2 del temario: el mapa de la app pasa a Leaflet

**Qué es.** UICascaron respondió la U-4 de la consulta 44 (bitácora, 8/12 21:42; `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Insumos-UICascaron.md`, L55 y L56). El mapa de la app va **en el contenido, con Leaflet en JavaScript dentro del Blazor WebAssembly, por bundle JS**, y no como una capacidad nativa con Mapsui. Esa respuesta resuelve K-N13.3.

Es una 2.1.2: **corrige y asienta, no rediseña.** Va antes de que se escriba N9, en la fase 1150.

Las rutas, abreviaturas y reglas comunes son las de la carta 016, §1 a §3. Además, `LG-MAP/` = `CT/OUTPUTs/Laminas/LG-MAP-Mapas-Y-GIS/` y `LG-07/` = `CT/OUTPUTs/Laminas/LG-07-Aplicaciones-Moviles-UICascaron/`.

## 1. Lo que se aplica

- **En `ART`:**
  - T-N9.5.2 deja de ser «Mapsui y el descarte de ArcGIS» (L1375) y pasa a tratar el mapa en el contenido con Leaflet: por qué, su licencia, cómo funciona sin conexión y por qué se descarta ArcGIS. La pregunta guía se reescribe para esa elección.
  - La fila de U-N9.5 (L1350) y toda otra mención de Mapsui o de K-N13.3 (por ejemplo, L1291) quedan coherentes con eso.
  - Lo que sigue abierto se conserva como pregunta, con su dueño: si las teselas sin conexión viajan por el canal OTA o por el servidor del producto.
  - La versión pasa a 2.1.2, con una fila en el control de cambios.
- **En los trazados:**
  - `TR-C-MAP`, en las secciones y los ejemplos de U-N9.5;
  - `TR-G7`, si nombra el mapa del campo;
  - cada uno con una fila en su control de cambios.
- **En las láminas:**
  - LG-MAP, editando su definición, regenerándola con `Generadores/lgmap.py`, verificándola con `verificar_lgmap.py` y rindiendo el PNG como dice su `LEEME.md`, con `timeout 60 taskset -c 23 inkscape …`;
  - LG-07, sólo si nombra Mapsui o un mapa nativo.
- **La fuente de cada cambio** es Leaflet, en su sitio oficial: versión vigente y licencia, con la fecha de consulta. Nada se predice.

Lo que no toca la errata no se cambia.

## 2. Los roles

### 2.1 Aplicador (un agente)

Aplica §1 con Edit. Antes de editar, busca «Mapsui» y «K-N13.3» con `grep` en `ART`, en los nueve trazados y en las definiciones de las láminas.

Escribe `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-2.md`, de 3.000 caracteres como máximo, con cada cambio, su ancla antes y después y la fuente. Su texto final tiene 3 líneas como máximo.

### 2.2 Verificador (un agente)

Vuelve a buscar con `grep` y lee cada cambio contra §1 y contra la fuente. Mira además que:
- los recuentos de `ART` no cambien: 91 unidades, 313 temas y 196 ejemplos;
- las láminas tocadas pasen su verificador.

Escribe `Integracion-21/Verificacion-2-1-2.md`, de 2.500 caracteres como máximo, con un veredicto: CONFORME u OBSERVADA, con lo que falta. Su texto final tiene 3 líneas como máximo.

## 3. Después (presidencia)

La presidencia:
- mide la fase con `asentar-agentes`;
- guarda la copia `Integracion-21/ART-2.1.2.copia.md`;
- registra la fase en la bitácora;
- le avisa a quien pidió en una línea, porque la LG-MAP que está mirando cambia ese rótulo.
