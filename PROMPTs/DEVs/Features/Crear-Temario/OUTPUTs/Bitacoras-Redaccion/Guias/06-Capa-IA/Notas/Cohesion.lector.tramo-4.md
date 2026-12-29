# Cohesión · lector · 06-Capa-IA, tramo 4 de 5 (U-N12.5, U-N12.6)

Fase 1163 · 2026-12-10. Leído: `TR` §1-§2, `PLAN` §4.2, `Aplicacion-Cruces.md`, `Pendientes-Presidencia-G6.md`; la prosa entera de los dos capítulos; el código por título, con `grep` de cada identificador que nombra el texto (todos existen).

| Tipo | Archivo:L | Cita | Propuesta |
| --- | --- | --- | --- |
| VOC | U-N12.5:L145, L1190, L1224 | «la consola del panel no escribe; abre el alta del panel» | Choca con U-N12.2:L434 (I-07, «el alta de bacheos todavía no está»), U-N12.6:L79, L591, L949 y U-N12.9:L2675 (la consola abre el alta de tramos). Una línea: EJ-N12.22 es una API aparte; en el panel no hay alta de bacheos |
| VOC | U-N12.6:L10 | «que el asistente todavía no hace» | Tras U-N12.5, donde sí anota: «el asistente del panel» |
| PAR | U-N12.5, T-N12.5.2 (63.960) y T-N12.5.3 (54.480) | 73.583 de 130.191 son código | Faltan en la lista de más de 30.000. De apoyo, remitir a `RG/` por ruta (carta 026 §3, l. 3): `BacheosEnMemoria.cs` (L475), `Dobles.cs` (L923), `EsquemaDeEjemplo.cs` (L540). `AsistenteApiTests.cs` (L1558, 8.188), al crítico: de él sale la salida de la falla 1 (l. 1) |
| PAR | U-N12.6, T-N12.6.3 (34.741), T-N12.6.4 (30.916) | — | `Texto.cs` (L1077), apoyo: remitir |
| PAR | U-N12.6:L22-L24; U-N12.5:L101 | «en adelante, AIL»; «Los estados de los ejemplos» | AIL se define en U-N12.1, .4, .5, .6 y .8; los estados, en .2, .6, .8 y .9. Una vez, en la apertura, con Er |
| VOC | U-N12.6:L10, L567 | «responsable de producto, un rol […] que el marco no define»; «el PO firma» | El marco lo define (`MR`:L129, «el Product Owner tiene un análogo parcial en los tutores»): usar Product Owner |
| VOC | U-N12.5 / U-N12.6 | `AIL` / **AIL** | Un solo formato |
| NE | U-N12.5:L1190 | «(`LE/` `docs/adr/0005-agencia.md`, L12)» | `LE/` no se define (`grep '`LE' 06-Capa-IA/*.md`: sólo aquí). «Lab-E2E.WebBlazor, `1f02f40`» |
| NE | U-N12.5:L1065 | «sonda de aprobación (R-D9)» | Id de `AIL` sin explicar |
| NE | U-N12.6:L27, L220 | «atado a la batería por su huella» | «Huella» se define en L567: adelantarla |
| NE | U-N12.5:L1010 | «las 18 respuestas» | Contra «catorce situaciones» (L25): son 18 órdenes en 14 |
| REM | U-N12.5:L101 | `<!-- etapa 6: … la errata elige el dueño de MCP en .NET -->` | `ERR` no tiene la fila (`grep -i MCP`: sólo L152). U-N11.3:L768 ya lo enseña con EJ-N12.13: ya no aplica; al crítico |
| REM | los dos | 39 + 23 ids en `](#…)` | `grep -rln 'id="<id>"'` en `BR/Guias/` y `BR/01-Marco-De-Referencia/`: faltan 0. 9 rutas de `Ejemplos/`: existen en `RG/` |
| PEND | Pendientes G6, «Para la 1163» | más de 30.000 | T-N12.6.3 y .4: vigente; sumar T-N12.5.2 y .3. «La decisión 1»: no es de este tramo |
| PEND | Pendientes G6, «Para la 1328», U-N12.5 H1 y U-N12.6 H3 | — | Hecho: las `SALIDA.md` de EJ-N12.10 y EJ-N12.15 están en `RG/` |

V1 y V2 (despacho §4), fuera de comentarios: 0. Ningún capítulo da por verde ID-1 en I5: nada para la 1397.

## Los tres más graves

1. **El alta de bacheos:** U-N12.5 la da por existente en el panel, y U-N12.2, U-N12.6 y U-N12.9 dicen que no existe.
2. **T-N12.5.2 y T-N12.5.3** pasan los 50.000 y no figuran en la lista: los archivos de apoyo pueden remitir a `RG/`.
3. **«El marco no define»** al Product Owner, y sí lo define: un rol con dos nombres.
