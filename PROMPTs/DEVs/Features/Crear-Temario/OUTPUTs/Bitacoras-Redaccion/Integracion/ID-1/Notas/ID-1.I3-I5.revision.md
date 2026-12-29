# ID-1 · Revisión de I3 a I5, PdC-3 y PdC-1 (V-COO, V-QA, V-NOV; 1157, 9/12, sin cómputo)

Contrasté el README (I3 a I5, historia → prueba), INSTALACION §7-§8, SALIDA-I3/I4/I5, PdC-3 y PdC-1 con NI §4.2 y §6, `PA:L205-L209`, el despacho y `git` (tags, `log`, `status`). **Lo que está bien:** las cifras coinciden con las salidas (176, 65/65, 67; 186, 92/92, 90 y 8; I5: Infrastructure 13 = 1 + 2 + 7 + 3, cuadra con la exclusión de `ModeloSinBaseTests`). En las `.md` de ID-1 no hay hosts, turnos ni fases. PdC-1 no se da por ejecutada. Nada encendido: `docker ps`/`volume ls` `guias-id1` dan 0, y `limpiar.log` registra el borrado a las 21:28 y el turno 1471 cancelado. **G4:** abajo, como PROPUESTA. No aprueba ni rechaza.

1. **P1 · `id1-i5` afirma lo que no corrió.** Ancla: el asunto de `1ccaf82`: «el sistema se levanta desde cero…». La ejecución pedía no etiquetar sin corrida, y el README (L532) y SALIDA-I5 dicen «pendiente». Va contra M5 en `git log` y en `tag -n1`. Dirección (presidencia; no hay push): cambiar el asunto del commit local, o mover `id1-i5` al commit de la corrida.

2. **P1 · Las etiquetas no traen su documentación.** Ancla: `git show id1-i3|i4|i5:…/README.md` L5 dice «I0, I1 e I2… A CONSTRUIR (I4)… (I5)», sin `### I3`-`### I5`. README e INSTALACION figuran ` M`, y PdC-1 y PdC-3 figuran `??`: la salida corrida de PdC-3 no tiene commit. HC-9 pide levantar «siguiendo los pasos del README». PdC-1 clona `id1-i5`, que trae el README de I2. Dirección: un commit de los cuatro bajo el `flock` antes de correr PdC-1, que se corre sobre ese commit. El README dice de sí mismo lo que ya dice de INSTALACION: que la documentación está en la rama.

3. **P1 · La cláusula B, «con valores de catálogo», no se mostró con base en ninguna etapa.** Ancla: el despacho (rol 1 y cotejo «I3: EJ-N2.9… portados») y NI §4.2, que dice que I3 es el «bacheo con catálogo». El constructor la pasó a I5 (decisión 4, avisada), y queda «en parte» en I3 y «pendiente» en I5. `MigracionesDeI5Tests`, sin base, no muestra la clave foránea en PostGIS. Dirección: la presidencia ratifica el traslado por asiento y corrige el cotejo. La evidencia queda atada a la corrida de I5.

4. **P2 · «Ni desde el panel» (HC-7.3, `PA:L207`) no tiene caso.** Ancla: README I4, HC-7 «En parte»; I5, punto 1; SALIDA-I4 §3. En todo el compromiso, la cláusula C se cumple sólo por la API, y el panel no esconde las altas al nivel 1. Dirección: queda pendiente de corrida para la presidencia, con Playwright en la imagen oficial ya prevista (carta 026 §2.4). Hasta entonces, la fila dice «por la API».

5. **P2 · Hay anclas de la bitácora en `RG/`** (carta 026, regla 9). Ancla: SALIDA-I4 L34 («NI §4.2… `PA:L207-L208`»); SALIDA de PdC-3 L30 y `PdC3Tests.cs` L24 («NI §6»); `SistemaDesdeCeroTests.cs` L15 («PA, …»); `MatrizDelCompromisoTests.cs` L10 y `PoliticasDeLaMatriz.cs` L9 («CDE §6»). La escritura vio sólo uno. Dirección: en los `.md`, «la definición de terminado del Plan (Anexo B)»; en el código, el comentario sin ancla. La presidencia decide si los `.cs` esperan a la corrida de I5.

6. **P2 · La falla provocada de PdC-1 no separa lo que dice separar (R2).** Ancla: el paso 7 y la última fila de la tabla del README de PdC-1. El rojo previsto viene de `RN99989000`, que la propia prueba escribió en la primera vuelta. Un volumen cargado por un `up` sin pruebas daría verde en `DesdeCero`. Lo que discrimina es el paso 0 y la fecha de los volúmenes (paso 3). PROPUESTA: (a) un `up` sobre un volumen creado antes del inicio, que tiene que dar rojo en el paso 3; o (b) el volumen de `id1-i4` con las imágenes de I5: `initdb` no corre y falta `CatalogoV1`, y eso lo ve `SistemaDesdeCeroTests`. Sigue SIN VERIFICAR.

7. **P3 · SALIDA-I5, paso 3, dice «dentro del sistema levantado»** sin captura del `build` ni del `up`. La ejecución dice que la primera vez fallaron. G2: o se captura, o se quita «levantado».

8. **P3 · I3 copia `ListaDeBacheos.razor`.** Ancla: README I3, «Cómo se compone». Es una excepción declarada al reuso sin copia (decisión 5). Dirección: la presidencia la ratifica, o un componente propio envuelve la lista de EJ-N4.11.

9. **P3 · La suite «con base» de I4 sigue con la cuenta de administración** (90 pruebas; sólo 8 usan `tramos_app`). El despacho, rol 2, dice que «usa la cuenta de la app». Está declarado (decisión 7) y bien dicho en el README. Dirección: ratificarlo.

10. **P3 · HC-5 del caso choca con la semilla.** El km 3,25 con 1,80 m² ya está sembrado. El README lo dice, y la corrida usó el km 3,75. Dirección: una errata del CDE para la cohesión. No se toca ID-1.

11. **G4 · PROPUESTA (se valida con un practicante):** (a) «anillo de claves» sin decir qué es: una oración antes de «una sola sesión para dos servicios», sobre la clave que cifra la cookie; (b) «HC-9.1», «HC-8.3» y «HC-7.3» sin decir que el número es el orden del criterio; (c) «405», «ProblemDetails» e «interceptor», con una oración o un remite a su tema; (d) las tablas del terminado, de 8 a 10 filas: un párrafo de «cómo se lee» una sola vez.

12. **P3 · La pregunta de la escritura** (decisión 1, «¿Va?»): coincido. El «`SALIDA.md`» del rol 4 se lee como referencias coherentes, porque la carta 019 §1.3 impide escribir salidas sin corrida. No hace falta cambio.

**Ausencias (§6).** Las anclas, con `grep -rnE "NI §|\bPA[:,]|\bPC:|CDE §|COH|ART §"` y otro de hosts, turnos y fases, sobre `ID-1-…` (`*.md`, `*.cs`, `*.sh`, `*.psv`, sin `bin`/`obj`), PdC-1 y PdC-3. No revisé los Dockerfile ni el `compose.yaml` línea por línea. Los ` M` de PdC-4 y de `Ejemplos/` son de otras fases.
