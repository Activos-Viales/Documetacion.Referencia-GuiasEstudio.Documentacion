Método: revisor de costura (carta 039 §2.2; despacho 1328, grupo INT), fase 1328, sin cómputo
Fecha-hora: 2026-12-09T21:4x-03:00
Quién: revisor del grupo INT

# Costura INT · revisión

**Veredicto: OBSERVADA.** La forma está bien y los tres pendientes tienen su motivo, pero ninguno corrió: el ejecutor quedó en BLOQUEO porque el motor de Docker de i9dev no crea contenedores (turnos 1468, 1474 y 1475, cancelados). No corregí nada: la lista no pide remisiones para este grupo, y lo que encontré no es de forma.

| Comprobación | Resultado |
| --- | --- |
| Pendientes (`Pendientes-Presidencia-ID.md`, «Para la 1328», más los P1 y P3 de `ID-1.aplicacion.md`, que son los mismos) | Los 3 tienen su estado en la nota del ejecutor. `id1-i1`: `build --no-cache` rc 0; `up` y `probar.sh`, en BLOQUEO. PdC-4 y EJ-N4.12: cambiados y SIN VERIFICAR, sin compilar |
| Marcas de otra fase | No hay «A CONSTRUIR», comentarios a la presidencia ni «pendiente de corrida» en los archivos que tocó el grupo. Los SIN VERIFICAR nuevos (README de PdC-4, L3; README de EJ-N4.12, L17) dicen el motivo |
| Copia en los capítulos | No hay diferencias. U-N4.5 no copia `EndpointsDeSesion.cs` ni `Ingreso.razor`; U-N3.3 copia los de EJ-N3.9, que no se tocaron. Ningún capítulo copia los archivos de PdC-4 |
| La bitácora en `RG/` | El `grep` (bitácora, despacho, fases, presidencia) en PdC-4 y EJ-N4.12 no da nada |
| Base de PdC-4 | `git diff id1-i2 -- EJ-N4.20` sale vacío: el árbol actual es la etiqueta. Los ensamblados `Tramos.Contracts` y `Componentes` y la clase `Tramos.Application.Capa` existen; las categorías `Base` (7) y `Api` (1) también |
| Encendido | `docker ps -a --filter name=guias-1328` da 0. Quedan el volumen `guias-1328-i1_datos` y las imágenes `tramos-*:1328-i1`, como dice el ejecutor |

**Para la presidencia**
1. **No commitear PdC-4 ni EJ-N4.12 sin su corrida.** Reintentar con los guiones de la nota del ejecutor, cuando INFRA dé el motor por bueno. Después, borrar el volumen y las imágenes de la 1328.
2. **PdC-4 va más allá de la lista.** Se pidió ajustar el filtro; además se agregó el paso 5, con un proyecto `Utiles` sin el prefijo, y el filtro `Category!=Base&Category!=Api`. La carta dice «corrige y no agrega». El paso 5 se justifica por R2 (sin él no se ve que el filtro nuevo sirve), pero decide la presidencia si queda. Por la misma regla, el paso 1 ya no corre todas las pruebas de cada capa, y el README tiene que decirlo cuando se reescriba tras la corrida.
3. **EJ-N4.12 (P3, leído):** el `catch` sólo atrapa `HttpRequestException`. Si la API acepta la conexión y no responde, el `HttpClient` corta por tiempo con `TaskCanceledException` y vuelve el 500. Para «la API detenida» alcanza.
4. **Cuando EJ-N4.12 corra:** U-N4.5 (L26 y L99) cita la revisión `aa7a889`, y hay que actualizarla. El README de PdC-2 (L42) y su `SALIDA` §3 quedan viejos. La misma falla está en EJ-N3.9 y EJ-N3.11, que U-N3.3 copia (L870 y siguientes): va a la 1163.
