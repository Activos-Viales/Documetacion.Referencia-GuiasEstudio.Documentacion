# Costura G8 · Ejecutor (fase 1234; U-N3.3, U-N3.4)

2026-12-09. Carta 027 §2.1, despacho 1234. Turnos: 1160 (base), 1162 (API y panel), 1163 (navegador), 1175 (subcadena), 1180 (sln). Nada encendido al cerrar.

| Pendiente | Estado |
| --- | --- |
| Reenvío de la cookie desde el circuito (decisión 1214) | **Hecho.** Página interactiva de prueba (sólo en una copia) y Chromium: con WebSocket, 200 `admin`, pero es la cookie que había al abrir el circuito (las cookies borradas en el navegador siguen dando 200); sin WebSocket, `HttpContext` null, **401**. La subcadena no llama a la API desde el circuito (ningún `.razor` con `@rendermode` usa el cliente): la forma queda; se corrige el comentario de `ReenvioDeLaSesion` en EJ-N3.9, 3.11, 3.12, 3.14, 3.15 y 4.12, y U-N3.3 (patrón, «Lo que no se midió» → medido, antipatrón, fuente *IHttpContextAccessor/HttpContext in Blazor*). `SALIDA.md` de EJ-N3.9, paso 8 |
| U-N3.3 H2, `Secure` | **Hecho.** Con el panel en HTTPS la cookie llegaba sin `Secure` (medido). El panel se lo suma si el pedido es HTTPS (`EndpointsDeSesion.cs`, en los seis). Paso 9: por HTTPS `…; httponly; secure`; por HTTP, igual que 7.4. U-N3.3: parte 2, E4, criterios y anexo. Proxy que termina TLS: SIN VERIFICAR |
| U-N3.3 H3, `WWW-Authenticate` | **Medido, no cambiado.** El 401 sigue sin el encabezado; el texto ya lo declara desvío. Sumarlo a EJ-N3.11 agrega: es decisión de la presidencia |
| U-N3.3 H1 y H6, comentarios de `Program.cs` | **Hecho** en los seis `Program.cs` de la API (claves según el entorno, con cita de *default-settings*; `SameSite`: «sólo al navegar con GET»). Copiados a U-N3.3 y U-N3.4 |
| U-N3.4, etiqueta de la prueba | **Hecho.** `"(por defecto)"` en `SeguroPorDefectoTests` de 3.11, 3.12, 3.15 y 4.12; U-N3.4 L861 y L883. No sale en las `SALIDA.md`: ningún endpoint lleva `[Authorize]` sin política |
| U-N3.4, EJ-N1.22 en el catálogo | **Hecho.** `dotnet sln add` (compila, 0 errores) y una fila en `Ejemplos/README.md`. Otro grupo sumó EJ-N1.14 al mismo `.sln` a la vez: el commit los lleva juntos |

**Corrida de la subcadena (turno 1175), con base:** compilan sin avisos y pasan todas: EJ-N3.9 171, 3.11 191, 3.12 197, 3.14 173, 3.15 197, 4.12 210.

**Código copiado = `RG/`** (script): `ReenvioDeLaSesion.cs`, `EndpointsDeSesion.cs` y `Program.cs` de la API en U-N3.3; `Program.cs` y `SeguroPorDefectoTests.cs` en U-N3.4.

**No es de este rol:** «por omisión» en U-N3.2 (G6) y U-N3.3 (revisor); `<rev>` y el digest de PostGIS (G5 y el commit); EJ-N3.7 «Ext pendiente» en U-N3.7 (G9). U-N4.5 copia el `Program.cs` del panel, que no cambió.

**Imágenes:** `sdk:10.0.403`, `postgis/postgis:18-3.7`, `playwright:v1.62.1-noble` (2 CPU, `--pull=never`), manejada con el núcleo de `Microsoft.Playwright` 1.62.0 de la raíz.

**R5:** «Blazor IHttpContextAccessor interactive rendering avoid» → *IHttpContextAccessor/HttpContext in ASP.NET Core Blazor apps*.
