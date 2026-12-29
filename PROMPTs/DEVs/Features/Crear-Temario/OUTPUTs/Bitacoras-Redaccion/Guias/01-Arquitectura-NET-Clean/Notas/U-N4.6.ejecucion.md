Método: ejecutor del capítulo (carta 019 §2.2), fase 1146
Fecha-hora: 2026-12-09T06:55-03:00
Quién: ejecutor de U-N4.6

# U-N4.6 · Ejecución

| Ejemplo | Tema | Estado | Dónde | Salida y turno |
| --- | --- | --- | --- | --- |
| EJ-N4.18 | T-N4.6.1 | E\*: construido sobre el panel del esqueleto y corrido | `RG/Ejemplos/01-Clean/EJ-N4.18-Modulo-JS-Aislado/` | `SALIDA.md`; turno 994 (06:27–06:48, terminado, salida 0); `sdk:10.0.403`, SDK 10.0.403 |
| (existente que se cita) | T-N4.6.1 | E, sin corrida | `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor` | `LD@19fa5b9` = `origin/main` = HEAD remoto; último cambio del archivo `95a96df`, 2026-11-27. L2, L59, L76; `DisposeAsync` es L199-L208 (DET dice L199-L205) |

Cómputo: 21 min. Sin volúmenes.

## Lo que la escritura tiene que saber

- **Forma:** Panel → Contracts, copia de EJ-N1.11. Suma `wwwroot/js/ultimo-tramo.js` (`leer`, `guardar`, `olvidar` sobre `localStorage`, clave `tramos.ultimo`) y `Pages/UltimoTramo.razor` (`/ultimo-tramo`): import en `OnAfterRenderAsync(primeraVez)`, `IJSObjectReference? modulo`, `DisposeAsync` con `catch (JSDisconnectedException)`. Uso ILUSTRATIVO.
- **Pruebas (4, verdes):** bUnit con un doble de `IJSRuntime` que anota: `import(./js/ultimo-tramo.js)` → `modulo.leer(tramos.ultimo)`, una sola vez aunque se repinte; `modulo.guardar(...)`; `modulo.dispose` al descartar; circuito cerrado: `dispose → JSDisconnectedException`, atrapada.
- **Prerender (curl):** 200, «Cargando…» y botones deshabilitados. Ojo: el HTML **sí nombra** el módulo, en el `importmap` que arma `MapStaticAssets` con todos los `.js` (`ultimo-tramo.zn5iyrx0gt.js`); no lo carga ningún `<script>`.
- **Falla provocada:** import en `OnInitializedAsync` → 500 y `System.InvalidOperationException: JavaScript interop calls cannot be issued at this time. This is because the component is being statically rendered. When prerendering is enabled, JavaScript interop calls can only be performed during the OnAfterRenderAsync lifecycle method.` (`UltimoTramo.razor:line 32`).
- **BLOQUEO:** captura en navegador (Red, `localStorage`, recarga): no hay imagen permitida con navegador. SIN VERIFICAR (`SALIDA.md` §5), pendiente de corrida.

## Decisiones técnicas (se avisan)

1. Nombre de carpeta propio: TR §3 no fija uno para EJ-N4.18.
2. E\* construido sobre el panel de la cadena (despacho); la demo de tus se cita por revisión.
3. Doble propio de `IJSRuntime`, no el de bUnit: anota la liberación.
4. Sin `DotNetObjectReference`: sólo C# → JS (lo de vuelta es de U-N4.10).
5. No se sumó a `Ejemplos.sln`: lo decide la presidencia.

## Desvíos

- `kill -INT` no paró el panel (un trabajo en segundo plano de bash no interactivo ignora SIGINT): lo paré con `docker exec … kill -TERM` en mi contenedor; ~19 min del turno se fueron en eso.
- Leí del host más que `docker version`: `docker image ls` (id `212fe4cb7462` de la imagen), `docker ps`/`inspect` de mi contenedor y el `docker exec` de arriba.
