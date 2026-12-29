Método: mesa de escritura (carta 019 §2.3; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T12:3x-03:00
Quién: mesa de escritura de U-N5.2 (fase 1149). Voces: V-QA, V-EDM, V-ACA, V-NOV

# U-N5.2 · Escritura

**Caracteres (`wc -m`).** Apertura 2.758 · T-N5.2.1 21.775 · T-N5.2.2 18.293 · T-N5.2.3 11.598 · total 54.424. Las tres, dentro de 11.000 a 26.000 (línea 13). T-N5.2.3 queda cerca del piso: su ejemplo está A CONSTRUIR y no lleva código.

**Lo que `PL` no resolvió.**
- Ejemplo AC con `SALIDA.md` y sin commit: «Dónde» lleva la carpeta y la fecha de la corrida, y la revisión va en `<!-- etapa 6 -->`, como U-N1.5.
- Archivo de un paso anterior que la falla provocada cambia (`Tramo.cs` de EJ-N3.16): va la línea de la regla y la falla como `diff`, con su ruta (línea 2), no entero; se escribió entero en U-N1.4.
- Sección sin pregunta propia que reusa una pregunta de otra sección (T-N5.2.3): «Pregunta: la de T-N5.2.1», aplicada a permisos.

**V-NOV.** Marcó «doble» antes de «stub, fake y mock»: T-N5.2.2 abre con el doble. «SUT»: se escribe «sistema bajo prueba» y se glosa al citar `TUA` §5.2. «Colaborador», «costura» y NUnit, en una frase. Lo que llama «mock» a todo: se resolvió con la tabla de los tres dobles de EJ-N1.13 y la nota de Microsoft sobre la terminología. Declarado: «reclamo» (claim) se usa sin definir; lo define la guía 1 (U-N3.4).

**Decisiones técnicas (se avisan).**
1. EJ-N1.13 (E, guía 1) entra en T-N5.2.2 como ejemplo de otra guía (PL §5.1): el TR §4 pone allí la clasificación de sus dobles. Clasificación según Meszaros vía Fowler: `FakeConsultaDeRutas` = stub; `FakeTramoRepository` = fake; `FakeUnidadDeTrabajo` = spy. Ninguno es mock.
2. T-N5.2.3: la unitaria de autorización se acota a decisiones con lógica (manejador); las políticas declaradas se prueban en proceso. Rotulado «criterio de esta guía». Candidato para el AC: `MismaZonaHandler` de EJ-N3.12 (regla ILUSTRATIVA). Sin código ni salida: SIN VERIFICAR hasta construirlo. Afirmación de ausencia con su búsqueda escrita en la parte 4 (carta 019 §6).
3. `TUA` §5.2 cita `Navegador.Vueltas`; el código en `59399ba` dice `GoBackCount` (línea 27). Se citó el código, no `TUA`.
4. Versiones: NUnit 4.3.2, adaptador 5.0.0 y Test.Sdk 17.14.0, completas una vez en T-N5.2.1; NUnit 5.0.0 nombrada como salto mayor no corrido (P-ENM-A.3).
5. Nombres de prueba en español con guiones bajos frente a la forma de tres partes de Microsoft: rotulado «criterio de esta guía».

**Investigación propia.** 0 búsquedas y 3 páginas, abiertas el 2026-12-09: Fowler, *Mocks Aren't Stubs* (definiciones y verificación de comportamiento); Microsoft Learn, *Best practices for writing unit tests* (AAA, terminología, nombres, una acción, sin lógica); API `AuthorizationHandlerContext` (descripción, constructor, `HasSucceeded`, `Succeed`). Las citas de `TUA` y `PAN` se leyeron en el clon, revisión `82b2fe1`.

**Para la presidencia.** La revisión de EJ-N5.7 se suma con el commit de `RG/`.
