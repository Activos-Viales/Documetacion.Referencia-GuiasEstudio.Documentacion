# U-N1.7 · ejecución (fase 1144, cap. 12)

| Ejemplo | Estado | Dónde | Turno |
| --- | --- | --- | --- |
| EJ-N1.15 | AC, construido y corrido | `RG/Ejemplos/01-Clean/EJ-N1.15-ADR-Capas/` (`README.md`, `docs/adr/0001-capas-como-proyectos.md`, `alternativa-carpetas/`, `SALIDA.md`) | 972, i9dev, prioritario 2 CPU / 4 GB / 0,5 h; corrió 2026-12-09 05:45:45–05:46:08, cerrado «terminado» |
| EJ-N1.9 | E, no se vuelve a correr | `LAB/capturas/L24-evaluar-dependencia.txt` en Lab-Documentos (público, `VIS`); HEAD `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` = `origin/main`, árbol limpio; último commit del archivo `203ebd7` (2026-09-20) | — |

**EJ-N1.15.** Es un documento (el ADR) más la alternativa descartada armada para verla fallar. Imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, `--rm`, `--user`, `HOME=/tmp`; sin volúmenes nombrados ni base. Paquetes: sólo los de `RG/Directory.Packages.props` (NUnit, Test.Sdk y el adaptador); no se sumó ninguno. `bin/` y `obj/` borrados al terminar. Resultado (pasos de `SALIDA.md`):
- 3: propiedad del dominio con tipo de `Infrastructure` → build 0, prueba de arquitectura 1 (la marca 4 veces; el desglose va SIN VERIFICAR);
- 4: el mismo tipo dentro de un método → build 0, pruebas 0: la regla rota pasa;
- 5: la misma falla en una copia de EJ-N1.11 en `/tmp` → `CS0234` (la carpeta de la cadena no se tocó).

El ADR tiene decisión, contexto, alternativas (A: carpetas vigiladas por prueba, el ADR 0003 de `LE@1f02f40`, con su motivo literal, L16; B: un solo proyecto, escalón 1 de `ARQ` §9.2) y consecuencias, más «deja de valer si» y «pruebas que la sostienen», como el ADR 0003. Cita el Plan textual sin ruta (carta 019 §5) y `ARQ` con enlace a `19fa5b9`. Sin ids de bitácora en `RG/`.

**EJ-N1.9, para quien escribe.** La captura es de 2026-09-18 con `sdk:10.0` (sin etiqueta fija) y SDK 10.0.400, no con 10.0.403; su digest está en la cabecera. Los datos de licencias son volátiles (`ARQ` Anexo C: «volver a verificarlos en la fuente»); que RPL-1.5 sea abierta sigue SIN VERIFICAR. No se volvió a correr.

**No corrí:**
- el ADR abierto de P-14 (autor desde QGIS): es del texto, según el despacho, y no tiene ejemplo con id;
- una prueba que lea el cuerpo de los métodos: lo que vería queda SIN VERIFICAR.

**Para la presidencia.** `Ejemplos/Ejemplos.sln` no se tocó: lo comparten las ejecuciones en paralelo. Queda pendiente sumar `EJ-N1.15-ADR-Capas/alternativa-carpetas` (2 proyectos) al cerrar la fase. Del tope de 1 h por capítulo se usó un solo turno, de 0,5 h.
