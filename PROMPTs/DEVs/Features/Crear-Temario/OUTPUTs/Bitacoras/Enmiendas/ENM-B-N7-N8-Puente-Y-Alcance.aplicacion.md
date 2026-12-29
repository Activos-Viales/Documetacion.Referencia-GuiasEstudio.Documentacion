| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador ENM-B |
| Corrige | — |
| Secciones leídas | carta 028 entera; carta 026 §1-§3 y §4 (ENM-B); folio 011 entero; ENM-B y su refutación, enteras; `DEV` L21-L162, L279, L416, L474, L581, L616-L639; N11 §1 (L60-L66) y §4.2-§4.3; ENM-A L47, L185-L196; `ART` L615, L690-L699; R5 §1.2-§1.4; N7 L213, L234, L254-L259; N10 §5.2; `GEN` L205-L218; `MET` L28-L30, L92-L96, L138-L140; web: `CURSO`, `MEM` y los repositorios de Claude Code, Spec Kit y OpenCode (2026-12-08) |

# Aplicación de la refutación de ENM-B

Documento: `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-B-N7-N8-Puente-Y-Alcance.md`, versión 1.1. Tiene 32.291 caracteres (`wc -m`); la 1.0 tenía 29.910.

| Hallazgo | Verificación de la evidencia | Decisión | Cambio (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H1 · P1 · la parte 2 sin dueño | ENM-A L47 y L196 dicen «la parte 2 de la guía 5 es de ENM-B»; ENM-B 1.0 la remitía a ENM-A [E2] | Aplicar | §3.7: la parte 2 se compone por ID: U-N8.4, U-N5.8, U-N5.2, U-N5.3, U-N5.4 y U-N5.5 remitidas, y U-N5.6 y U-N5.7 como contraste (`ART:L690-L699`) | `grep 'A CONSTRUIR'` ya no da la remisión de §3.7 |
| H2 · P1 · dos dueños de skill, subagente y memoria | N11 L64-L65 (dueño de la skill y de la memoria como mecanismo); metodología de U-N11.2 y U-N11.3, que construyen el revisor y las skills de N8; `DEV:L416` y `DEV:L279` [E2] | Aplicar (solución más chica de la refutación; no puedo editar N11) | U-N8.5, T-N8.5.x, EJ-N8.13 y EJ-N8.14 salen. La nueva §3.5 dice que las piezas se usan en N8 y se construyen en N11. T-N8.0.4 y la tabla remiten a T-N11.2.2, T-N11.3.1 y T-N11.3.2 (§2 desacuerdo 2, §3.1, §3.2, §3.4, §3.6, §3.9, §4 y §6) | `grep -c 'U-N8.5\|T-N8.5\|EJ-N8.1[34]'` da 0; los tres IDs de N11 existen en N11 (4, 5 y 4 ocurrencias) |
| H3 · P1 · versiones | `curl` (2026-12-08). Claude Code: CHANGELOG, `## 2.1.339`. Spec Kit: `## [1.4.8] - 2026-12-04`. OpenCode: `github.com/sst/opencode/releases/latest` redirige a `anomalyco/opencode`, v2.4.5, del 2026-12-04; el paquete npm `opencode-ai` marca `latest` 1.19.6 [E1] | Aplicar | §0, fila «Versiones»: las tres con versión, URL y fecha; la discrepancia de npm queda declarada; §7 suma la fuente | La fila nombra OpenCode; ninguna herramienta queda SIN VERIFICAR |
| H4 · P2 · `GEN:L215-L216` | La columna es «Quién lo garantiza», no quién escribe. `MEM` L28: «Who writes it \| You \| Claude». `MET:L30`: «lo escribe y lo cura una persona» [E1, E2] | Aplicar | Ancla nueva `MEM` (§0); objeción de V-AGT y desacuerdo 1 (§2); T-N8.2.1 (§3.6); §7 | `grep 'GEN:L21'` da 0 |
| H5 · P2 · el modo plan en el paso equivocado | `CURSO` (HTTP 200, 178.152 bytes, SHA `11a2cc6d`): «Plan mode is your Specify/Clarify gate». En la fase 4: «plan first. Have the agent propose the approach, and review it before any code» [E1] | Aplicar (segunda dirección) | §3.2, fila «4 · Build: plan», anclada en el texto de la fase 4 | La cita del modo plan ya no está en la fila |
| H6 · P2 · la columna «Mapa-simple» | `sed -n 38,80p` de R5: 0 ocurrencias de «terminado», «reglas del equipo» y «criterio»; «reglas del equipo» tampoco está en N7 [E1] | Aplicar | §3.2: las filas 0, Specify y verificar dicen «no está en el mapa» y remiten a T-N7.5.3, T-N7.3.4 y `PA:L239`; Specify usa «Historias de usuario» (R5 §1.3) | Hay 3 filas marcadas; el resto se ancla en R5 §1.2-§1.4 |
| H7 · P2 · la porción redefinida | N7 L234: «una funcionalidad que atraviesa todas las capas» (`PC:L255`) [E2] | Aplicar | T-N8.0.2 cita T-N7.4.3 tal cual; «sale de una historia elegida» queda como decisión de la enmienda, con ancla en §3.9; fila de V-NOV en §2.1 | El texto «una historia elegida … (T-N7.4.3, `PC:L255`)» ya no está |
| H8 · P2 · EJ-N8.10 mezcla porción y método | ENM-B 1.0 comparaba «E1 a mano frente a E2 con las piezas» [E2] | Aplicar | §3.10: la misma porción, E1, a mano y con las piezas; declarada ilustrativa, no mide el aporte | La fila ya no nombra E2 como contraste |
| H9 · P2 · forma de N10 §5.2 y preguntas dobles | N10 §5.2 pide preguntas (identificadora y al menos dos guías), metodología y ejemplos por tema [E2] | Aplicar | §3.2: tabla con guías, metodología y ejemplos de T-N8.0.1 a T-N8.0.4. Identificadoras partidas: T-N8.0.2 identifica «el mapa en dos niveles» y T-N8.0.4, la decisión que no se delega | Cada tema tiene 2 o 3 guías; ninguna identificadora junta dos preguntas |
| H10 · P2 · las marcas de V-NOV fuera de §3 | `grep`: «diez líneas» sólo en la tabla de V-NOV; la glosa de la constitución fuera de la fila 0; el subagente se definía en la última unidad [E1] | Aplicar | §3.2: el resumen del nivel de producto (pasos de R5 §1.2) va en Prerrequisitos de U-N8.0; la glosa, en la fila 0; el subagente se define en la fila Research y remite a T-N11.2.2; §2.1 actualizada | `grep 'diez'` da 0; el primer uso de «Subagentes» en §3 lleva su definición |
| H11 · P2 · la guía 5 en tres tramos | `DEV:L618`: «parte 1, el diseño; parte 2, las pruebas» [E2] | Aplicar (resuelto con H2) | §3.1: el mermaid termina en U-N8.4; §3.7 ya no tiene «Cierre»; Specify remite a T-N11.3.1 (guía 4, anterior) | No hay referencias hacia adelante a U-N8.5 |
| H12 · P3 · anclas y vocabulario | `DEV:L616`, `L624` y `L639` nombran «mapa-simple.bmp»; `DEV:L474` es [MC] y la respuesta está en `DEV:L81-L83` [E2] | Aplicar | §1: se cierra la pregunta del mapa-medio con el anexo B. L-1 se ancla en `DEV:L81-L83` (§1, §3.9). La columna PPS usa esencial u opcional (§3.9). EJ-N8.15 pasa a puntual (§3.10) | `grep -c 'DEV:L474\|recomendado\|contraejemplo'` da 0 |

## Preguntas abiertas

Ninguna. Ningún hallazgo es de clase C ni pide una decisión de quien pidió. Quedan dos puntos declarados para la integración en el documento (§2, desacuerdo 2; §3.5):
- la objeción de V-ACA sobre el orden (la skill se captura después de hacer la fase a mano), que es del orden de N11;
- los IDs de N11 1.0, que confirma la integración.

## Fuera del documento

El documento pasó de 29.910 a 32.291 caracteres por las fichas de tema que pidió H9. Supera el rango de 18.000 a 30.000 de la carta 026; la carta 028 no fija tope para la aplicación.

Sigue: integración de la versión 2.0 (WF4b) · presidencia
