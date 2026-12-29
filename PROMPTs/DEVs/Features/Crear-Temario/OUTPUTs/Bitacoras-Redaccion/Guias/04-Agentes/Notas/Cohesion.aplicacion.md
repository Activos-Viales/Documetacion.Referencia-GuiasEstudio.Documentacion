Aplicador · G4 · 1163 · 2026-12-10 · carta 037 §3.3; `COH/Critica.md` §0, §1, §2 y tabla G4. `diff`: `Notas/diffs/cohesion.diff` (58 bloques)

| Fila (crítico) | Dónde |
| --- | --- |
| R1 | Apertura en U-N11.1, antes de «Temas»; U-N11.3:L22 remite (sin dos definiciones de AC) |
| R6 | U-N11.6:L376, L463 → «quien hizo el pedido». Quedan U-N11.5:L650 y L690: copian `SKILL.md`:18 y `formato-del-registro.md`:15 |
| R7 | Ruta y fragmento: `verificar_skill.py` (U-N11.3), `inventario.py`, `Inventario.cs` y `RegistroDeLlamadas.cs` (U-N11.4). Los cuatro, iguales en `RG/` (`diff` vacío). Los fragmentos guardan lo que piden las pistas |
| R9 | Salen 11 «al glosario común». Términos para `Anexos/`: modelo de lenguaje, agente de código, servidor Ollama local, token, argumento, cliente guionado, bucle, workflow, YAML, encabezado YAML, sesión, plugin |
| R10 | Las letras B y C, solas, pasan a «línea B» y «línea C» (U-N11.2, .3, .5, .6) |
| Constitución (§1) | Texto del crítico en U-N11.3:L578, L752 y U-N11.5:L207. U-N11.3:L557 también, porque decía lo mismo |
| T-12 (§2, H2) | El tramo del ejemplo pasa a `RN99990020` en U-N11.1 y U-N11.2; `T-12` queda sólo como el tramo que no existe |
| VOC, NE, REM, REP | L858: «el objeto no fija el escalón» y `IChatClient` remite a T-N12.3.1. Se aplicaron: «practicante», «carta» → «encargo escrito» (la cita de CG-GEN se glosa), *harness*, `AIL` en U-N11.3 y U-N11.6:L68, REM a T-N11.1.1, «coordina», `e892e61`, la oración de U-N11.6:L64 partida y los niveles frente a las etapas |
| PAR | 10.0.403 completo en T-N11.1.2 (suma la cita de `AIL` L4635); U-N11.2 y U-N11.3 remiten. `AgentSession` remite a T-N11.2.1. YAML y token, una vez. «ocho» mecanismos (U-N11.3:L704 suma plugin). U-N11.6: el entorno y el hook remiten; del `SKILL.md` queda el paso 2 |
| BMAD | Sin cambio: cada capítulo lo nombra primero «BMAD Method» y después «BMAD»; citas y `BMAD-METHOD`, literales; `grep` de otras grafías fuera de citas: 0 |
| H6 | U-N11.4:L81: «salvo EJ-N11.10 a 12» |
| `ERR` L76 | U-N11.5, T-N11.5.1, parte 3: remite a T-N14.5.1 |
| `head -n 4` | Ya está en `COH/Corridas-Pendientes.md` (04-Agentes, U-N11.5 H8): no se duplica |

**Sin aplicar:** H8 de U-N11.1 (P); U-N11.6:L409 y el largo de T-N11.5.3 (NA). R2, R3, R4 y R8 no tienen dónde aplicarse: el `grep` fuera de comentarios da 0, y EJ-N12.8, .11 a .14 son de esta guía. R11 tampoco: la guía cita sólo `19fa5b9` (`grep -c 82b2fe1`: 0). Además, el clon local de Lab-Documentos no es un repositorio git.

**Largo (`wc -m`, antes → después):** U-N11.1: 47.325 → 47.924 (+1,3 %). U-N11.2: 57.791 → 57.777 (0 %). U-N11.3: 68.569 → 62.777 (−8,4 %). U-N11.4: 118.407 → 112.174 (−5,3 %). U-N11.5: 79.311 → 79.757 (+0,6 %). U-N11.6: 55.602 → 55.284 (−0,6 %). Ninguno pasa del 10 %.

**Controles:** las anclas `](#…)` de la pieza dan 0 rotas en `BR/Guias/` y en el marco, y las cercas de código quedan en número par. Sin commit.
