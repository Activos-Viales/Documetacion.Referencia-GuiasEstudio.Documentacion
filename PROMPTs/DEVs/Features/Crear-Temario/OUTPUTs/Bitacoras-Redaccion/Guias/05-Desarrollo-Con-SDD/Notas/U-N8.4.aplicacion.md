Método: aplicador (carta 019 §2.5; despacho 1153, tramo 3)
Fecha-hora: 2026-12-09T20:2x-03:00

# U-N8.4 · aplicación

**Largo final (`wc -m`).** Apertura 6.821; T-N8.4.4 16.879; T-N8.4.1 20.296; bloque g5-pruebas 16.802; T-N8.4.3 14.455; T-N8.4.2 17.953; capítulo 93.206 (antes 91.484).

**Aplicados (11).** Cada base, comprobada en su fuente antes de editar.
- 1: L73, como la dirección (`SALIDA` §8.4, «Detalle de documentación»).
- 2: como la dirección, y la prueba pide `GET /rutas/RN9999/tramos` (`openapi.yaml` L69-L136; `ConsultaTests.cs:179`).
- 3: «no tiene un *comando* de revisión (ninguno de sus nueve comandos revisa)», con el paso 2 de `evolving-specs.md:56` citado, «esta guía ordena esa revisión por los criterios, y no por los diffs», y la fuente en la parte 7. Comprobado en `v1.4.9` (`37ab63b`): `templates/commands/` tiene 9 archivos y ninguno es de revisión.
- 4: `--logger "console;verbosity=normal"` en las dos órdenes, como en `SALIDA` L41 y L388/L440.
- 6 (G4, PROPUESTA): la pregunta no se tocó (`RN8` L72). La respuesta dice «el ciclo de Spec Kit (implement ↔ converge), no la funcionalidad», y el «qué no es» suma «"Converged" no dice que la funcionalidad esté terminada: eso lo dice la firma». L701: «¿Qué cuesta revisar con Spec Kit, y cómo se achica ese costo sin saltear la revisión?».
- 7: (a) «La documentación de Spec Kit avisa:» (`evolving-specs.md:47-48`). (b) Böckeler: «una funcionalidad que en uno de sus equipos habría sido una historia de 3 a 5 puntos (los puntos miden el esfuerzo estimado), sobre código que ya existía» (`bb.txt` L259-L260).
- 8: como la dirección (spec 002, L182-L189).
- 9: el bloque de copia (`mkdir`, `cp` de `global.json`, `Directory.Packages.props`, `E2EBase.cs` y el `.csproj` con otro nombre), y «`diff` vacío» para el proyecto. Lo probé en una réplica del árbol en el scratchpad (sin contenedores, 20:17): `rc=0`, y `diff -r` contra `a/` difiere sólo en las 6 líneas del `diff` mostrado y en `AltaDeUnTramoValidoTests.cs`, que se escribe a mano. Borré la réplica.
- 10: flecha `R -->|"cambia lo que se quiere"| C`.
- 11: «el comando no le pide compilarlo ni ejecutarlo».
- 12: se quitó la nota de C4 (`TR5` L64: «C1 en todas y C4 en U-N8.2»).

**Sin cambio en el texto (1).** 5: el capítulo no cambia (026 §3.8); va a la presidencia.

**Para la presidencia (en `RG/`, fuera de mi rol).**
- `EJ-N8.17/SALIDA.md` §3.5: una línea con el `git stash` (~1 min sin la línea del `.slnx`) durante implement b, sin turnos (hallazgo 5).
- `EJ-N8.17/SALIDA.md` §2: registrar las órdenes de copia (hallazgo 9). `README.md` (L30-L31) y la cabecera de `compose.e2e.yaml` (L6-L7): sumar `--logger "console;verbosity=normal"` (hallazgo 4).
- `EJ-N8.9/SALIDA.md` §11, punto 2: «Converge no los ve» contradice §8.4 (hallazgo 1).
- `EJ-N8.8/SALIDA.md:417`: «converge los mostrará como tareas nuevas» no pasó (hallazgo 2).

**Pendiente de corrida:** ninguno. Sin contenedores. Respaldo previo: `scratchpad/U-N8.4.antes-aplicacion.md`.
