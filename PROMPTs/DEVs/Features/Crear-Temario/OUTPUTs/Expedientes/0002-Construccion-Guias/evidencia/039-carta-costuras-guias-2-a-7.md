Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T13:4x-03:00
Quién: presidencia de la mesa

# Carta — las costuras de las guías 2 a 7, Entorno y Mapas (fase 1328)

**Qué es.** Lo mismo que hicieron la 1234 y la 1324 con la guía 1 (carta 027), ahora con las demás piezas. Las piezas son:
- guía 2 (1149 y 1221);
- guía 3 (1151);
- guía 4 (1152 y 1220);
- guía 5 (1153);
- guía 6 (1154, sobre la 1219);
- guía 7, parte 1 (1155);
- Entorno (1143, 1148 y 1150);
- Mapas (1150).

Los aplicadores dejaron lo que no les tocaba:
- corridas pendientes, marcadas «pendiente de corrida» o SIN VERIFICAR en el texto;
- correcciones en `RG/`, como sincronizar comentarios, `SALIDA.md` y `README.md` con el capítulo;
- remisiones entre capítulos.

**Esta fase corrige y no agrega.** No escribe temas, secciones ni ejemplos nuevos. La forma, el largo y las remisiones entre guías son de la cohesión (1163), que viene después.

- **La lista de trabajo** de cada pieza es su `BR/Guias/<pieza>/Notas/Pendientes-Presidencia-*.md`: las secciones «Para la 1328» y todo lo marcado «pendiente de corrida». Suma los «pendiente de corrida» de las `Notas/*.aplicacion.md` de la pieza que el archivo de pendientes no recoja.
- **El despacho** trae los grupos, medidos al lanzar, y lo que no puede faltar en cada uno.
- **Las reglas:** carta 019 §1, §2.2, §5, §6 (las ausencias), §7 (el turno en cola) y **§8 (todo contenedor con turno, también la sonda de un segundo)**, y la carta 026, que manda donde choquen.
- **La autorización de cómputo** es la de la carta 019 §2.2. Todo contenedor va con `Gestion/herramientas/infra-db/correr-con-turno.sh`, y un compose, con un solo turno (`pedir_turno_perfil` y `cerrar_turno`).
- **Las imágenes**, todas en i9dev:
  - `mcr.microsoft.com/dotnet/sdk:10.0.403` y `mcr.microsoft.com/dotnet/aspnet:10.0.14`;
  - `postgis/postgis:18-3.7` (volumen en `/var/lib/postgresql`);
  - `node:22-alpine`, por el digest de EJ-N4.21;
  - `mcr.microsoft.com/playwright:v1.62.1-noble` (2 CPU);
  - `qgis/qgis:3.44.16-noble`, por su digest;
  - `python:3.13.18-slim`, para Spec Kit.

  No se trae ninguna otra. **No hay modelos:** la 1154 borró `guias-ia-modelos` al cerrar, así que lo que pida una corrida con modelo queda SIN VERIFICAR y se lista. Ninguna clave se lee.

## 1. Los grupos

Cada pieza se reparte en grupos de unos 300.000 caracteres como máximo, en el orden de su trazado. Cada grupo pasa por dos roles en serie, para que dos roles no editen el mismo archivo a la vez, y los grupos corren en paralelo.

**Conflictos de carpeta:** un grupo toca sólo los ejemplos de sus capítulos. Si necesita cambiar el ejemplo de otro grupo o de otra pieza, lo anota y no lo toca. Lo que está en `RG/Integracion/` lo toca sólo el grupo «Integración», si el despacho lo trae: por ejemplo, el enlace de B con `id1-i3` a `id1-i5` (despacho de la 1158, decisión 7).

## 2. Los roles por grupo

1. **Ejecutor de corridas (con cómputo).** Hace, en los capítulos de su grupo, todo lo que la lista marca como corrida y como corrección en `RG/`:
   - corre lo pendiente, con turno;
   - si la salida confirma el texto, quita el SIN VERIFICAR o el «pendiente de corrida» y pega el tramo de salida;
   - si la salida lo contradice, corrige la afirmación y lo dice en sus notas;
   - corrige en `RG/` lo que pide la lista, sin cambiar el código que el capítulo copia, salvo que la lista lo pida. Si lo cambia, actualiza en el mismo paso la copia del capítulo;
   - lo que no pudo correr queda SIN VERIFICAR, con su motivo, o en BLOQUEO, con el número de turno.

   Antes de su texto final corre `docker ps --filter name=guias-` y frena lo que levantó: al terminar no queda nada encendido.

   Escribe `BR/Guias/<pieza>/Notas/Costura.<grupo>.ejecutor.md`, de 3.500 caracteres como máximo, con una fila por pendiente: hecho, no hecho y por qué, o BLOQUEO.
2. **Revisor de costura (sin cómputo).** Primero corrige, con Edit y sólo en esas líneas, las remisiones entre capítulos de la misma pieza que pide la lista: ids que no existen, preguntas que se mudaron, marcas de otra fase. Después comprueba, contra la lista y la nota del ejecutor:
   - que cada pendiente de su grupo quedó hecho o con su motivo;
   - que en el texto no quedan marcas de otra fase («A CONSTRUIR (11xx)» ya construido, «pendiente de corrida» sin corrida, comentarios a la presidencia);
   - que el código copiado en el capítulo es igual al de `RG/` después de las correcciones;
   - que en `RG/` no hay nada de la bitácora (`grep`).

   Corrige lo que es de forma. Escribe `BR/Guias/<pieza>/Notas/Costura.<grupo>.revision.md`, de 3.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

## 3. El barrido de cada pieza (un agente por pieza, sin cómputo, al final)

Sobre la pieza entera:
- cada remisión por id (`[U-N…](#…)`, `T-N…`, `EJ-N…`) apunta a algo que existe en la pieza o en otra pieza escrita;
- `00-Frontmatter.md` existe y sus `traces` coinciden con lo escrito;
- la alarma de largo de la carta 026, línea 13: las secciones de más de 30.000, como lista para la cohesión;
- lo que va a la cohesión: la paráfrasis entre capítulos, las erratas a la 2.1.3 y las propuestas de G4.

Escribe `BR/Guias/<pieza>/Notas/Costura.barrido.md`, de 5.000 caracteres como máximo. **Lo que pide una corrida y no se hizo** va además a `BR/Guias/Cohesion/Corridas-Pendientes.md` (carta 037, decisión 1), sumando sólo las filas de su pieza.

Los commits los hace la presidencia al cerrar: rama local `construccion/escritura`, sin push y bajo la traba (`flock` sobre `RG/.git/guias-commit.lock`).

Cada rol termina con un texto de 3 líneas como máximo.

**El emulador (INFRA, 9/12 15:4x).** Si algún grupo lo necesita, el turno kvm se pide con 3 CPU y 7 GB, porque es lo que fija `crear-emu-hpdev.sh`. El §7 de EJ-N13.7 no lo necesita: se arma con lo registrado (`Pendientes-Presidencia-G7.md`).
