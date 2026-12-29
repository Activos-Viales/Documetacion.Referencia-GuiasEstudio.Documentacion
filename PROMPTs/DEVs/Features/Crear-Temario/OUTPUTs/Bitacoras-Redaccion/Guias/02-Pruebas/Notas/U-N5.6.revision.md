Método: mesa de revisión (carta 019 §2.4; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T12:5x-03:00
Quién: revisión de U-N5.6 (fase 1149). Voces: V-QA (no escribió), V-EDL, V-NOV

# U-N5.6 · Revisión

**Contraste.** Los 10 bloques de código de EJ-N5.9 que el texto da como archivos coinciden con los del ejemplo (`diff`, 10 de 10). Las 11 salidas pegadas salen, línea por línea, de `SALIDA.md` y de los dos informes. `TCS` L42, L44, L61, L108, L119, L121, L425 y L492-L494, `TPL` L48 y `E2E-04` en `82b2fe1`, sin cambios locales: las citas son literales. Plan y glosario, literales. `criterios.psv` = `Caso-De-Estudio.md` §3.2. Scrum Guide abierta con `curl` el 2026-12-09: las dos citas son literales. `VIS`: `LD/` es público. Profile y `PL` §9. **Sin P0.**

**Antes:** apertura 3.639 · T-N5.6.1 37.616 · T-N5.6.2 10.742 · T-N5.6.3 15.074 · T-N5.6.4 29.699.

## Hallazgos

**H1 · P1 · L115 (frente a L53-L55).** TC-201 cubre «todo» HC-2.1 y sólo mira el 201 y el 200 de la consulta: `Alta_valida_201_…` imprime los campos y no los compara. Es lo que la sección llama «parte». *Dirección:* «parte: no mira lo consultado» y un caso nuevo en `AltaDeTramoCriteriosTests` (**pendiente de corrida**: el informe cambia). Si no, justificarlo en el texto.

**H2 · P1 · L1132; L751-L790; `SALIDA.md`:17.** `compose.yaml` no pasa `VERSION_DEL_CODIGO`. Con la orden del lector, el informe dice «sin dato» y cae en su propio antipatrón (L1183). El «23a8c99, con EJ-N5.9 sin confirmar» salió de un *override* que no está en `RG/`: el contenedor montó `/src` en sólo lectura y copió a `/tmp/w`. Así, el compose publicado no corrió tal cual. *Dirección:* sumar la variable al compose y a `.env.example` (o `VERSION_DEL_CODIGO=$(git rev-parse --short HEAD)` en la orden) y volver a correr con el compose publicado (**pendiente de corrida**).

**H3 · P2 · L124, L139.** HC-2.4 (el borde) y HC-5.3 (el área negativa) dicen «el sistema la rechaza», y quedan «todo» sólo con unitarias de Domain. La regla «todo» no dice nada del nivel. *Dirección:* una frase, como criterio de esta guía: una unitaria cubre «todo» si el «entonces» no nombra lo que ve el cliente. Remitir a [T-N5.1.4].

**H4 · P2 · L43.** U-N5.1:L37 define «caso de prueba» como el método `[Test]`, y aquí es el `TC-` (`TCS` L44). Al glosario común no pueden ir las dos definiciones. *Dirección:* para la presidencia o la cohesión: que U-N5.1 diga «prueba» (método) y deje «caso» para el `TC-`.

**H5 · P2 · L77, L309-L327, L587-L593, L1092.** Las fallas B (T-N5.6.1) y C (T-N5.6.3) se mandan reproducir antes de la corrida, que está en T-N5.6.4. C no dice que corre en el contenedor. La orden `docker compose run --rm pruebas bash` no está en `SALIDA.md` (026, línea 11). A y B no necesitan la base. *Dirección:* en el primer «Dónde» de EJ-N5.9, una línea: «primero la corrida de T-N5.6.4». C, con su contexto. La terminal en el contenedor, SIN VERIFICAR o corrida.

**H6 · P2 · L459 (L452).** La pregunta «¿qué acto aparece que el pedido no nombraba?» no tiene respuesta: la fila de P4 da precondiciones que HC-5 ya nombra («un tramo que ya existe»).  *Dirección:* preguntar «¿qué precondición aparece, y de qué historia sale?», o nombrar el acto con su fuente.

**H7 · P3 · L8 frente a L63, L549 y L729.** La apertura dice que de los contextos «lo cambia sólo C1», y las tablas usan C4 y C3. *Dirección:* «C1 sobre todo; C3 y C4 en filas puntuales».

**H8 · P3 · L539.** Las citas de Scrum van en inglés y sin traducción, para un lector novato. *Dirección:* traducir y dejar el original al lado, o en el anexo.

**H9 · P3 · L571-L576 frente a L685.** `Definicion-De-Terminado.md` parafrasea el Plan: «expuesta en la API» por «interfaz de programación», y se pierden «lo que se demuestra» y «(Anexo D.3)». Su propia lista pide «el texto de la definición acordada». La fila 2 da «Cumple» con las reglas en Domain y el Plan dice «capa de aplicación» (como U-N5.2, H10). *Dirección:* el texto literal y una frase sobre Domain (el archivo de `RG/` cambia sin corrida).

**H10 · P3 · L366-L388.** El anexo comenta sólo los campos del caso. Quedan sin comentar las secciones 1 a 4 de la plantilla y «Notas», que suma sin declararlo como campo propio (`TR` §5). *Dirección:* una fila por sección, y «Notas» como criterio de esta guía.

**H11 · P3 · L1166.** La pista lleva a `TCS` §4.4, que el capítulo no presenta. *Dirección:* una frase de §4.4 en la parte 1 o en la 2 de T-N5.6.4: «se automatiza lo que se repite en cada versión y se juzga mecánicamente».

**H12 · P3 · L23; L397.** «Construido y corrido el 2026-12-09» es historia del ejemplo (026, línea 8). Las fechas de NuGet dicen «Consultadas el 2026-12-09», pero vienen de la sonda y de U-N5.5, no de esta escritura. *Dirección:* «EJ-N5.9 (AC)», y la procedencia de las fechas en las notas.

## G1, G2 y G4

**G1.** Pasa: apertura con «De qué va», cabeceras, siete partes, «qué no es» con vecino y siete filas. T-N5.6.1 y T-N5.6.2 siguen `ART:L932-L933`. Forma: H7, H10 y H12. Sin mermaid: un flujo criterio → caso → informe → terminado ayudaría.

**G2.** Pasa EJ-N5.9, con `SALIDA.md`. EJ-N5.6 es E, con ruta y revisión. EJ-N5.10 se nombra como AC de T-N5.7.2 y no se da por corrido. Falla la reproducibilidad del informe (H2). `--filter "Historia=HC-2"` queda SIN VERIFICAR, como corresponde.

**G4** (lectura crítica, umbral PROPUESTA, PP-2):
- La pregunta de T-N5.6.3 identifica terminado frente a «compila y pasa» y frente a aceptado, pero sólo con el «qué no es». Sola, un novato contesta «cuando cumple los criterios».
- La de T-N5.6.4 discrimina por «al cerrar el compromiso»; la del vínculo identifica la trazabilidad sin nombrarla.

**Pistas y órdenes** (026, líneas 10 y 11). Las 23 preguntas traen pista; H6 y H11 corrigen dos. Las órdenes de la corrida y de A, B y C salen de `SALIDA.md`; la de la terminal, no (H5).

**Largo** (026, línea 13). T-N5.6.1 pasa de 30.000 (señalado); T-N5.6.2, bajo 11.000, con motivo.

**Investigación propia.** 0 búsquedas; 1 página (Scrum Guide).
