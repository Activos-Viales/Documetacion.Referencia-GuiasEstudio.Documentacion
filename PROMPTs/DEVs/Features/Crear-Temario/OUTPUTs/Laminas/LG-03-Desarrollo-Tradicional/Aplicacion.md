# LG-03 2.0 · Aplicación de la revisión (pizarra)

Fase 1187 (0d-bis), carta 018 §3, aplicador. 2026-12-08. La aplicación de la 1.1 está en `version-1.1/Aplicacion.md`.

## Hallazgos

| H | Decisión | Qué se hizo y dónde |
| --- | --- | --- |
| H1 · P1 | Aplicado | Las 15 pastillas llevan, bajo su nombre y en gris a 22 px, la pregunta del trazado §6, copiada literal de la tabla (`pregunta` en la definición). Se eligió la del §6 y no la de `ART` columna 3: es el lenguaje común con LC-00 y LG-05, y dice «período (Sprint)» (D15). El verificador suma el **control 13, preguntas**: compara cada pregunta con el §6 y exige que se dibuje entera dentro de su caja. |
| H2 · P2 | Aplicado, con cambio | La línea de T-N7.2.1 y el ejemplo del Plan quedan como están (fidelidad con `ART:L998`). Se suma «¿Problema o solución?» como malo frente a bueno, ILUSTRATIVO: «Necesitamos un sistema web.» (es una solución) frente a «Hoy se pierden los datos de los tramos.» (es un dolor). No se rotula «malo» al texto del Plan, para no contradecir a `ART`, que lo da como el problema. |
| H3 · P2 | Aplicado (la opción «una sola rama») | Se quitó la rama del eje (A-ANAL): el eje va de Historia con criterios a Tareas por capa. La rama de la derecha se tituló «Mientras se escriben las historias, dos análisis en paralelo»; el funcional «de él salen las historias» y el técnico «de él salen las tareas técnicas», con el pie «Los dos generan trabajo que termina en el Product Backlog (paso 5)», como el mapa-simple. Sin ILUSTRATIVO: explica un concepto (`ART:L1005`). |
| H4 · P3 | Aplicado (la opción sin hora) | La caja del gantt suma «Review: el Encuentro 3» (`ART:L1015`). `ART` no numera los Encuentros, así que el rombo sigue sin número (D7) y no se inventa la hora. |
| H5 · P3 | Aplicado | La remisión del paso 4 queda «→ complemento de entorno, U-N6.1», sin explicación (carta 018 §1.9). |
| H6 · P3 | Aplicado | El gantt va de costado (x 1.330–1.580), con una flecha a trazos desde el eje; el eje baja del Product Backlog al período. El generador suma el tipo `costado` y `lienzo.costado`. |

## Generar, verificar y renderizar

- `python3 Generadores/lg03.py`: 394 renglones, 42 cajas y 54 líneas; lienzo de 2.400 × 6.842.
- `verificar_lg03.py` con `LG03_PRIVADOS`: **verde en los trece controles** (33 ids, 30 temas, 15 pastillas, 19 conexiones).
- Render con la regla 5: pantalla, 2.400 px, en 1,4 s; impresión, 3.600 × 10.263, en 2,5 s. Sin BLOQUEO.
- El rótulo del lazo se corrió (`lazo.desplazar` de −320 a −560): con las preguntas, el paso 6 bajó y el separador lo cruzaba. El verificador lo marcó en rojo y quedó corregido.
- Se miraron los recortes `recortes/apl-pasos-2-3.png`, `apl-pasos-4-6.png`, `apl-paso6-gantt.png` y `apl-paso7.png`: sin textos pisados, y las preguntas son legibles.

## Prueba aislada del control nuevo (R4)

Definiciones sembradas, fuera de la carpeta:

| Caso | Resultado |
| --- | --- |
| Sin cambios | verde (13) |
| Falta la pregunta de la pastilla 9 | rojo: preguntas |
| Pastilla 10 con la pregunta de `ART` («este Sprint») | rojo: preguntas |
| Gantt de costado colgado de un nodo que no existe | rojo: conexiones |

R2: un modelo malo que copie las preguntas en otra pastilla, o que no las dibuje, da rojo. Uno que las ponga bien pero ilegibles lo detecta el control de tamaño y contraste, y la mirada del PNG.

## Lo que queda

- Las horas de los Encuentros siguen condicionales (trazado §9.2; D7).
- `LEEME.md`: se actualizaron §1, §2, §3, §5, §6 y §7 (D15 a D17), y se sumó la fila 2.0 del aplicador al «Control de cambios».
