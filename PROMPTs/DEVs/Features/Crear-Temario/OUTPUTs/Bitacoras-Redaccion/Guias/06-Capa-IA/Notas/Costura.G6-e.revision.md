# Costura G6-e · revisión (fase 1328, U-N12.9, 2026-12-09, 21:xx)

Contra `Pendientes-Presidencia-G6.md` («Para la 1328», U-N12.9 y «Las corridas con modelo»), `U-N12.9.aplicacion.md` y `Costura.G6-e.ejecutor.md`. Sin contenedores.

**Veredicto: CONFORME**, con el H1 en BLOQUEO (turno 1473) y dos puntos para la presidencia.

| Control | Resultado |
| --- | --- |
| Pendientes | H9 hecho en `RG/` (diff contra HEAD): README L12, L22, fila del csproj y de la corrida con modelo; SALIDA «Salida» y «Qué mirar». El README nombra el modo `modelo`. La cita de .3 (L2169) dice «Qué mirar», y su contenido (800 contra 100) está en esa sección. H1 y la observación del `@ref`: BLOQUEO con turno; `src/` sin cambios contra HEAD (la reversión es real), y las tres filas de la tabla de foco siguen SIN VERIFICAR con su motivo. |
| `corrida/sdk.sh` | Las dos `copiar` son iguales a `sdk-modelo.sh` L13-L14; D compila con esa referencia (0 avisos, 18 pruebas). Las citas «líneas 36 a 41» y «44 a 48» coinciden con el archivo. Corregí la forma: la cabecera del guion (L4) nombraba sólo EJ-N4.20, y el «Dónde» de `SALIDA.md` atribuía las dos copias a la corrida A de las 18:53, que no las hizo. Ahora dice que A es anterior, que el guion actual no se volvió a correr y que la compilación con la referencia está en D. Cambia una sola línea y no se corre ninguna. |
| Código del capítulo = `RG/` | 33 de 33 bloques con ruta iguales (script, antes y después de mis dos cambios). |
| Marcas de otra fase | Ningún «A CONSTRUIR», «pendiente de corrida» ni comentario a la presidencia. Los `<!-- etapa 6 -->` son trazas para la cohesión. |
| Remisiones dentro de la pieza | Las 19 anclas `#u-n12-…`/`#t-n12-…` existen. La lista no pedía corregir ninguna. «Lo que sirve a quien escribe» de EJ-N12.26 no se cita en ninguna otra guía. |
| Bitácora en `RG/` | En EJ-N12.26 no aparecen fase, presidencia, mesa, hallazgo, H-n, carta, despacho, etapa 6, hosts ni `<!--` (el `grep` sólo encuentra «Borrador, sin verificar» y etiquetas `h1`/`h2`, que son del ejemplo). |
| Nada encendido | `docker ps --filter name=guias-g6e`: vacío. |

**Para la presidencia.**
1. **H3 y la revisión en «Dónde».** La decisión 3 da `5550b64`, pero ahí `sdk.sh` tiene dos líneas menos: las citas 36 a 41 y 44 a 48 sólo valen con el commit de la 1328. Ese es el hash que va en «Dónde» (apertura, L33) y en las Fuentes que citan EJ-N12.26. Pasa lo mismo que con el H8 de la G6-d.
2. **H1, para volver a correr.** Hace falta un turno con el demonio de i9dev creando contenedores (INFRA). En ese mismo turno conviene correr `sdk.sh` tal como quedó y reemplazar A, o dejar la aclaración del «Dónde». El arreglo está sólo en el scratchpad del ejecutor (`g6e-1328/foco.patch`), que se puede borrar. Conviene guardarlo antes en un lugar que dure.

**Para el barrido.** T-N12.9.1, .2, .3 y .5 siguen arriba de 30.000.
