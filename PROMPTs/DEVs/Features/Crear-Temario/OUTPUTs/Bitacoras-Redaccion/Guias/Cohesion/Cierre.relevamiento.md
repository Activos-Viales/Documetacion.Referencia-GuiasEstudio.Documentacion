Método: verificador global del cierre (carta 037 §3.7), relevamiento · 2026-12-10 · RG en `3990f2f` con el armado de partida sin commit · Diff: `diffs/cierre-verificador.diff` · Detalle: `armado/verificar/salida/V*.json`

## 1. Repositorio

`git status` de `Ejemplos/` e `Integracion/`: vacío. Lo de la fase anterior está versionado. Los 15 cambios sin commit son los del armado de partida (`Guias/`, `00-Temario/README.md`, `lg03.py` y `lg06.py`).

## 2. Excepciones y patrones que suma el cierre

- **V1, D11:** «quien pidió» se exceptúa por contenido. Del dominio (archivo y trozo del renglón): el Skill y su referencia, las seis listas FR-015, `concept.md` y la cita de FR-015 en la guía 5. Copias: un renglón de `Agentes.md` que sea igual a un renglón del Skill o de su referencia. Exceptúa 12.
- **V1, D14 y D19:** se suman «la mesa de escritura» e «inferencia de la mesa». El número suelto pasa a aceptar un salto de renglón. Por eso V1 ve ahora `lg06.py`:L331 («de la↵1325»), que antes no veía (Cierre.armado-0, BLOQUEO 1).
- **V2, D13:** `Guion.md`, por archivo y por el sha256 de cada uno de sus dos renglones; cada texto vale una sola vez. Así el término no se copia al control.
- **V6:** la excepción va por id: U-N13.8, T-N13.8.1 a T-N13.8.4 y T-N13.4.4. Ya no va por patrón.
- **V7, D20:** queda como alarma. Suma la lista de lo que pasa de 40.000, que va a la 2.2, sin rojo. **V4:** sin excepción (R8, D17), escrito en su docstring.
- **Prueba aislada** (`probar.py`, `salida/pruebas.json`): pasan las 9 de antes y las 6 fallas nuevas plantadas, que dan rojo y aparecen encontradas: D14-D19, D11-copia, D11-dominio, D13-otro, D13-copia y V6-id. Con la lista vacía, todas dan rojo.

## 3. Recuento por control (`correr_todo.py`, `salida/resumen.json`)

| Control | Veredicto | Rojos |
| --- | --- | --- |
| V1 | ROJO | 216 (12 por excepción) |
| V2 | VERDE | 0 (3 por D13) |
| V3 | VERDE | 0 |
| V4 | ROJO | 5 |
| V5 | ROJO | 16 |
| V6 | ROJO | 1 (6 por excepción) |
| V7 | VERDE | 0; alarma: 49 secciones de más de 30.000 (22 de más de 40.000) |
| V8 | VERDE | 0 |
| V9 | VERDE | 0 |

## 4. Recuento por pieza

| Dueño | Rojos | Qué |
| --- | --- | --- |
| 01-Arquitectura-NET-Clean | 8 | V5 7 (`-1`:L229; `-2`:L2733, L3508, L3914 y L4622; `-3-API`:L666 ×2). V6 1: H-1 fuera de `traces` (D7) |
| 02-Pruebas | 1 | V5 `Pruebas.md`:L6719 |
| 03-Desarrollo-Tradicional | 4 | V5 L2698, L4060, L4087 y L4146 (`8c097dc` contra `00047e9`) |
| 06-Capa-IA | 4 | V5 L2680, L4511, L5468 y L11844 |
| Complemento-Entorno | 16 | V1 `GEN:L…` en 13 renglones (L748 a L1866) |
| 04, 05, 07, 08 y Mapas | 0 | — |
| marco | 109 | V1 en `Marco-De-Referencia.md` (D1): 98 anclas, 7 fases (L20, L59, L295 a L297), 3 cartas y «quien pidió» en L287 |
| mapa-e-integracion | 28 | V4: 5 `#u-n13-8` (D17). V1: 22 `<!-- etapa 6` en `Integracion/` (D18) y «ART §7» en el `.csproj` de PdC-3:L4 |
| laminas | 59 | V1, D14: LG-05.def.json 50; LG-03.def.json:L5 (ruta); LG-06 y LG-MAP «ART §» en `.def.json` y `.svg`; LG-ENT «la mesa de escritura» en `.def.json` y `.svg`; `lg03.py`:L322 y `lg06.py`:L331, la regresión de `laminas_rg.py`:L101-L113 |
| armado | 5 | `00-Temario/README.md`: L148, L333 y L336 (D11); L416 y L584 (D19) |
| ejemplos | 3 | `EJ-N1.20/SALIDA.md`:L7, L118 y L362, «fase 1324» (D26) |
| controles | 1 | `Pruebas.md`:L3782, «la 1234». Es la revisión de Chromium (`EJ-N5.11/SALIDA.md`:L94), no una fase. Es un falso positivo del número suelto y ninguna decisión lo exceptúa: va a la presidencia |

Total: 238 rojos.

## 5. V5 según R11 (D10)

Se corrió `git diff --quiet <citado> <última> -- <ruta citada>` en cada una de las 16 citas:

- **Iguales: el capítulo cita la última (7).** 01: L229, L2733, L3508, L3914 y `-3-API`:L666 (EJ-N3.2). 02: L6719. 06: L4511.
- **Distintas: según R11, la cita queda y la excepción la da V5 (9).** 01: L4622 y L666 (EJ-N3.3). 03: las 4. 06: L2680, L5468 y L11844. D27 pide alinear los textos con las `SALIDA.md` nuevas de la 1398 (`00047e9`, `bb0be81`). Si el capítulo se alinea, cita la nueva.
- **BLOQUEO:** la consigna no nombra la excepción de V5 y no la escribí. Hace falta saber quién la escribe (D10: «aplicadores (V5)»).

## 6. Sin corridas pendientes ni commit

Las láminas de D14 se vuelven a generar en el armado. Es la corrida de su rol, no la del verificador.
