# Aplicación · LG-05 2.0, pizarra (carta 018 §3)

Fecha: 2026-12-08 · Aplicador de la LG-05 · Sobre `Revision.md`. La de la 1.1 está en `version-1.1/`.

| H | Decisión | Qué se hizo y por qué |
| --- | --- | --- |
| H1 | Aplicado | «Fase» para el ciclo: título y encabezado de la tabla, ramas «Fase 1 · Research» y «Fase 2 · Specify», los dos ejemplos y la caja del mapa. «Cómo se lee» glosa «Paso n» = capítulo y avisa que en los títulos de T-N8.0.3 y T-N8.0.4, que son de `ART` y no se tocan, «paso» es la fase |
| H2 | Aplicado | Mapa, ciclo y `CLAUDE.md` con `"cadena": false` y «lo deja el capítulo» o «una por proyecto: vale para todas las porciones» (`ART` §5.5.1, fila 0). La bajada llega a «notas de research» por un carril en x 900. El generador acepta `hasta` y `carril_x`, y el control 5 suma: ninguna flecha de cadena atraviesa otra caja |
| H3 | Aplicado | «No es: el ciclo (T-N8.1.3): el ciclo da el orden, no cuánto vive la spec. La deriva va después (→ paso 5, T-N8.4.2).» Es lo que decide el trazado §2 |
| H4 | Aplicado | La pregunta literal de `ART:L1142`, «…o sólo para una fase?». Malo, ILUSTRATIVO: «Al especificar, usar la plantilla de spec»: es de una fase; va a una skill de especificar |
| H5 | Aplicado | Primero a la derecha del paso 2: «La porción E1, pedida de tres formas» (pedido suelto, cascada y SDD con RF-TRA-01), ILUSTRATIVO. RF-014 pasa a «El patrón, en otro dominio:» y baja a la fila de T-N8.1.1, su dueña (trazado §3). Así no se abre un hueco nuevo |
| H6 | Aplicado | «Nivel de producto (numeración de la guía 3)», «10–11 · Sprint Goal…» y la pastilla «7 y 8, tareas y Product Backlog: → guía 3». Se verificó contra el Trazado G3 §6, que numera el Período 9, el Sprint Goal 10 y el Sprint Backlog 11. `ART` §5.5.1 da al Sprint los pasos 8 a 10 del mapa-simple (D12) |
| H7 | Aplicado, sin glosa en el pie | Se escribió en llano en lugar de glosar: «una condición del temario: datos inventados del caso» (L-2, `ART` §10), «en el temario, el contexto C4» (`ART` §2.2), «la línea tradicional y con SDD» (B y C, `ART` §2.2, C1) y «la etapa de integración del caso» (etapa 4, `ART` §3.3). Ya no quedan B ni C sueltas |
| H8 | Aplicado | «Cómo corre Clarify en Spec Kit; si OpenCode corre con el servidor Ollama local, y con qué calidad para Clarify» (trazado §9.1, puntos 1 y 4) |
| H9 | Aplicado en parte | «Lo que se parece y no es» bajó a la fila de T-N8.0.4. El hueco del paso 1 pasa de 324 a 146 px, y la fila de T-N8.0.4 queda pareja. No se partió la fila: T-N8.0.3 tiene su propio ejemplo a la derecha. El hueco a la derecha del paso 2 lo resuelve H5 |
| H10 | Aplicado | «- la spec corregida · - o un ítem nuevo del backlog · - o la constitución o la skill, corregidas» (`ART:L1099`) |

## Verificación

- `python3 Generadores/lg05.py` y después `verificar_lg05.py`, con los 8 términos privados en `LG05_PRIVADOS`: **verde en los once controles**. Cobertura de 5 unidades y 16 temas, 18 conexiones y contraste mínimo de 8,86:1.
- **Prueba aislada del control nuevo (R4).** En una copia de la definición se quitó el `hasta` de la bajada, para que volviera por el eje central. El control 5 dio rojo tres veces (A-MAPA, A-CICLO y A-CONST) y el 8 también. Con la constitución de vuelta en la cadena y la bajada llegando a ella, dio verde, como se esperaba. **Lo que no cubre:** el control ve la geometría, no si una caja tiene que estar en la cadena. Eso queda en la definición y en D4.
- **Render con la regla 5:** la de pantalla, 2.400 × 8.999, en 1,8 a 5,5 s; la de impresión, 3.600 × 13.499, en 3,2 a 7,5 s. No hubo «BLOQUEO: render».
- Se miró en 7 tramos (`recortes/apl-tramo-0` a `6`): la banda, la bajada por el carril, el paso 1, el ejemplo E1 del paso 2, la llegada a las notas de research, la constitución sin flecha y la spec actualizada.
- Se buscaron hosts, IP y términos privados con `grep` sobre el SVG: limpio.

`LEEME.md`: archivos, molde, zonas, cómo se arma, verificación, D2 a D4, D9, D12 nueva y la fila 2.0 del «Control de cambios».
