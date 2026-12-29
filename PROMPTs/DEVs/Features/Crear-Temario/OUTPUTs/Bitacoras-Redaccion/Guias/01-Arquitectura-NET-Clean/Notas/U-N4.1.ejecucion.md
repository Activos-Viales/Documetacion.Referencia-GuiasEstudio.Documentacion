# U-N4.1 · Ejecución (1146, cap. 27)

Imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, sin base. Del host: `docker version` (29.10.1) y `docker compose version` (5.8.1). Cuatro turnos, ~2 min de cómputo.

| Ejemplo | Estado | Carpeta (`RG/Ejemplos/01-Clean/`) | Turno | Resultado |
| --- | --- | --- | --- | --- |
| EJ-N4.1 | E\* → construido | `EJ-N4.1-Pagina-Interactive-Server/` | 973 | build 0/0; 4 pruebas bUnit; `/tramos` con 1 marca de circuito y `/` con 0; falla 1 (sin `@rendermode`): 0 marcas; falla 2 (sin `AddInteractiveServerRenderMode`): 500 con el mensaje de los endpoints |
| EJ-N4.2 | E\* → construido | `EJ-N4.2-Modo-Para-Toda-La-App/` | 983 | modo en `Routes` y `HeadOutlet`: 2 marcas por página; falla 1 (`Routes` sin modo): 1; falla 2 (la página lo repite): 200, sin error; falla 3 (sin `AddInteractiveServerComponents`): 500, «Unable to find a provider for the render mode» |
| EJ-N4.4 | E\* → construido | `EJ-N4.4-Aviso-De-Reconexion/` | 1006 (986: corrida reemplazada) | aviso en el HTML, oculto, con el id del framework; módulo JS servido (200); ningún C# lo llama |

Cada carpeta: `README.md` (origen Lab-E2E.WebBlazor, público, `1f02f40`; sus archivos son iguales en el clon local `59399ba`), `src/`, `tests/` y `SALIDA.md`.

**Base de la cadena.** Los tres parten de una copia de `Panel` y `Contracts` de EJ-N3.16 (el paso anterior al cap. 27) (sus carpetas, intactas). EJ-N4.2 es copia de EJ-N4.1, y EJ-N4.4, de EJ-N4.2. Tramos en memoria (`TramosEnMemoria`, Scoped), con `TramoResponse`.

**Decisiones técnicas que se avisan:**
1. El circuito no se ve sin navegador. Se midió lo que el servidor manda: la marca `<!--Blazor:{"type":"server"…` y `POST /_blazor/negotiate`. Las pruebas bUnit muestran que un clic cambia el dato y se vuelve a pintar, sin circuito.
2. Un componente sin ruta (`FilaDeTramo`, parámetro y `EventCallback<Guid>`) cubre T-N4.1.2 dentro de EJ-N4.1.
3. EJ-N4.4 no lleva el sistema de diseño de su origen: los colores van en su CSS aislado. Se quitó el `ReconnectModal` de la plantilla.
4. Tras la corrida de EJ-N4.1 cambió sólo un comentario de `ListaDeTramos.razor` (sacó «los botones no hacen nada», no medido).
5. No sumé los proyectos a `Ejemplos.sln`, para no chocar con los ejecutores de la misma fase: queda para la presidencia.

**Pendiente de corrida (presidencia):**
- BLOQUEO parcial: no hay imagen con navegador autorizada. Falta capturar el clic con el circuito abierto, la navegación (EJ-N4.2) y el aviso al cortar el circuito y al volver (EJ-N4.4). Ninguna SALIDA lo predice.
- EJ-N4.4, paso 5 (corregido en la 1234): `blazor.web.js` (200645 bytes, 200) sí trae el id, el evento y los siete estados; la captura ya lo mostraba. Ver la SALIDA nueva.

**Para la escritura:** las fallas de página, `Routes` y `Program.cs` traen sus mensajes literales en las SALIDA. Repetir el mismo modo no rompe nada; con otro modo, sin probar.
