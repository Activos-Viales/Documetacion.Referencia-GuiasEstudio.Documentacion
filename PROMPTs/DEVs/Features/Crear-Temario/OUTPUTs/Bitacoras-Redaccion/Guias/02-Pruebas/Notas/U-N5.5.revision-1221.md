Método: mesa de revisión (carta 019 §2.4; despacho 1221, decisión 8, unidad 3; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: revisión de EJ-N5.11 en U-N5.5 (fase 1221). Voces: revisor E2E/.NET que no escribió, V-EDL, V-NOV

# U-N5.5 · Revisión de los bloques de EJ-N5.11 (fase 1221)

**Cotejado.** Código del texto contra `tests/…` (diff: idéntico salvo la línea de ruta); salidas pegadas contra `SALIDA.md` pasos 2-5 (iguales); `Pantalla.cs`:27, `ListaDeTramos.razor`:24, `TextosDelAlta.cs`:31 y `role="status"` en `AltaDeTramo.razor`:29 (ciertos); `VIS` L10-L11 (fuentes públicas). Abiertas hoy: playwright.dev/dotnet/docs/docker («ensure the Playwright version in your tests matches the version running in the Docker container») y …/api/class-page («By default, matching is case-insensitive and searches for a substring, use Exact to control this behavior»): las citas valen. **Sin P0.** G1 y G2: pasan, salvo H-3, H-5 y H-10. G4 (PROPUESTA, PP-2: no aprueba ni rechaza): la pregunta de T-N5.5.1 no cambió; el bloque, de 15.366 caracteres, es la mitad de la sección y puede tapar la promesa que enseña (ver H-4).

**H-1 · P2 · L346; `E2EBase.cs` (L198-L290).** `AbrirAsync` espera el mensaje «JS.RenderBatch». Ese nombre es interno: el código de ASP.NET Core lo envía en `internal partial class RemoteRenderer` (`await _client.SendAsync("JS.RenderBatch", …)`, dotnet/aspnetcore, main, `src/Components/Server/src/Circuits/RemoteRenderer.cs`, abierto hoy). Es técnica propia, sin fuente y sin contrato. Además espera que llegue el mensaje, no que se aplique: SIN VERIFICAR. *Dirección:* declarar en el texto que es un recurso de este ejemplo sobre un detalle interno que puede cambiar, con esa ancla, y que el camino de la guía es el testigo de T-N5.5.4 (Profile: «lo que es criterio propio se declara como tal»).

**H-2 · P2 · L386-L390.** Los dos rojos caen en `AltaDelTramoTests.cs`:34 (`data-estado`). La consulta a la API, la línea que distingue el caso, nunca se vio en rojo: una prueba sin esa consulta daría la misma `SALIDA.md`. *Dirección:* decir que la consulta no se vio fallar (SIN VERIFICAR), una vez. Optativo, **pendiente de corrida**: un rojo que llegue a la última aserción.

**H-3 · P2 · L146-L158, L360-L370.** `compose.yaml` y `sistema.sh` no van en el texto, y `RG/` no se publica hasta la 1165. Carta 026, línea 3: los archivos de apoyo van enteros hasta la publicación. La falla provocada vive en `sistema.sh` (`apagar-api`), y U-N5.4 (L1121) trae su `compose.yaml` completo. *Dirección:* los dos enteros (3.685 + 3.108 caracteres), compensados con H-4.

**H-4 · P2 · T-N5.5.4, L460 y L520-L582; T-N5.5.1 = 31.330.** La cabecera de T-N5.5.4 nombra EJ-N5.11, pero su parte 4 no usa nada de él. La espera del circuito y el estado compartido son de ese tema. T-N5.5.1 pasa de 30.000 (carta 026, línea 13). *Dirección:* llevar `E2EBase.cs` y su lectura (≈5.200) a la parte 4 de T-N5.5.4 (`PL` L125), como propuso la escritura. Excede la decisión 8: decide la presidencia.

**H-5 · P3 · apertura, L28-L41.** La tabla «se dan una vez» no trae `postgis/postgis:18-3.7` ni `playwright@1.62.0`, y las filas del SDK y de la imagen de Playwright no nombran EJ-N5.11. El frontmatter lo necesita (decisión 9; `PL` L91: el navegador y la base van en `sdk_validado`). *Dirección:* la presidencia o el aplicador, con la excepción.

**H-6 · P3 · L144.** «Red para el primer restore de NuGet»: ni el NuGet ni el npm guardan su caché en un volumen (`HOME=/tmp`, sin volumen), así que cada `up` vuelve a bajar los paquetes y el servidor. *Dirección:* «red en cada `up`».

**H-7 · P3 · L361.** `E2E_USUARIO ($(id -u):$(id -g))`: un archivo de variables no ejecuta `$(…)`, y el novato lo copia tal cual. *Dirección:* «los números que dan `id -u` e `id -g`, por ejemplo 1000:1000». Lo mismo vale para el `README.md` del ejemplo (presidencia).

**H-8 · P3 · L330, L346; parte 6, L409 y L448-L453.** La primera aserción mira `data-estado`, un atributo que la persona no ve. El antipatrón de la parte 6 es verificar «en lugar de lo que la persona ve», y la lista pide recargar y una aserción sobre lo que no tenía que pasar. El texto declara la concesión de la API, pero no la de `data-estado`. *Dirección:* una frase que lo llame testigo de la vista, y cotejar el caso con la lista, con las casillas que no cumple y por qué. Poner el aviso antes del atributo pide corrida nueva: optativo.

**H-9 · P3 · V-NOV · L198-L290, L372-L390.** Términos sin glosa para C# básico: `TaskCompletionSource`, WebSocket, MessagePack, `npx`, «árbol accesible» y digest. *Dirección:* una línea para cada uno, o la remisión (WebSocket y circuito, a U-N4.1).

**H-10 · P3 · L152.** «El servidor es el 1.62.0, la versión del cliente»: la `SALIDA.md` lo afirma, pero no lo muestra. *Dirección:* SIN VERIFICAR, o **pendiente de corrida**: `dotnet list package --include-transitive`.

**H-11 · P3 · V-EDL · L360.** Las órdenes del texto llevan `--env-file`, y la `SALIDA.md` dice que las escribe «como las correría el lector, sin `--env-file`». El lector, sin ese archivo, se encuentra con «falta POSTGRES_PASSWORD». *Dirección:* en `SALIDA.md`, «con `--env-file …`, omitido en cada línea» (presidencia); el texto queda.

**Fuera de la decisión 8 (presidencia).** H-4, H-5 y la parte de `RG/` de H-7 y H-11. EJ-N5.11 sigue fuera de `Ejemplos/README.md` y de `Ejemplos.sln`.
