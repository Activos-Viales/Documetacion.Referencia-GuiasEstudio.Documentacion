# Hallazgos: las dos aristas por especificación (2026-12-20)

Fuente: origin/main, temario (00-Temario/README.md) y Guias/03. «Escribir» = redactar; «Leer» = leer la de otro y llevarla al código.

| Especificación | Escribir | Leer → código |
|---|---|---|
| Historia y criterios | T-N7.3.3, T-N7.3.4 | T-N7.4.2 (tareas por capa), T-N1.9.4, T-N5.6.1 |
| Regla de negocio | falta (diccionario v1 «A CONSTRUIR en T3», T-N1.4.2) | U-N1.4, T-N1.4.3, T-N4.3.3 |
| Caso de uso (texto) | falta (U-N7.9 sólo propuesta) | parcial: U-N1.5, T-N1.9.4 (parten de la historia o del código clásico) |
| Contrato de la API | parcial: T-N3.2.3 (en C «la spec lo contiene antes», sin ejercicio) | falta: U-N3.2 publica desde el código |
| Plan y caso de prueba | U-N5.7, T-N5.6.2 | U-N5.6, U-N5.2 |
| spec.md | U-N8.2, T-N8.2.2 | U-N8.3 |
| plan.md, tasks.md | parcial: los deriva el agente (T-N8.3.1, T-N8.3.2) | T-N8.3.3 |
| Constitución | T-N8.2.1 | parcial: el plan la comprueba |
| Issue de entrada | T-N14.3.2 | T-N14.4.2, T-N14.5.1 |
| Prompt estructurado | T-N11.3.4 | parcial: lo lee empaquetado en Spec Kit (T-N8.1.3), sin código |
| Contrato del puente | U-N13.4, T-N13.4.3 | falta: implementar la capacidad del contrato de otro |
| ADR | T-N1.7.2 | falta |
| Diseño conversacional | U-N12.2 | U-N12.5 |

## Los tres huecos más grandes

1. **El caso de uso no se redacta en ninguna guía.** En la guía 1 es sólo una clase (`AltaDeTramo`, U-N1.5). No hay un texto con actor, flujo y reglas que se escriba desde un pedido y después se reparta en Application, Domain e Infrastructure. T-N1.9.3 da las preguntas que ubican cada pieza, pero parte del código clásico (EJ-N1.17) y no de una especificación. Es el hueco que el PO señaló.
2. **La regla de negocio se codifica, pero no se enseña a enunciarla.** U-N1.4 escribe `Tramo` «con una regla del diccionario», y el diccionario está A CONSTRUIR (Caso-De-Estudio §4.5). Falta enseñar a escribir la regla de modo que se pueda verificar, y cómo decide quien la lee si va en Domain o en la base (T-N1.4.3).
3. **Los contratos enseñan una sola arista, y al revés en cada uno.** Para la API se enseña a obtener el contrato a partir del código, no a implementar un endpoint a partir de un contrato ajeno. Para el puente se enseña a declararlo, no a implementar lo que declaró otro. El ADR y el prompt estructurado se escriben, pero nadie los lleva al código.

Sin revisar: N6 y N9 (sin especificaciones propias); de las guías 4, 7 y 8 sólo la fila del temario.
