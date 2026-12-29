# Fase 1236, G12, ajustador: ajuste mecánico, pistas, órdenes y siglas (carta 031 §1).
import sys, os
G1 = sys.argv[1]
def P(t): return "\n  *Pista:* " + t

R = {}
# ---------------- U-N4.10 ----------------
R["U-N4.10.md"] = [
 # siglas: anclas PC a comentario etapa 6
 ("Marca PPS: complementario (`PC:L340`, `PC:L234`)\n",
  "Marca PPS: complementario<!-- etapa 6: PC:L340; PC:L234 -->\n"),
 ("«2.º y 3.º = Bloques 1 y 2» (`PC:L340`)", "«2.º y 3.º = Bloques 1 y 2»<!-- etapa 6: PC:L340 -->"),
 ("MapLibre GL JS» (`PC:L234`)", "MapLibre GL JS»<!-- etapa 6: PC:L234 -->"),
 ("«aislado en un componente» (`PC:L234`).", "«aislado en un componente»<!-- etapa 6: PC:L234 -->."),
 # siglas E, C, I: primera vez del capítulo
 ("lo nuevo es la frontera con C#.\n",
  "lo nuevo es la frontera con C#. Las siglas son ids del [marco de referencia](#mr-escenarios)<!-- etapa 6 -->: E1 a E7 son los escenarios del caso (E1, el alta de un tramo; E2, la de un bacheo; E3, la edición de geometría desde QGIS; E4, el sistema levantado desde cero en otra computadora; E5, la captura sin señal de la guía 7; E6, la revisión en oficina; E7, el paso del problema a la lista de tareas); C1 a C5, los [contextos](#mr-contextos)<!-- etapa 6 --> que cambian la respuesta (C1, el método, tradicional B o SDD C; C2, el cliente, web o captura sin conexión; C3, el alcance; C4, la superficie del tramo; C5, el dato cargado a medias); I6, el [incremento](#mr-incrementos)<!-- etapa 6 --> del Bloque 1.\n"),
 # órdenes: cómo se abren los contenedores (SALIDA.md, «Qué se corrió»)
 ("\n**Temas.** [T-N4.10.1 Bundle y capa de interop]",
  "\n**Cómo se corre.** Desde la raíz del repositorio de guías se abren dos contenedores, porque ninguna imagen trae Node y el SDK juntos; las órdenes de cada sección se escriben adentro. El orden importa: primero el de Node (deja `dist/` y `build/llamada-hacia-dotnet.json`), después el del SDK (`SALIDA.md`, «Qué se corrió»):\n\n```bash\n# Node: los apartados 1 a 3 y las fallas F1 (primera mitad) y F4\ndocker run --rm -it -v \"$PWD\":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo \\\n  --user \"$(id -u):$(id -g)\" -e HOME=/tmp \\\n  node@sha256:1314fb30ec37592d5845e5a160d522c0e680972aa534549940b8d73bde88481a sh\n\n# .NET: los apartados 4 a 7 y las fallas F1 (segunda mitad), F2 y F3\ndocker run --rm -it -v \"$PWD\":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa \\\n  --user \"$(id -u):$(id -g)\" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\\n  mcr.microsoft.com/dotnet/sdk:10.0.403 bash\n```\n\n**Temas.** [T-N4.10.1 Bundle y capa de interop]"),
 # entorno: forma corta
 ("**Qué se necesita.** [T-N4.6.1](#t-n4-6-1); Node.js 22 y el SDK 10.0.403 (o las dos imágenes de Docker de la apertura).",
  "**Qué se necesita.** [T-N4.6.1](#t-n4-6-1); Node y el SDK, o las dos imágenes de Docker, de la [apertura](#u-n4-10)."),
 # órdenes: paso 6
 ("**Lo que dicen las pruebas .NET** (extracto de `SALIDA.md`, paso 6; cómo se arman, en [T-N4.10.4](#t-n4-10-4)).",
  "**Lo que dicen las pruebas .NET** (extracto de `SALIDA.md`, paso 6; cómo se arman, en [T-N4.10.4](#t-n4-10-4)). La orden, en el contenedor del SDK: `dotnet test EJ-N4.21-Costura-Mapa.slnx --no-build --logger \"console;verbosity=detailed\"`."),
 # fuentes: sigla desde la segunda vez
 ("- Microsoft Learn, *Call JavaScript functions from .NET methods in ASP.NET Core Blazor* (`MS-JS`), https://learn.microsoft.com/en-us/aspnet/core/blazor/javascript-interoperability/call-javascript-from-dotnet?view=aspnetcore-10.0 (consultada el 2026-12-09): «Prerendering»",
  "- `MS-JS` (ver [T-N4.10.1](#t-n4-10-1)): «Prerendering»"),
 # órdenes: paso 4
 ("(`SALIDA.md`, paso 4, en la imagen del SDK, con `dist/` apartado):",
  "(`SALIDA.md`, paso 4, en la imagen del SDK, con `dist/` apartado con `mv mapa-tramo/dist mapa-tramo/dist.aparte`, que se devuelve después):"),
 # órdenes: paso 7
 ("Con el panel levantado, los tres archivos se sirven desde la biblioteca: `curl` da `200 text/javascript 408` para `_content/Tramos.Mapa/js/main.js` (paso 7).",
  "Con el panel levantado (`dotnet run --project src/EJ-N4.21.Tramos.Panel --no-build --launch-profile http &`), los tres archivos se sirven desde la biblioteca: `curl -s -o /dev/null -w \"%{http_code} %{content_type} %{size_download}\\n\" http://localhost:5261/_content/Tramos.Mapa/js/main.js` da `200 text/javascript 408` (paso 7)."),
 # fuentes: fecha sólo en «Fuentes»
 ("(`nodejs/Release`, `schedule.json`, consultado el 2026-12-09) |", "(`nodejs/Release`, `schedule.json`) |"),
 ("- Leaflet, *Download / Install* (`LF-INS`), https://leafletjs.com/install.html (consultada el 2026-12-08).\n- `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/SALIDA.md` del repositorio de guías, pasos 4, 5 y 7",
  "- `LF-INS` (ver [T-N4.10.1](#t-n4-10-1)).\n- `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/SALIDA.md` del repositorio de guías, pasos 4, 5 y 7"),
 # órdenes: paso 3
 ("Servido, todo lo que pide la página existe (`SALIDA.md`, paso 3): `wget` da `200 OK` para la página,",
  "Servido con `npm run anfitrion &`, en el contenedor de Node, todo lo que pide la página existe (`SALIDA.md`, paso 3): `wget -q -S -O /dev/null http://localhost:8080/anfitrion-html/`, y la misma orden con la ruta de cada archivo, da `200 OK` para la página,"),
 ("un salto de versión mayor que no se corrió: nuget.org, consultado el 2026-12-09).",
  "un salto de versión mayor que no se corrió: nuget.org)."),
 # pistas T-N4.10.1
 ("¿cómo probás el mapa sin .NET?\n",
  "¿cómo probás el mapa sin .NET?" + P("[T-N4.10.1, parte 2](#t-n4-10-1), la primera pregunta y su «Qué no es»; la batería, en [T-N4.10.4, parte 2](#t-n4-10-4).") + "\n"),
 ("¿qué separás, y qué comprobación de la parte 4 te dice que quedó bien separado?\n",
  "¿qué separás, y qué comprobación de la parte 4 te dice que quedó bien separado?" + P("[T-N4.10.1, parte 2](#t-n4-10-1), la segunda pregunta; en la parte 4, las órdenes del paso 1 y «Se leen así».") + "\n"),
 ("qué pasaría con el tamaño y con las instancias si trajera Leaflet adentro?\n",
  "qué pasaría con el tamaño y con las instancias si trajera Leaflet adentro?" + P("[T-N4.10.1, parte 2](#t-n4-10-1), el párrafo de `main.ts` en la segunda pregunta; en la parte 4, «Se leen así» y el `WeakMap` de `tramos.ts`.") + "\n"),
 ("montar otro proyecto con su construcción es costo sin ganancia.\n",
  "montar otro proyecto con su construcción es costo sin ganancia." + P("[T-N4.6.1](#t-n4-6-1), y el primer «Qué no es» de [T-N4.10.1, parte 2](#t-n4-10-1).") + "\n"),
 # pistas T-N4.10.2
 ("¿qué archivos cambian en el mismo commit, y qué prueba fallaría si te olvidás de uno?\n",
  "¿qué archivos cambian en el mismo commit, y qué prueba fallaría si te olvidás de uno?" + P("[T-N4.10.2, parte 2](#t-n4-10-2), el «Qué no es» del contrato; las pruebas que leen el fixture, en [T-N4.10.4, parte 4](#t-n4-10-4).") + "\n"),
 ("¿Y si cambia el texto de `Contrato.AlActivar`?\n",
  "¿Y si cambia el texto de `Contrato.AlActivar`?" + P("[T-N4.10.2, parte 2](#t-n4-10-2), «El nombre del método»; en la parte 4, la falla F1.") + "\n"),
 ("¿qué mostraría la página `/mapa` con ese acuse, y te parece bien que llegue?\n",
  "¿qué mostraría la página `/mapa` con ese acuse, y te parece bien que llegue?" + P("[T-N4.10.2, parte 2](#t-n4-10-2), «La ausencia», y el párrafo de C5 en la parte 3.") + "\n"),
 ("y qué pasa si JavaScript llama después de descartar?\n",
  "y qué pasa si JavaScript llama después de descartar?" + P("[T-N4.10.2, parte 2](#t-n4-10-2), la segunda pregunta; en la parte 4, `DisposeAsync` de `MapaTramo.razor` y la última línea del extracto del paso 6.") + "\n"),
 ("basta la mitad del contrato que va hacia JavaScript, como en [T-N4.6.1](#t-n4-6-1).\n",
  "basta la mitad del contrato que va hacia JavaScript, como en [T-N4.6.1](#t-n4-6-1)." + P("el término `DotNetObjectReference` en [T-N4.10.2, parte 2](#t-n4-10-2).") + "\n"),
 # pistas T-N4.10.3
 ("¿qué comando muestra si `main.js` entró al manifiesto, y qué número esperás?\n",
  "¿qué comando muestra si `main.js` entró al manifiesto, y qué número esperás?" + P("[T-N4.10.3, parte 2](#t-n4-10-3), `DeclararArtefactos`; en la parte 4, «Desde limpio, con el bundle ya construido».") + "\n"),
 ("¿Y si cambiás una prueba de `src/pruebas/`?\n",
  "¿Y si cambiás una prueba de `src/pruebas/`?" + P("[T-N4.10.3, parte 2](#t-n4-10-3), `ConstruirBundle` con sus `Inputs` y `Outputs`; en la parte 4, el párrafo que sigue al `.csproj`.") + "\n"),
 ("- ¿Por qué el 404 de F2 no aparece con `dotnet run` y sí en la app publicada?\n",
  "- ¿Por qué el 404 de F2 no aparece con `dotnet run` y sí en la app publicada?" + P("[T-N4.10.3, parte 2](#t-n4-10-3), `DeclararArtefactos` y la cita de MSBuild; en la parte 4, el párrafo que sigue a la salida de F2.") + "\n"),
 ("- ¿Qué se versiona en el repositorio y qué no, de `mapa-tramo/` y de la biblioteca?\n",
  "- ¿Qué se versiona en el repositorio y qué no, de `mapa-tramo/` y de la biblioteca?" + P("[T-N4.10.3, parte 2](#t-n4-10-3), `EntregarBundle` y el primer «Qué no es»; en la parte 4, los dos `.gitignore`.") + "\n"),
 ("entra al manifiesto por el comodín del SDK sin ningún target.\n",
  "entra al manifiesto por el comodín del SDK sin ningún target." + P("la falla F2 en [T-N4.10.3, parte 4](#t-n4-10-3), y [T-N4.6.1](#t-n4-6-1).") + "\n"),
 # pistas T-N4.10.4
 ("¿Qué corrés primero, y qué te dice cada resultado posible de la matriz?\n",
  "¿Qué corrés primero, y qué te dice cada resultado posible de la matriz?" + P("[T-N4.10.4, parte 2](#t-n4-10-4), la primera pregunta; en la parte 4, «La matriz para leer una falla nueva».") + "\n"),
 ("¿Qué falla se le escaparía si probara la fuente?\n",
  "¿Qué falla se le escaparía si probara la fuente?" + P("[T-N4.10.4, parte 2](#t-n4-10-4), «La batería»; en la parte 4, el párrafo que abre la batería de la capa de interop.") + "\n"),
 ("¿detecta F1? ¿Por qué la del viaje sí?\n",
  "¿detecta F1? ¿Por qué la del viaje sí?" + P("[T-N4.10.4, parte 2](#t-n4-10-4), el «Qué no es» de la primera pregunta; en la parte 4, la prueba del viaje de `CosturaTests.cs`.") + "\n"),
 ("- Cambiaste el contrato: ¿qué archivo de datos cambia con él, y qué pruebas lo leen?\n",
  "- Cambiaste el contrato: ¿qué archivo de datos cambia con él, y qué pruebas lo leen?" + P("[T-N4.10.4, parte 2](#t-n4-10-4), la segunda pregunta; en la parte 4, `ProyectoDelBundle.cs`.") + "\n"),
 ("los tres instrumentos son para una costura con dos construcciones.\n",
  "los tres instrumentos son para una costura con dos construcciones." + P("[T-N4.10.4, parte 2](#t-n4-10-4), la primera pregunta, y [T-N4.10.3](#t-n4-10-3).") + "\n"),
]
# ---------------- U-N4.7 ----------------
R["U-N4.7.md"] = [
 ("· opcional (SUS) (`ART:L850`)\n\n**Qué es.**", "· opcional (SUS)<!-- etapa 6: ART:L850 -->\n\n**Qué es.**"),
 ("de la guía 2 (`ART:L473`).", "de la guía 2<!-- etapa 6: ART:L473 -->."),
 ("sin ayuda?» (`ART:L937`).", "sin ayuda?»<!-- etapa 6: ART:L937 -->."),
 ("(la evaluación que fija la unidad, `ART:L850`)", "(la evaluación que fija la unidad<!-- etapa 6: ART:L850 -->)"),
 ("Marca PPS: complementario (`ART:L850`) · Escenarios: E1, E2 · C2, C4, C5", "Marca PPS: complementario<!-- etapa 6: ART:L850 --> · Escenarios: E1, E2 · C2, C4, C5"),
 ("Marca PPS: esencial (`ART:L850`; `PA:L309`)", "Marca PPS: esencial (`PA:L309`)<!-- etapa 6: ART:L850 -->"),
 ("opcional (SUS) (`ART:L850`) · Escenarios: E1, E2", "opcional (SUS)<!-- etapa 6: ART:L850 --> · Escenarios: E1, E2"),
 ("Marca PPS: complementario (`ART:L850`) · Escenarios: E1, E2 · C1, C2, C5", "Marca PPS: complementario<!-- etapa 6: ART:L850 --> · Escenarios: E1, E2 · C1, C2, C5"),
 ("y, con el mismo guion, la del bacheo (E2).",
  "y, con el mismo guion, la del bacheo (E2). Las tablas de la parte 3 nombran también los otros [escenarios](#mr-escenarios)<!-- etapa 6 --> (E3, la edición de geometría desde QGIS; E4, el sistema levantado desde cero en otra computadora; E5, la captura sin señal de la guía 7; E6, la revisión en oficina; E7, el paso del problema a la lista de tareas) y los [contextos](#mr-contextos)<!-- etapa 6 --> C1 a C5, que cambian la respuesta dentro de un escenario (C1, el método, tradicional B o SDD C; C2, el cliente, web o captura sin conexión; C3, el alcance; C4, la superficie del tramo; C5, el dato cargado a medias)."),
 ("(`WCAG22-ERROR`, consultada el 2026-12-09)", "(`WCAG22-ERROR`)"),
]
# ---------------- Anexo-Mapeos ----------------
R["Anexo-Mapeos.md"] = [
 ("(*What's New in EF Core 11*, abierta el 2026-12-09)", "(*What's New in EF Core 11*)"),
 ("Cómo se levantan los dos contenedores está en `SALIDA.md`, «Qué se corrió».",
  "Los dos contenedores se abren desde la raíz del repositorio (`SALIDA.md`, «Qué se corrió»):\n\n```bash\n# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)\ndocker run -d --rm --name ej-n2-15-pg -e POSTGRES_PASSWORD=guias \\\n  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7\n\n# el SDK, en la red de la base: la ve en localhost:5432, la conexión que el programa usa si no hay ANEXO_PG\ndocker run --rm -it --network container:ej-n2-15-pg -v \"$PWD\":/repo \\\n  -w /repo/Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos \\\n  --user \"$(id -u):$(id -g)\" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\\n  mcr.microsoft.com/dotnet/sdk:10.0.403 bash\n\n# al terminar\ndocker stop ej-n2-15-pg\n```"),
]
ok = True
for f, reps in R.items():
    p = os.path.join(G1, f); t = open(p, encoding="utf-8").read()
    for old, new in reps:
        n = t.count(old)
        if n != 1:
            print("FALLA", f, n, old[:80]); ok = False; continue
        t = t.replace(old, new)
    if ok and "--dry" not in sys.argv:
        open(p, "w", encoding="utf-8").write(t)
print("ok" if ok else "con fallas")
