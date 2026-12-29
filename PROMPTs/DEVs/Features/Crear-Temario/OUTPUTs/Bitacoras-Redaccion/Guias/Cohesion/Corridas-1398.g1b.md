# Corridas 1398 · grupo g1b (guía 1: G1-C3, C4, C5 y D5)

| Punto | Estado | rc y línea de salida |
| --- | --- | --- |
| G1-C3 | hecho | SDK, turno 1540, rc 0: 109 en verde; falla provocada (`#fff4c2` en la hoja del aviso) rc 1, «AvisoDeReconexion.razor.css:17: background: #fff4c2;». Navegador, turno 1551, rc 0: «OK al volver al mismo circuito el aviso se oculta y el menú sigue respondiendo» (30 OK, 0 FALLA) |
| G1-C4 | hecho | turno 1551: «OK 992 px: el menú lateral sigue anclado» (`botonDelCajon` none a 1280 y 992, flex a 991) |
| G1-C5 | hecho | turno 1554, rc 1 (abrió el POST); un reintento, turno 1560, rc 0: «OK con token, la página manda Authorization: Bearer <el token pegado> y la API responde 200» |
| D5 | hecho sin cambio | `Requisitos.cs` ya trae el comentario corregido (`aa7a889`); el bloque de U-N4.7 (L645-L754) es igual a `RG/` (diff vacío). H-1 no copia `Requisitos.cs` (grep `Requisitos\|DelPuntero` en H-1.md: 0). No cambió código: no se corrió |

**RG/ cambiado** (`Ejemplos/01-Clean/`):
- EJ-N4.19: `Components/App.razor`; `Components/Layout/ReconnectModal.razor{,.js,.css}` borrados; `Components/Layout/AvisoDeReconexion.razor{,.js,.css}` nuevos; `wwwroot/css/panel.css` (L44 a L53); `tests/…Panel.Tests/HojaTests.cs`; `capturas/navegador.mjs` (bloque 9, `EJEMPLOS`); `capturas/n4.19-8` a `-11` y `navegador-2.txt` nuevos; `README.md`; `SALIDA.md` (sección «Corrida del 2026-12-10»).
- EJ-N3.6: `SALIDA.md` (L64 y sección nueva); `capturas/` nueva (`preparar.sh`, `scalar.sh`, `scalar.mjs`, `scalar.txt`, 4 PNG).

**Capítulos cambiados:** U-N4.9 (bloque `App.razor`, bloque `HojaTests.cs`, L231 y L1135); U-N3.2 (L1411 y L1644).

**Para la presidencia:**
1. U-N4.9 dice todavía lo de antes en prosa que no es de mi fila: L23 (apertura: «un defecto: el botón del cajón se ve…»), L111 («`ReconnectModal.razor` … de la plantilla, sin cambios»), L809 («Es un defecto del ejemplo») y L1502 («salvo … `ReconnectModal.razor.css`»). Para el aplicador de la guía 1 en el cierre.
2. El build de EJ-N4.19 da ahora 2 avisos `NU1903` (`Microsoft.Extensions.Validation` 10.0.13), como D25; U-N4.9 dice «0 avisos» (corrida del 9/12).
3. El aviso del cascarón muestra los textos con `display: inline` y el contador se pinta «en 0 segundos» (captura n4.19-11). EJ-N4.4 sigue con `inline-flex` y «en0segundos»: el mismo cambio iría a EJ-N4.4 y U-N4.1 (no es de mi lista).
4. Scalar sin token manda `Authorization: Bearer` (la palabra sola) y la API responde 401: lo dicen la SALIDA y U-N3.2 L1644; T-N3.2.2 podría usarlo si el aplicador lo ve útil.
5. No medidos: el tema oscuro del aviso y sus estados `fallo`, `pausada` y `fallo-al-retomar`; el alta desde Scalar.

**Contenedores:** `guias-1398-g1b-sdk19`, `-nav19`, `-pg`, `-sdk36` y `-nav36`, todos `--rm`; la base, parada por el guion. Ningún volumen, red ni imagen propia.

`docker ps --filter name=guias-` al terminar: guias-id1-cero-integracion-run-2f7bda6081a0 guias-id1-cero-panel-1 guias-id1-cero-api-1 guias-id1-cero-db-1 (ninguno de g1b)
