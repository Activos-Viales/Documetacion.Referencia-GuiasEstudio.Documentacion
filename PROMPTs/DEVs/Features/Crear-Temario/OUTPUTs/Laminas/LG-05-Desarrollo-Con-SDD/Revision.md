# Revisión · LG-05 2.0, pizarra (carta 018 §3)

Fecha: 2026-12-08 · Revisor de la LG-05 · La revisión de la 1.1 está en `version-1.1/Revision.md`.

**Qué se corrió.** `verificar_lg05.py`, con 8 términos privados pasados por `LG05_PRIVADOS`: **verde en los once controles**. Cobertura: 5 unidades y 16 temas; contraste mínimo de 8,86:1. Además, un `grep` de hosts, IP, rutas y URL en la definición y en el SVG: limpio. La imagen se miró entera y en siete tramos de 1.300 px (`recortes/rev-*`), contra el mapa-simple, la §2 y la §6 del trazado y `ART` §5.5.

**Veredicto.** El molde está: frase del arco, pasos con su pregunta, la caja gris, los ejemplos, las ramas, las notas, malo frente a bueno, las listas y las dos vueltas «se realimenta». No hay nada privado ni ilegible. El verificador da verde aunque haya «qué no es» que no siguen la fuente (H3 y H4): la cobertura controla los ids, no lo que dicen.

**¿Un novato entiende la guía entera de arriba abajo?** En lo grueso, sí. Pero dos cosas lo traban: lee «paso» con dos sentidos (H1), y la flecha central le dice que cada historia produce el mapa, el ciclo y la constitución (H2).

## Hallazgos

**H1 · Dos numeraciones de «paso» (importante).** Los pasos 1 a 5 de la hoja son capítulos. El ciclo también se numera como paso (0 a 4) en tres lugares: la tabla «Paso del ciclo», las ramas «1 · Research» y «2 · Specify», y los ejemplos «está en el paso 2, Specify» y «sigue en 4 · Build: plan». En el Paso 2 de la hoja, el novato lee «paso 2, Specify». *Propuesta:* llamar «fase» a lo del ciclo, como el curso («four phases»), en la tabla, las ramas, los ejemplos y el pie («fase 2 · Specify»).

**H2 · La cadena central mezcla capítulo y porción (importante).** La bajada dice «Cada historia elegida baja a una spec». Su flecha llega a «mapa de la porción», y de ahí sigue: ciclo adoptado → `CLAUDE.md` → research → `spec.md`. Se lee como que cada historia produce el mapa, el ciclo y la constitución. Pero la constitución vale «para todas las porciones» (T-N8.2.1), y el mapa y el ciclo son lo que deja el capítulo (D4). *Propuesta:*
- que la flecha de la bajada llegue a la entrada del ciclo (notas de research o `spec.md`) por un carril;
- en las cajas del mapa y del ciclo, «lo que deja el capítulo», sin flecha de cadena;
- `CLAUDE.md`, como insumo de todas las porciones («una vez por proyecto»).

**H3 · El «No es» de T-N8.1.2 contradice el trazado.** La hoja dice «No es: la deriva (T-N8.4.2)…», que es lo de N8 §4.1. El trazado §2 decide otra cosa: «Su "qué no es" descarta el ciclo, ya leído; la deriva (T-N8.4.2) va sólo como remisión». *Propuesta:* «No es: el ciclo (T-N8.1.3): el ciclo da el orden, no cuánto vive la spec», más la pastilla «→ paso 5, T-N8.4.2».

**H4 · La guía de T-N8.2.1 cambia la fuente.** `ART:L1142` dice: «¿esta regla vale para todas las porciones, o sólo para una fase?». La hoja dice «…o sólo para una?», y el malo es «es de una spec». En la fuente, el contraste es constitución frente a skill: «Lo que se necesita a veces va a una skill». *Propuesta:* la pregunta literal, y un malo de fase, ILUSTRATIVO, por ejemplo «Al especificar, usar la plantilla de spec»: va a una skill de especificar. El contraste con la spec ya está en el «No es».

**H5 · El Paso 2 no tiene ejemplo del caso vial.** A la derecha sólo está RF-014, que es de reserva de salas (EJ-N8.1), y la carta 018 §1.2 pide un ejemplo vial. *Propuesta:* sumar, ILUSTRATIVO, la porción E1 pedida de tres formas: pedido suelto («agregá el alta de tramos»), cascada (todo el sistema especificado al inicio) y SDD (spec de RF-TRA-01 antes del código). RF-014 queda como «el patrón, en otro dominio».

**H6 · La banda dice «igual que el mapa-simple» pero numera como la guía 3.** Usa el 9 para «Período (Sprint)», y en el mapa-simple el paso 9 es el Sprint Goal. Salta del 6 al 9 sin aviso, y la última caja no lleva número (es la 10–11 de LG-03). *Propuesta:* «(numeración de la guía 3)» en el título de la banda, «10–11» en la última caja y una nota chica: «7 y 8, tareas y Product Backlog: → guía 3».

**H7 · Siglas sin glosa.** Quedan sin explicar:
- «L-2» (T-N8.3.3);
- «(C4)» (ejemplo del Paso 3);
- «contraste con B» y «con B y con C» (Paso 2 y Paso 5);
- «de la etapa 4» (nota del Paso 2).

El pie no las glosa (D9). *Propuesta:* reescribir en llano («regla del temario: datos inventados», «contexto C4: la superficie») y sumar al pie «B = línea tradicional · C = con SDD».

**H8 · La nota SIN VERIFICAR de Clarify omite OpenCode.** El trazado §9.1, punto 4, dice: «Si OpenCode corre con el servidor Ollama local y con qué calidad para Clarify». La hoja dice: «…y si corre con el servidor Ollama local», con Clarify como sujeto. *Propuesta:* «Cómo corre Clarify en Spec Kit, y si OpenCode corre con el servidor Ollama local».

**H9 · Huecos que cortan el recorrido (menor).** En el Paso 1, la columna izquierda queda vacía unos 330 px, entre «Los dos niveles» y T-N8.0.3 (y ≈ 1.860–2.190), porque la fila espera a la tabla de la derecha. Pasa algo parecido a la derecha del Paso 2. *Propuesta:* partir la fila de modo que T-N8.0.3 suba, o bajar la tabla a la fila siguiente.

**H10 · La caja «spec actualizada» empieza con «- o un ítem nuevo…» (menor).** Le falta el primer término. `ART` §5.5.1, fila «Volver», dice: «Backlog vivo: spec corregida o ítem nuevo». *Propuesta:* «- la spec corregida · - o un ítem nuevo del backlog · - o la constitución o la skill, corregidas».

## Lo que está bien y no se toca

- La cobertura y el orden de lectura (T-N8.1.3 antes de T-N8.1.2, y T-N8.4.3 antes de T-N8.4.2).
- El bloque de la guía 2 sin id.
- Las pastillas «Persona» y «Asistente», con el texto de `ART` §5.5.1.
- Las citas del curso y de Böckeler, que tienen fuente en N8 §4.1 y §4.3.
- La rama de 8 h (`ART` U-N6.1).
- El E2 que reutiliza el tramo (N8 §4.4).
- El rótulo de la carta 018 §3.
- Lo privado: limpio.
