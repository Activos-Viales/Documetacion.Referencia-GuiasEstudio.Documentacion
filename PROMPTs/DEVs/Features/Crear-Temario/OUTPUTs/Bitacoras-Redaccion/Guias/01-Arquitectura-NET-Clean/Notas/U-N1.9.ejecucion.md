# U-N1.9 · ejecución (fase 1144; caps. 2 y 10)

| Ejemplo | Estado | Dónde | Turno |
| --- | --- | --- | --- |
| EJ-N1.17 (AC, cap. 2) | construido y corrido: 9 pasos, 8 pruebas en verde | `RG/Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/` (`README.md`, `SALIDA.md`) | 1007 SDK y 1008 base, 09:53–09:57 UTC; 976, base sola, 08:49–09:20, sin SDK (abajo) |
| EJ-N1.19 (E, cap. 2) | no se vuelve a correr: salida registrada | `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L06-todo-junto.txt` y `L07-separado.txt`; `hdcm-dev/Lab-Documentos` (público, `VIS`); `git rev-parse HEAD` = `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` (está en `origin/main`); último commit de las capturas, `203ebd7` | — |
| EJ-N1.18 (AC, documento, cap. 10) | escrito; nada que correr | `RG/03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` | — |

**Para la escritura (todo medido; ver `SALIDA.md`):**
- Un proyecto Razor Pages: `Models/Tramo.cs` (clase de la tabla, con `[Required]`, `[StringLength]`, `[Range]`, `[Precision(9,3)]`), `Data/TramosContext.cs`, `Services/TramoService.Guardar`, `Pages/Tramos/Alta` e `Index` (`?handler=Lista`, JSON). Nombres ILUSTRATIVOS.
- P2: las 7 reglas de EJ-N1.13 se repiten contra PostgreSQL. Con la base apagada caen las 7 (`Failed to connect to 127.0.0.1:5433`); las de EJ-N1.13, con la misma conexión, pasan en 87 ms.
- P4: código vacío por el servicio → `ArgumentOutOfRangeException`; `1000000` → `DbUpdateException`/`22003 numeric field overflow`; `12.3456` se guarda `12.346` sin aviso. Las reglas de los atributos sólo las ve la página.
- P3: el JSON trae `cargadoPor` y `fechaDeCarga`; sumar `NotaInterna` a `Models/Tramo.cs` la hace aparecer (`"notaInterna":null`) sin tocar página ni servicio.
- No corrido: el formulario en navegador y `ModelState` (SIN VERIFICAR si se cita).

**Decisiones técnicas que se avisan:**
1. EJ-N1.17 usa la variable `ConnectionStrings__TramosPruebas`, `[Category("Base")]` e `Assert.Ignore` sin ella, como la cadena: `dotnet test` sin base no falla.
2. El nombre `Historia-Clase-Capa-Pregunta.md` es propuesta: ni `ART` ni `TR` lo fijan.
3. No toqué `Ejemplos.sln` ni el catálogo (`Ejemplos/README.md`): son comunes a las fases en paralelo. Queda para la presidencia sumar EJ-N1.17 (2 proyectos) y la fila del catálogo.

**Para la presidencia:**
- Traba de la cola: con 2 prioritarios por host, dos bases esperando su SDK (976, mía, y 987 de la 1145) ocupaban los dos lugares y los SDK no podían entrar. Paré la 976 a los 31 min y rehíce el par: SDK primero, dueño de la red, que espera la base hasta 15 min y, sin ella, corre lo que no la pide. Conviene pedir el par como un solo turno o que la base no cuente como lote.
- Total de contenedores: unos 38 min.
- Del host: además de `docker run` con turno, un `docker ps` filtrado a mi contenedor y dos `docker stop` de mi base. La corrida fue sobre una copia de `RG/`; sin volúmenes.
