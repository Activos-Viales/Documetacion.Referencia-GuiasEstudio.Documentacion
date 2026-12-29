# 02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md · revisión (unidad 1, fase 1160)

Voces: un revisor de la especialidad (temario y caso) que no escribió, V-EDL y V-NOV. Cubre G1 y G3, y G4 como lectura crítica. El umbral es PROPUESTA (PP-2). Sin cómputo.

**R2: qué conjunto malo pasaría.** Uno con ids que existen, pero puestos en la fila equivocada, pasa el `grep` de los ids. Por eso no me quedé con comprobar que los ids existan: recalculé las filas.
- Saqué la columna «Foco · esc.» / «Esc.» de las 91 unidades de `ART` §5 (`grep '^| U-N'` de L590 a L1360).
- Las comparé fila por fila con las tablas por escenario y por contexto.
- Para la guía 5 usé las cabeceras de sus capítulos («Escenarios: E1» y «E1, E2») y `TR-G5` L64, que confirma la decisión avisada: «E7 sale de las unidades».

**Lo que comprobé y está bien:**
- **Las filas:** E1 a E7 y C1 a C5 coinciden con `ART`, unidad por unidad. Las excepciones son la guía 5, por el rediseño, y U-N7.3 en E2, que entra por el incremento I3 y así lo dice el texto. CTX-EXISTENTE abarca la guía 6 entera (`ART` L180; marco §3).
- **«Por dónde entro»:** sigue la tabla de incrementos del marco §5.
- **La ausencia de E6:** «la única que lo nombra» resiste. U-N9.5 es la única unidad con E6.
- **Los artefactos:** los títulos de los 27 T- citados corresponden a lo que se produce. La fila de OpenAPI tiene uso real en U-N8.3 y U-N8.4 (7 menciones cada una). Las plantillas citadas existen en `BR/Guias/*/Plantillas/`. Las ausencias del diccionario y del catálogo salen de `Caso-De-Estudio.md` §7.
- **Los ids:** 105 ids, todos escritos con su `<a id>`, salvo U-N13.8, que lleva `<!-- etapa 6: sin escribir -->` en sus 4 apariciones (4 de 4).
- **Anclas y bitácora:** las anclas `ea-*` y las del marco existen. Fuera de los comentarios no hay lenguaje de la bitácora.
- **El largo:** 22.488 caracteres.

## Hallazgos

**EA-1 · P2 · G3 · §1, E1 (tabla, L41-L49).** Falta la guía 7.
- `ART` §2.1 (L162) pone en E1 «N13 (los tramos que baja la app)». La nota de escritura dice que los núcleos salen de §2.1.
- T-N13.1.1 lleva «Escenarios: E5, E2, E1», y U-N13.1 L90 dice: «La app sólo baja los tramos para que la cuadrilla elija dónde está».

Lo mismo en E4: la tabla da sólo U-N13.7, pero U-N13.3 y U-N13.4 tienen temas con «E5, E4».

*Dirección:* sumar a E1 una fila «7 · Aplicaciones móviles | [T-N13.1.1]: la app baja los tramos; el alta sigue en el panel». En E4, sumar U-N13.3 y U-N13.4 por sus temas, o decir que la tabla va por unidad.

**EA-2 · P2 · G3 · L17.** «Las guías 4, 5 y 6 van completas en cualquier ruta que las use» no tiene ancla, y no vale para RL-4.
- `PLAN` §4.4: «Si la PPS toma la línea C, se recomiendan U-N8.0, T-N8.2.2 y T-N8.4.1, con U-N11.1 a U-N11.3».
- `ART` §4.3.3, «Ruta C»: de la guía 4 entran sólo U-N11.1 a U-N11.3.

No encontré ninguna fuente que la sostenga (`grep -i 'complet\|enteras'` en `ART` y en `PLAN` §4.3-§4.4). *Dirección:* sacar la oración, o limitarla a RL-1 a RL-3 y remitir a `Rutas-De-Lectura.md`.

**EA-3 · P3 · G3 · §2, C1, «Qué cambia».** El texto dice «El camino de la historia al código», y el marco §3 dice «El camino del problema al código». Después del rediseño, la guía 5 parte de una funcionalidad y no de una historia, así que «historia» no vale para C. *Dirección:* copiar el texto del marco.

**EA-4 · P3 · G3 · §3, fila «Las épicas y las historias».** Las épicas las enseña T-N7.3.1, «Épica», que está escrita. La fila remite sólo a T-N7.3.3 y T-N7.3.4. *Dirección:* sumar T-N7.3.1.

**EA-5 · P3 · G4/UX · «Por dónde entro» de E1 (L39).** Lista 12 unidades y cierra con «Antes, I0 e I1». El lector no sabe qué abrir primero, y lo que de verdad va primero aparece al final. *Dirección:* empezar por «Si el proyecto no existe todavía, I0 e I1», y después nombrar una sola unidad de entrada, U-N1.4, «lo que es verdad del tramo», con el resto en orden. Lo mismo, más liviano, en E3 y E4.

**EA-6 · P3 · Profile, «Interconectado» · toda la página.** U-N1.8 y U-N3.7 («lo que no hace falta todavía») no figuran en ninguna tabla, porque no tienen escenario (`ART`: «sin escenario propio» y «sin escenario»). El Profile pide que «ningún documento queda[e] huérfano del mapa conceptual». *Dirección:* una línea al final de §1: «Sin escenario: U-N1.8 y U-N3.7, que dicen qué se deja para más adelante».

**EA-7 · P3 · Profile, «Diagramas típicos» · §1.** El Profile pide un diagrama de la «relación entre escenarios y artefactos», como código. *Dirección (propuesta):* un mermaid chico con E7 → E1 → E2 → E4, más E3 (I6) y E5/E6 (X), con el incremento sobre cada flecha, como el del marco §5. No reemplaza las tablas.

## Quedan para la presidencia
- Que U-N8.2 tenga C4 «sin verificar contra el rediseño» es de la errata 2.1.3. Lo dice la nota de escritura, y no lo repito como hallazgo.
