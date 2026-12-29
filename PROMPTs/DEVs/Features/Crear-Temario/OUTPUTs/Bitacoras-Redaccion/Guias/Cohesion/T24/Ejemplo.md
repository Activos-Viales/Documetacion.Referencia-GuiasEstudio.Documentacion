# T24 · EJ-N4.22 (etiqueta: ejemplo)

**Repo al empezar (18:45:49):** rama `construccion/2.7`; HEAD `6b9b028`; `status --porcelain`: ` M 00-Temario/README.md`, ` M CHANGELOG.md` (ajenos). Turno 2645: activo hasta 21:38.

**Construido** en `Ejemplos/01-Clean/EJ-N4.22-Server-Frente-A-WebAssembly/`: `.slnx`; `src/` Contracts (`IConsultaDeTramos`, `TramoResumen`), Servidor (`TramosContext`, `ConsultaDeTramosEnServidor` con `IDbContextFactory`, `GET /api/tramos`), Cliente (`ConsultaDeTramosEnCliente`, HttpClient, sin paquetes); `tests/` con 3 pruebas (iguales las dos implementaciones; mismo DbContext falla; con la fábrica pasa). README (Qué muestra, Cómo se corre, Lo que no muestra, fuentes) y SALIDA.md. Además: viñeta en CHANGELOG 0.6.0 y fila EJ-N4.22 en `Ejemplos/README.md`.

**Versiones:** SDK 10.0.403; EF Core y Relational 10.0.12, Npgsql 10.0.3; NUnit 4.3.2, adapter 5.0.0, Test.Sdk 17.14.0, Mvc.Testing 10.0.11. Ningún paquete nuevo en Directory.Packages.props.

**Citas comprobadas** el 2026-12-21 en las tres páginas (vista aspnetcore-10.0): fábrica recomendada; sandbox; «beyond the scope»; scoped compartido en el circuito y DbContext no seguro entre hilos; interfaz con versión cliente y servidor; `BlazorWebAppCallWebApi`; tabla de modos y prerenderizado por defecto. SIN VERIFICAR (no se corre): conexión directa desde el navegador y la página en un navegador.

**Corrida:** intento 1 (18:48:04) falló por entorno, no por pruebas (pg_isready antes de crear la base; DOTNET_CLI_HOME); corregido el guion, intento 2 (18:48:19–18:48:39): build 0 avisos, 0 errores; `dotnet test` 3/3 en verde; error textual capturado: `InvalidOperationException: A second operation was started on this context instance before a previous operation completed…`. Cadena con `<clave>` (aleatoria, nunca impresa; 0 apariciones de `Password=` en el log).

**Contenedores:** `ej-n4-22-pg` (postgres:17.6-bookworm) y `ej-n4-22-sdk` (sdk:10.0.403), `--cpus 2 --memory 3g`, etiquetas infra.dueno/infra.tarea=turno-2645, red `ej-n4-22-red`, sin GPU. Limpieza: `docker rm` del SDK parado, `stop`+`rm` de la base, `network rm` (también tras el intento 1); verificación: 0 contenedores y 0 redes `ej-n4-22`. bin/obj borrados. Control V2 sobre la carpeta del ejemplo: 0 coincidencias. Sin commit (lo hace la presidencia).
