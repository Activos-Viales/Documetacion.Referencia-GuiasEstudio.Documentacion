Método: mesa de revisión (carta 019 §2.4; despacho 1153, decisiones 1 a 17; carta 026 §3)
Fecha-hora: 2026-12-09T16:3x-03:00 · Quién: revisión de U-N8.2, fase 1153. Voces: revisor SDD (no escribió), V-EDL, V-NOV

# U-N8.2 · Revisión

**Contraste.** Las citas de `SK`, cotejadas en el clon `v1.4.9` (`37ab63b`, público por `ls-remote`), son literales. Los bloques pegados son iguales a `RG/` (`diff` vacío), y las medidas de EJ-N8.6 dan lo mismo. Sin secretos ni hosts en los ejemplos. Se aplicaron `VIS`, el Profile y `PL` §9. **Sin P0.** «Estándar»: 0. Caracteres antes: 2.671 / 16.254 / 16.231 / 16.192 (51.348).

## Hallazgos

1. **P1 · L382, L473 y L507 · Clarify «busca lo supuesto».** EJ-N8.7 no lo demuestra: las reglas cayeron por las respuestas, que salen de la hoja, y por la consigna: «Si un supuesto de la spec contradice esas respuestas, tratalo como una pregunta más» (L444). `clarify.md` pregunta sólo por lo que su revisión marca «Partial» o «Missing» (L73 y L125), y una regla dicha con firmeza («hasta 20 caracteres») no está en ese caso. Dirección: en el ejemplo, la corrección la trajo la persona con la hoja; que clarify la pregunte solo, SIN VERIFICAR. Ajustar el punto clave. Pendiente de corrida (opcional): clarify sin esa instrucción.
2. **P2 · L399, L407, L476 y L483 · La lista de control, de 16 a 13.** Se desmarcaron tres ítems y el texto nombra dos. Dos («No implementation details…») marcan los códigos 201 a 422 que metieron las respuestas 7 y 8; sólo el tercero, los pendientes («Lo pediste vos, pero la nota de excepción del checklist sólo cubre PostGIS», `SALIDA.md` §2). La pista de L483 lleva a «no empeoró». Dirección: nombrar los tres; decide la persona: excepción anotada, como PostGIS, o los códigos al contrato del plan (T-N8.3.1; criterio de esta guía, `agentic-sdd.md:53`). Pista de L485: la hoja ya responde («Una regla del alta responde 422, y la forma del pedido, 400», HC-2; la superficie va al contrato, con 400, diccionario §4.3).
3. **P2 · L474 y L521 · Los FR que cambió clarify.** Incompleta: el `diff` da también `FR-001`, `FR-003`, `FR-009`, `FR-014` y `FR-015`; los dos últimos son de pruebas. Dirección: listarlos o «entre otros», y decir que el cambio llegó a las pruebas (par de L501).
4. **P2 · L460-L470 · `git diff --stat HEAD~1 HEAD`.** Supone commits tras SK-2 y SK-3 que el texto no pide: el lector no obtiene esa salida. Dirección: la orden de commit de cada paso en `SALIDA.md` (hoy falta: pendiente de corrida), o el `diff -u` del `README.md` con su salida.
5. **P2 · L222 y L224 · Cuándo marca `[NEEDS CLARIFICATION]`.** `specify.md:128-131` pone tres condiciones juntas: que cambie mucho el alcance o la experiencia, que haya varias lecturas razonables y que no haya un valor por defecto razonable. La seguridad es orden de prioridad (L133), no condición. Dirección: corregir y citar.
6. **P2 · L232, L338 y L343 · «Las pruebas se piden en la frase, o no aparecen».** `templates/commands/tasks.md:148` agrega «or if user requests TDD approach». Dirección: citarla y decir «en la spec, o como TDD al pedir las tareas». Es lo mismo que el hallazgo 3 de U-N8.1: va a la cohesión.
7. **P2 · L232 · SIN VERIFICAR «hasta EJ-N8.9».** La cadena no lo mide: su spec pide las pruebas, y las tareas salen de EJ-N8.8. Dirección: SIN VERIFICAR con lo que falta, SK-4 a SK-6 sobre `version-mala/`. Pendiente de corrida; la presidencia ajusta `TR5` §9.1.2.
8. **P2 · G4, lectura crítica (PROPUESTA; no aprueba ni rechaza).**
   - T-N8.2.1, L46: «en toda sesión, sin que se las repitan» describe el mecanismo de memoria. Quien viene de la guía 4 responde `CLAUDE.md` (`ART:L1050`). La de SK-1 en `TR5` §6 («¿Qué principios valen para todas las funcionalidades…?») discrimina mejor. A la presidencia: es de `ART`.
   - T-N8.2.2, L208-L210: la definición de «requisito funcional», justo antes de la pregunta, también la responde. Dirección: mover los términos de apoyo después de la respuesta, o sumar un «qué no es: un requisito suelto».
   - T-N8.2.3, L386: «¿quién lo detecta?» lo responden también las marcas de specify. Sumar ese vecino.
   - Segundo bloque de T-N8.2.1, L55: el escenario «dado, cuando, entonces» también responde. Sumar ese vecino.
9. **P3 · L59 · «cada principio trae viñetas con DEBE».** DEBE aparece sólo en I, III, IV y IX, y en «Governance». Dirección: «viñetas declarativas (DEBE en I, III, IV y IX) y "Razón:"».
10. **P3 · L234 y L299 · La precisión de SK-2.** El informe lista seis decisiones; cuatro no salen del caso. La cita de FR-015 corta «y la constitución (principios V y VI) lo fija» (`requirements.md:34-36`): conservarla o marcar el corte (M6).
11. **P3 · Forma, V-EDL y V-NOV.**
    - L128-L130, L156 y L159: «confirmar» quiere decir verificar y también hacer commit, a tres líneas de distancia. Para el commit, «incluir en el commit». L130-L131 son historia de la corrida (carta 026, regla 8): dejar sólo la lección.
    - L392: «Checklist (SK-5)» se confunde con la lista que deja specify (`checklists/requirements.md`): una línea que las separe.
    - La cabecera dice «Escenarios: E1», pero la parte 3 da contenido en E2 (L71, L243 y L408), y `TR5` §1 da E2 sólo a U-N8.3 y U-N8.4. Dirección: «E2 · No aplica aquí», con la remisión. «Lo trata U-N8.4» (L71, la enmienda) se coteja en la cohesión.
12. **P3 · Fuentes (L532).** Faltan `clarify.md:130` y `:141` («hasta cinco», «de a una»), y L73 y L125 si se aplica el 1.

**V-NOV.** «PR» (L322), sin glosa. Mermaid L20-L27: leído, no renderizado.

## Plantilla-Spec (escrita por esta mesa sobre el borrador de la escritura; decisión 9)

Bloque igual a `spec-template.md` `v1.4.9` y aviso igual a `LICENSE` (`diff` vacío). Cambios:
- `[NEEDS CLARIFICATION]`: las tres condiciones de `specify.md:128-131` (hallazgo 5);
- las pruebas: se suma `tasks.md:148`, con TDD (hallazgo 6);
- `Assumptions`: la cita, ahora literal;
- «inventadas» pasa a «que no salen del caso»;
- la fecha de consulta.

Caracteres: 12.448 → 13.016 (+4,6 %); nada quitado.
