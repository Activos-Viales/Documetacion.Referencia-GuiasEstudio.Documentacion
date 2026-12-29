Tipo: aplicación (carta `EXP2/evidencia/016` §2.1) · Fecha: 2026-12-08 · Fase 1186 · Aplicador de la 2.1.1

Siglas de la carta 016. `ART` pasa a 2.1.1, sigue APROBADO CON DEUDA, con su fila en §12. Ids: los mismos que `ART-2.1.copia.md` [E1: `grep -o` de U-N, T-N y EJ-N, `sort -u`, `diff` vacío; filas `^| [UT]-N`: 414 y 414]. No hay temas nuevos. `PLAN` sólo suma 5 notas «Actualización 2.1.1» (`diff`: 0 líneas quitadas). `MR` suma una nota fechada en §8.

| Punto | Verificación | Decisión | Archivo y sección |
| --- | --- | --- | --- |
| P1 | Literal en la carta 016 y en la bitácora (20:41). Spring: dos páginas oficiales abiertas, 7.1.0; React: react.dev | Aplicado. T-N1.10.8 parte de C# básico, con Spring como único contraste y React en una nota. P-ENM-D.2 respondida. Sale NestJS | `ART` §0 (`SPR-DI`, `REACT-CTX`), §5.1.2, §10; TR-G1 §9 |
| P2 | `PLAN` §5.3 la ponía en la 3; dueño T-N5.7.1 (`COORD` §3.1) | Aplicado. `ART` no listaba las plantillas de la 2 ni de la 3: se suma el párrafo «Plantillas de la guía 2». La tabla de campos pasa de TR-G3 a TR-G2 | `ART` §5.2.1; TR-G2 §5, §9; TR-G3 §5, §8, §9.4; TR-G7 §4, §5; `PLAN` §5.3 |
| Devolución 0002 | Folio 003 §1-§2; `KUIC` existe en `e63fe48` [E1: `git cat-file -e`] y es público | Aplicado. P-N13.2 y P-N13.3 respondidas. El apartado de fallas va en la parte 7 de T-N13.7.2 (lo fija TR-G7 §5), con marcadores para las direcciones | `ART` §5.7.1, §10; TR-G7 §5, §9 |
| U-5 | Bitácora, 20:3x. Las rutas están en `UIC/Demo/DISENO-RED-Y-AUTENTICACION.md` L408-L411 y §6.6, origin/main `b5a215a` [E1] | Aplicado. Que la plantilla no traiga receptor queda SIN VERIFICAR hasta la 1185 de UICascaron. Destraba EJ-N13.14 | `ART` §10, T-N13.8.3; TR-G7 §8, §9 |
| Guía partida | Folio 003 §2; la 1155 depende de la 1185 (bitácora) | Aplicado | TR-G7 §8 |
| E1 | TR-G3 §4 y §9.4.4, TR-G5 §9.3.2, `COORD` R6 | Aplicado | `ART` §4.1.1; TR-C-MAP §1, §4, §8, §10; TR-G3 §1, §7, §8, §9.4; TR-G5 §9.3; `PLAN` §4.1; `MR` §8 (nota) |
| E2 | P-7 (`ART:L565`) y U-N3.4 | Aplicado | `ART` §4.3.1; `MR` §8 (nota); TR-G3 §9.4 |
| E3 | `ART:L1284`, variantes B y C | Aplicado como remisión | `ART` §4.3.2 (RL-6); `PLAN` §4.3; TR-G7 §9; TR-G3 §9.4 |
| E4 | `ART:L1424`; salida de TR-G7 §9 coherente con «E\* cuenta como A CONSTRUIR hasta G2» | Aplicado: los E\* llevan `README.md` y `SALIDA.md`, sin `src/` ni `tests/`; los E no llevan carpeta | `ART` §6; TR-G7 §9 |
| E5 | §5.5.1 y §5.5.2 frente a L370; TR-G5 §9.3.5 | Aplicado. El dueño es T-N8.1.1; EJ-N8.12 resume y remite; EJ-N8.10 es la comparación de la etapa 4, con su parte ILUSTRATIVA. `PLAN` §4.2 ya decía «U-N8.1, con EJ-N8.10»: no lleva nota | `ART` §4.1.1, §5.5.1, §6; TR-G5 §9.3 |
| E6 | `ART:L667` y L921, TR-G2 §4 | Aplicado. Pregunta nueva de T-N5.2.1, con la falla vista y sin dobles, y su «qué no es» nombra T-N1.5.3. La pregunta del capítulo U-N5.2 (n.º 3 de N5 §3) no cambia | `ART` §5.2.1; TR-G2 §4, §6 (fila 3) |
| E7 | `ART` §4.2 (flecha N2, N3 y N4 a N6b), `COORD` O5 | Nota fechada | `PLAN` §6.3 |
| E8 | `COORD` R9 y §3.2 | Nota fechada. TR-G5 ya remitía a T-N5.6.3 (1.2): sin cambio | `PLAN` §3.5 |
| E9 | La 1150 (N9) va antes de la 3 (1151) y de la 7 (1155); con T-N13.1.1 como prerrequisito, U-N9.5 se escribiría después de la 7 | **Rechazada la propuesta de TR-G7.** U-N9.5 conserva U-N4.8 (guía 1, 1147), y la apertura de U-N9.5 lo declara | `ART` §5.8.2; TR-G7 §9; TR-C-MAP §9 |
| E10 | `ART:L1089` dice «Notas de una página, con fuente» | Aplicado | TR-G5 §6 |
| E11 | T-N7.3.2 toma U-N9.1 y U-N9.2; la 5 no pide N9 | RL-1, en el paso de la guía 3, antes de U-N7.3; RL-2 no lo usa | `ART` §4.3.2; TR-C-MAP §1; `PLAN` §4.3 |

**Control de cambios.** Fila «1.3 · 2.1.1» en TR-G1, G2, G3, G5, G7 y C-MAP. La de G7 aclara que esa pieza no tuvo 1.2. `MR` suma «0.2 · 2.1.1», sin cambiar su versión.

**Lo que excede la carta y se hizo igual, por coherencia.** Un error dejado a sabiendas pesaba más que el desvío:
- la nota de E1 en `PLAN` §4.1 y en `MR` §8: la fila tenía el mismo error;
- en TR-G2 §6, la fila 3 de la lámina lleva la pregunta nueva;
- en TR-G3, los «pendiente de §9.4.4» de Mapas.

**Pendiente.**
- LG-02 y LG-05 1.1 siguen con los textos viejos: la pregunta de T-N5.2.1 y, en LG-05, el paso 1 ya corregido. Las rehace la 1187.
- El título de T-N1.10.8 no cambia.
- Largos [E1: `wc -m`]: G1 49.817, dentro de 50.000, después de acortar su §9; G7 33.737, que suma unos 3.800 con la partición y U-5; G2 35.887.
- Lo privado: ninguna línea agregada a `ART` nombra `KB/`, hosts ni a la asistente [E1: `grep` sobre el `diff`].
