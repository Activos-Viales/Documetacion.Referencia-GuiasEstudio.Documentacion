## Qué se publica

La versión 0.5.0 de las guías de estudio, escrita sobre el temario 2.3 (detalle en la entrada 0.5.0 del `CHANGELOG.md`):

- **El nombre «SDD ágil».** La variante de la guía 5 se llama «SDD ágil», y ya no «SDD continuo»: en la guía 5, en la lámina LG-05, en el README y en la Presentación 001. Donde la variante se presenta, una línea explica el nombre: los agentes que intervienen trabajan con métodos ágiles (Scrum, backlog y sprints), aunque el flujo arma la especificación entera antes de codificar; no quiere decir que Spec Kit no sea ágil.
- **Complemento · CDD.** `Guias/Complemento-CDD/Complemento-CDD.md`, una consulta opcional, fuera de la ruta obligatoria, para comparar maneras de especificar con agentes; el núcleo sigue siendo SDD con Spec Kit (guías 5 y 8). Tres unidades y nueve temas (U-N15.1 a U-N15.3): qué es CDD y qué problema ataca; cómo trabaja (el corpus, las parcelas, las decisiones K0 a K3 y su ciclo); y un mismo pedido vial especificado de cuatro maneras (tradicional, SDD con Spec Kit, SDD ágil y CDD), con una tabla comparativa. Opcional en todo para la PPS, sin lámina propia (cita la LG-05E y la LG-05) y sin ejemplos de código.
- **Glosario.** CDD, corpus, fuente citada, K0 a K3, lazo, ola, parcela, planteo y SDD ágil.
- **Preguntas de consulta.** CON-13 y CON-14, que llevan al complemento.
- **Rutas de lectura.** Son siete. La nueva, RL-7 · Entity Framework y Clean, para quien viene a ver esos dos temas sin el recorrido entero. RL-2 y la ruta de la PPS nombran el complemento como consulta opcional; ninguna ruta lo pide.
- **Temario 2.3.** 101 unidades y 356 temas (antes, 98 y 347).

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`1c4fb38`):

- los nueve verificadores del material, en verde;
- el mensaje de commit nuevo, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- las 3 imágenes cambiadas, abiertas enteras: láminas de diagrama que dicen «SDD ágil», sin capturas de teléfono, cuentas, redes ni datos del equipo;
- los 17 archivos agregados o cambiados, ninguno de más de 50 MB (el mayor tiene 5,88 MB);
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.5.0 (temario 2.3);
- las 373 líneas nuevas contra la misma lista: sin nombres de personas, sin direcciones nuevas y sin enlaces a repositorios privados; «SDD continuo» queda sólo en el CHANGELOG, como historia.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
