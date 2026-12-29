Método: mesa de revisión (carta 019 §2.4; despacho 1153, decisiones 1 a 17; carta 026 §3)
Fecha-hora: 2026-12-09T17:1x-03:00 · Quién: revisión de U-N8.3, fase 1153, tramo 2. Voces: revisor SDD (no escribió), V-EDL, V-NOV

# U-N8.3 · Revisión

**Contraste.** Citas de `SK`, en el clon `v1.4.9` (`37ab63b`): literales y en su línea. Iguales a `RG/` las tareas T028, T061, T066 y T080, CHK017 y CHK027, las filas III, IV y VII del chequeo, la fila C1 de `analyze-1.md` y las fases de `tasks.md`. Cuentas de los informes de analyze: 1/3/9/10 y 1/3/8/12. Releídas en sus fuentes: `PC:L232`, `PA:L239`, `PA:L280`, `T-N5.8.2`, `mr-escenarios`; Asana y Böckeler en los textos que bajó `IS` (no en la página). Sin hosts ni secretos en el texto; el Plan se cita bajo la regla de la carta 019 §5. **Sin P0.**

**Plantillas.** `Plantilla-Plan.md` y `Plantilla-Tasks.md` ya existían (escritura, 16:53): el bloque copiado da `diff` vacío contra `templates/*-template.md` de `v1.4.9`, y el MIT del pie, contra `LICENSE`. No las reescribí.

## Hallazgos

1. **P1 · L453 y L486 · Salida de converge predicha.** «converge los va a devolver como tareas» y «para que converge los encuentre»: el tramo 3 no corrió, y CO1 (el 403 que el contrato no declara) o CO3 (el SDK fuera de contenedor) pueden no ser «unbuilt work» para `converge.md`. Dirección: decirlo como lo que la persona espera, que se comprueba en [T-N8.4.4](#t-n8-4-4); hasta entonces, SIN VERIFICAR.
2. **P1 · L281-L286 · La cuenta de criterios no está en ninguna `SALIDA.md`** (escritura, d. 2). La repetí sobre `RG/…/EJ-N8.8…/tasks.md` el 9/12: da 24. Dirección: dejar el texto; pendiente para la presidencia, sumar orden y salida a `SALIDA.md` §4 de EJ-N8.8, con fecha (`PL` §5.2, M3).
3. **P2 · L592 · Las 20 llamadas a `dotnet`.** `sesiones/SK-8-implement.txt` no las sostiene: trae 24 intentos, 6 rechazados por permisos (L29, L32, L135, L137, L355, L357), y 17 corridas: 4 `build`, 7 `test`, 3 de migración, 3 de consulta o restauración. Dirección: quitar el desglose y dejar los 4 `build` y el error del primero; o lo recuenta la presidencia con el registro del envoltorio.
4. **P2 · L606-L616 · La orden de la falla provocada no es la que corrió.** En la sesión (L362) el filtro trae un término más del entorno de la corrida y `| head -20`; `SALIDA.md` §2 avisa sólo las dos líneas quitadas. Dirección: «la orden, sin el filtro del entorno de esta corrida». Para la presidencia: esa palabra de la bitácora quedó en `sesiones/SK-8-implement.txt:362`, contra el despacho («En RG/ no va nada de la bitácora»).
5. **P2 · L694 contra L618 · «10 y 39 de integración».** El mismo capítulo dice que las de integración son 36; `WebAPI.Tests` suma contrato y referencias (`SALIDA.md` §1). Dirección: «10 y 39 en los proyectos de integración; 36 tocan la base».
6. **P2 · L547 · Ausencia mal acotada** (carta 019 §6). «"read-only" aparece sólo para las marcas de las listas de control»: en `agentic-sdd.md:115` describe también a analyze. Dirección: «en lo que toca a implement, "read-only" aparece sólo…».
7. **P2 · L368-L374 · G4, lectura crítica (PROPUESTA, PP-2; no aprueba ni rechaza).** Con el término tapado, «¿la spec está completa…?» la puede contestar un novato con «clarify» (SK-3: «¿Qué quedó sin decidir en la spec antes de planificar?»). El bloque no nombra a clarify, y «Gratis» no es un concepto vecino (G1). Dirección: sin tocar la pregunta (`RN8`), sumar «Qué no es: clarify», que le pregunta al autor y escribe la respuesta en la spec; estas dos revisan, no deciden.
   Las otras nueve identificadoras discriminan. La de L57 tiene un vecino, analyze, que el «qué no es» de L62 ya separa.
8. **P2 · L435 · Paso sin orden** (carta 026 §3.11). «se las pasó al agente»: la consigna está en `SALIDA.md` §6 y dice «no lo tenés, así que guiate por los identificadores», que es la causa de la decisión 6. Dirección: transcribirla en la parte 4 y, en la parte 6, poner como buena la que pasa el informe.
9. **P3 · L28 · El diagrama contradice «primero la spec».** La vuelta de analyze va sólo a SK-4 (plan), y el texto manda corregir en el paso dueño, empezando por la spec (L389, L493). Dirección: la flecha a la spec, o el rótulo «a la spec, al plan o a las tareas».
10. **P3 · L248, L408 y L573 · Frase trunca** (V-EDL): «Las de los ejemplos del capítulo.». Dirección: «Versiones y entorno: los de los ejemplos del capítulo ([T-N8.3.1](#t-n8-3-1), parte 4)».
11. **P3 · L546, L647 y L697 · «interactividad global»** (V-NOV). Está en la prosa, no dentro de una cita, y el novato no la conoce. Dirección: una frase, que diga que el modo interactivo se fija una vez para todo el panel y no página por página, y la remisión a la guía 1 (Interactive Server).
12. **P3 · L196 y L349 · Ruta de las plantillas.** El texto cita la ruta de `RG/` (`TR5` §5), y los archivos están en `BR/…/Plantillas/`. Dirección: no se toca el texto. Para la presidencia: copiarlas a esa ruta al publicar.

## G1 y G2 (`PL` §9)

- **G1:** pasa, salvo el hallazgo 7. Están las siete partes, la cabecera con el paso (PL-7), «E3 a E7 · No aplica» con su motivo, un artefacto que lleva a la pregunta siguiente y las preguntas guía con su pista.
- **G2:** pasa, salvo los hallazgos 1, 2 y 4. Los dos ejemplos tienen `SALIDA.md`, con versiones y digest. ILUSTRATIVO va marcado (las decisiones, los valores de la base), y SIN VERIFICAR va una vez (L229).
- Converge no aparece como «verifica» ni «valida», y en el texto no hay «asistente» ni «SDD estándar».

**No busqué** en la web (R1): el dominio es el de `IS`, y no armé ninguna métrica nueva.
