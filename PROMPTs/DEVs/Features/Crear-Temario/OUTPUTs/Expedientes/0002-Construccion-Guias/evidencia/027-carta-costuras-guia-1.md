Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T08:10-03:00; cerrada a las 09:55, con la partición de la fase (la 1236 lleva lo de la carta 026 §2)
Quién: presidencia de la mesa

# Carta — las costuras de la guía 1 (fase 1234)

**Qué es.** La guía 1 ya está escrita: 37 capítulos, el anexo y H-1, en las fases 1144 a 1147, 1214 y 1215. Los aplicadores dejaron lo que no les tocaba:
- corridas pendientes, marcadas «pendiente de corrida» o SIN VERIFICAR en el texto;
- correcciones en `RG/`;
- remisiones entre capítulos.

La mesa del largo (1235) sumó lo que falta (carta 026 §2): eso lo hace la fase 1236, después de esta. **Esta fase corrige:** las corridas, `RG/`, las remisiones y el barrido.

- **La lista de trabajo** es `G1/Notas/Pendientes-Presidencia-G1.md` (`G1` = `BR/Guias/01-Arquitectura-NET-Clean/`), con una sección por fase.
- **Las reglas** son las de la carta 019 (§1, §2.2 y §5), la carta 021 §2.2 y la carta 026, que manda donde choquen.
- **La autorización de cómputo** es la de la carta 019 §2.2: todo `docker run` va con `Gestion/herramientas/infra-db/correr-con-turno.sh`, y un compose, con un solo turno.
- **Las imágenes:** `mcr.microsoft.com/dotnet/sdk:10.0.403`, `postgis/postgis:18-3.7` (volumen en `/var/lib/postgresql`), `mcr.microsoft.com/dotnet/aspnet:10.0.14`, `node:22-alpine` y `mcr.microsoft.com/playwright:v1.62.1-noble`. Esta última sólo para la corrida en navegador, con 2 CPU (INFRA). No se trae ninguna otra; si falta una, BLOQUEO.

## 1. Los grupos

Los capítulos se reparten en grupos de unos 300.000 caracteres como máximo, en el orden de la guía (§3 del despacho). Cada grupo pasa por dos roles en serie, para que dos roles no editen el mismo archivo a la vez. Los grupos corren en paralelo.

## 2. Los roles por grupo

1. **Ejecutor de corridas (con cómputo).** Hace, en los capítulos de su grupo, todo lo que la lista marca como corrida y como corrección en `RG/`:
   - corre lo pendiente, con turno;
   - si la salida confirma el texto, quita el SIN VERIFICAR o el «pendiente de corrida» y pone el tramo de salida;
   - si la salida lo contradice, corrige la afirmación y lo dice en sus notas;
   - corrige en `RG/` lo que la lista pide (`SALIDA.md`, comentarios, `README.md`), sin cambiar el código que el capítulo copia, salvo que la lista lo pida. Si lo cambia, actualiza la copia del capítulo en el mismo paso.

   Antes de su texto final corre `docker ps --filter name=guias-` y frena lo que haya levantado: al terminar no queda nada encendido.

   Escribe `G1/Notas/Costura.<grupo>.ejecutor.md`, de 3.500 caracteres como máximo, con una fila por pendiente: hecho, no hecho y por qué, o BLOQUEO.
2. **Revisor de costura (sin cómputo).** Primero corrige las remisiones entre capítulos que pide la lista (ids que no existen, preguntas que se mudaron, marcas de otra fase), con Edit y sólo en esas líneas. Después comprueba, contra la lista y la nota del ejecutor:
   - que cada pendiente de su grupo quedó hecho o con su motivo;
   - que en el texto no quedan marcas de otra fase («se construye en la ola 3», «pendiente de corrida» sin corrida, comentarios a la presidencia);
   - que el código copiado en el capítulo es igual al de `RG/` después de las correcciones del ejecutor;
   - que en `RG/` no hay nada de la bitácora (`grep`).

   Corrige lo que sea de forma. Escribe `G1/Notas/Costura.<grupo>.revision.md`, de 3.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

## 3. El barrido de la guía (un agente, sin cómputo, al final)

Sobre la guía entera:
- cada remisión por id (`[U-N…](#…)`, `T-N…`, `EJ-N…`) apunta a algo que existe;
- los cuatro documentos (`PL` §2) tienen su frontmatter y su índice común;
- la alarma de largo de la carta 026, línea 13, por sección, como lista para la 1236 y la cohesión;
- lo que va a la cohesión: la paráfrasis entre capítulos, las erratas a la 2.1.3 y las propuestas de G4.

Escribe `G1/Notas/Costura.barrido.md`, de 5.000 caracteres como máximo.

Cada rol termina con un texto de 3 líneas como máximo.
