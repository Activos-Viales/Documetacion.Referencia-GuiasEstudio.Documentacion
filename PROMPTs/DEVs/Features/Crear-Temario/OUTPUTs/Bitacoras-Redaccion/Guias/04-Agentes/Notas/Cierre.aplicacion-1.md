Método: aplicador de la guía 4, cierre de la cohesión (carta 037 §3.3; D1 a D31), vuelta 1 · Fecha: 2026-12-10 · Fuentes: `Decisiones-Presidencia.md`, `Notas/U-N11.1.revision-1220.md` (H8), `Corridas-Pendientes.md`, `Cierre.vis.md`, `armado/verificar/salida/V1.json` y `V5.json`

# Cierre: aplicación en 04-Agentes (vuelta 1)

## Lo aplicado
- **D6 (H8 de U-N11.1): aplicado.** En T-N11.1.1, parte 5, después de la pregunta del compañero (L170-L171), va la pregunta de la revisión 1220 tal como está: «En la tarea 2, ¿de dónde sacó el modelo el código del tramo, y qué lo prueba en el registro?», con la pista «parte 4, "Del mismo tramo", y la fila "Mensajes"». Las dos anclas existen en la parte 4: L139 (fila «Mensajes») y L147 («Del mismo tramo»). Es sobre la corrida de EJ-N11.12 que ya cita el capítulo, sin texto nuevo.

## Rechazados o sin lugar
- **Hallazgos del relevamiento:** ninguno para la pieza.
- **D27 a D30:** ninguno nombra la guía 4. D28 (`04-Agentes/Comparacion.md`) es del aplicador de los ejemplos.
- **Filas «hecho, 1398»:** sólo T-N11.3.4. U-N11.3 ya lo dice: L18 (línea de temas), L10 (apertura) y L715-L1001 (sección, EJ-N11.17, corrida del 2026-12-10). No cambia nada.
- **`Cierre.vis.md`:** «No abiertas: ninguna». No queda ninguna cita SIN VERIFICAR por ese motivo.
- **R2:** con `grep` de anclas del Plan o de la bitácora fuera de `<!-- -->` en U-N11.*, 0.
- **R6:** «quien pidió» en U-N11.5 L650 y L690 (`autorAlta`). Reproducen el `SKILL.md` del dominio y quedan (D11; son las excepciones 8 y 9 de V1).
- **R11 y D10:** V5 no da ningún rojo en la guía 4. Lab-Documentos se cita sólo en `19fa5b9` (40 veces; `82b2fe1`, 0). En el clon público local, `19fa5b9` es `HEAD` (2026-11-27) y `82b2fe1` es anterior (2026-09-28): ya es la última, así que no hay nada que unificar. No se hizo `fetch`. Las 9 «externas SIN VERIFICAR» de V5 (`5b9138e`, `809fb4e`, `e3398ea`, `b6f23b6` y `e892e61`) son commits de BMAD y Agent OS, no de Lab-Documentos ni de `RG/`, así que R11 no les aplica.

## Excepciones de V5
Ninguna. No queda ninguna revisión vieja por R11.

## Porcentajes (contra `Notas/antes-cierre/`)
| Capítulo | Antes | Después | Cambio | Por D6 | Resto |
| --- | --- | --- | --- | --- | --- |
| U-N11.1 | 47.924 | 48.078 | 154 (0,32 %) | 154 | 0 % |
| U-N11.2 a U-N11.6 | — | — | sin tocar | — | 0 % |

Ninguno pasa del 2 %. Diff: `Notas/diffs/cierre-aplicador.diff`. No hay `Plantillas/`.

## Corridas
Ninguna nueva. Las de la guía 4 ya están en `Corridas-Pendientes.md` (barrido 1328). No se sumó ninguna fila 1399.

Sin BLOQUEO. No hubo commit ni contenedores, y no se tocaron `RG/` ni `ART`.
