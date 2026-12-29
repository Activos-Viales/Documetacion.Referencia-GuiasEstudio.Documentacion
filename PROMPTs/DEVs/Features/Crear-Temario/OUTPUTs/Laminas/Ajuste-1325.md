# Ajuste 1325 · LG-01, LG-03, LG-06 y LC-00

Constructor, carta `EXP2/evidencia/035` §2, 2026-12-09. La 2.0 de cada una queda en su `version-2.0/`.

| Lámina | Qué cambió | Verificador |
| --- | --- | --- |
| LG-01 2.1 | Contracts entra al stack. Las flechas son las seis referencias del código: Panel → Contracts; WebAPI → Application, → Contracts y → Infrastructure («arranque»); Infrastructure → Application; Application → Domain | Control 12: lo dibujado = las `<ProjectReference>` de EJ-N1.11 y de EJ-N3.16. Verde en 12 |
| LG-06 2.1 | Paso 4: T-N12.3.5 con su título nuevo y T-N12.3.6. Zona «Tu ecosistema de IA local» (los 12 textos del concepto), entre la vuelta y el cierre | Cobertura con el capítulo U-N12.3 (33 temas) y control 12 de la zona; `127.0.0.1` admitida. Verde en 12 |
| LG-03 2.1 | Elemento 20: nota «Con C (guía 5): otra línea, como contraste», sin bajada ni flecha | Control 14, sin puente. Verde en 14 |
| LC-00 2.1 | Sólo los nodos de la guía 5: G5 (Spec Kit, agente, funcionalidad, las cinco unidades de `TR5` y la LG-05E), el descenso C con las preguntas de la LG-05E, la placa «sin puente» y PZ2 sin «dos niveles» | Control 11. Verde en 11 |

**Prueba aislada:** 18 copias con una falla cada una, fuera de las carpetas. Las 18 dieron rojo con salida 1 en su control; las copias sin cambios, verde. El detalle está en cada LEEME.

**Renders** (`timeout 60 taskset -c 23`): entre 2,2 y 12,6 s, sin BLOQUEO. Se miraron los recortes `recortes/a13-*`.

**Abierto, de otros roles:**
- `TR-G1` §6, L369, todavía dice «Panel → Application».
- `TR-G6` §2 conserva el título viejo de T-N12.3.5 y no tiene T-N12.3.6.
- `TR-G3` §6, elemento 20, todavía dice la bajada.
- En la LC-00, «Parte 1 · parte 2» sale de G5 por falta de lugar (A29).

## Verificador

**CONFORME, con cuatro notas que no frenan.** Los cuatro verificadores, verdes con la lista de términos privados. Las `<ProjectReference>` de los 30 pasos con código dan las mismas seis flechas que la LG-01 y que U-N1.2. La zona de la LG-06 coincide con U-N12.3 y con `servidor-local/compose.yaml`. LG-03 y LC-00 coinciden con `TR5` 2.2 (`Trazado.md`) y con la LG-05E. En los SVG no hay nada propio. Cinco mutaciones propias dieron rojo.
1. En la zona de la LG-06, el gateway queda fuera del recuadro «Tu máquina».
2. LEEME de la LG-06, renglón 7: las medidas siguen en 8744/13116; la lámina mide 10920/16380.
3. `verificar_lc00.py` da verde aunque `LC00_PRIVADOS` esté vacía.
4. La LG-03 no define qué es «C».
