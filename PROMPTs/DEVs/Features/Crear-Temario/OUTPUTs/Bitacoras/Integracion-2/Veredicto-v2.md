| Campo | Valor |
| --- | --- |
| Tipo | veredicto |
| Fecha | 2026-12-08 |
| Autor | jurado de la versión 2.0 (carta `EXP/evidencia/039`) |
| Objeto | `ART` 2.0 (1457 líneas, 233.706 caracteres), `PLAN` (510 líneas) y `PROMPT` (144 líneas) [E1: `wc -lm`] |
| Leído | cartas 039 y 026; folios 011, 002 y 008 §3; el veredicto complementario; los cinco informes de `Integracion-2/`; `ART` por secciones; `DEV` en 37 líneas |

# Veredicto del jurado sobre la versión 2.0

## Índice
1. Votos de Q1 a Q10
2. Rechazos
3. Restricciones
4. Veredicto y deuda

Siglas: las de la carta 026 y de `Consistencia.md`.

## 1. Votos de Q1 a Q10

| Q | Voto | Motivo y ancla |
| --- | --- | --- |
| Q1 | **PARCIAL** | Cambió el orden: guías 1 → 6 por tema (`ART:L386`). Extraje los 76 prerrequisitos de §5 [E1: `awk`]. Las 60 unidades de la 1.5 no cambian (`diff`: sólo el texto de U-N3.5). Las de guía 1 que piden N7 (U-N1.4, U-N1.5, U-N2.1, U-N4.2) quedan cubiertas por la inversión declarada de §4.3.1. **Dos sin cubrir:** U-N5.6 (guía 2) pide U-N7.3, de la guía 3 (`ART:L779`), y la inversión de §4.3.1 sólo nombra la guía 1. U-N5.8 (guía 2) pide U-N8.4, de la guía 5 (`ART:L781`); la partición está en `ART:L978`, pero la celda no la anota. Sale con la Edit E-2 |
| Q2 | **PARCIAL** | Rige el criterio 1.x. Los 52 temas nuevos declaran sus faltas: 2 sin pregunta propia y 3 sin «qué no es» (`ART:L545`), además de 23 y 57 de 191. Las cierra la construcción con G1 |
| Q3 | **RESPONDIDA** | Cambió: integración en las dos líneas, con ID-2C (`ART:L1246-L1250`); las voces V-AGT, V-CAI y V-NOV, y las etapas 0 a 6 con G1 a G5 (§3.3). Coincide en los tres documentos (`Consistencia.md` §1) |
| Q4 | **RESPONDIDA** | Cambió: 168 ejemplos, 80 de ellos A CONSTRUIR, con su lugar (`ART:L1182`), y EJ-N11.3 a EJ-N11.7 retirados (§6). Se mantiene el criterio 1.x |
| Q5 | **PARCIAL** | Las 2 preguntas débiles de N12 se corrigieron (H-RF2.8). Quedan 25 de 243 sin pregunta propia: D3, que resuelve la construcción |
| Q6 | **PARCIAL** | De I0 a I7 no cambió nada, y rige el voto 1.x. **Cambió IC:** ahora va de U-N8.0 a U-N8.4 (`ART:L1234`). U-N8.0 pide U-N11.1 a U-N11.3 (`ART:L940`), pero ningún incremento las ubica, porque la IA queda «fuera de I0–I7» (`ART:L1210`). En cambio, §4.3.3 sí lo resolvió para la ruta C (`ART:L441`). Sale con la Edit E-3 |
| Q7 | **RESPONDIDA** | Cambió: §8 y `PLAN` §6 y §7 (etapas, compuertas, piloto T-N1.1.2, ≈ 19.600 según `EST`). Las cifras de `EST` quedan como aproximación declarada (despacho) |
| Q8 | **RESPONDIDA** | Muestreé 16 puntos de `DEV` y los 16 están en el estado final [E1: `sed`, `grep`]: L73–L75 (`ART:L1351`); L81–L83 y L87 separadas (`ART:L212`, L1350); L109 (U-N8.0); L117 (RL-1); L152 y L239 (U-N5.5 completa, [MC] marcada, `ART:L778`); L156 a L160 (§4.1.1); L187 y L192 (PN-4, `ART:L1374`); L221 (`Comparacion.md`); L284 (V-NOV); L348 (la lámina, `ART:L1074`); L386 (PA-1); L425 (§7); L471 (`PLAN` §10); L623 (`ART:L1271`). La tabla del crítico se sostiene. Resto: `PLAN:L212` cita `DEV:L86` ([MC]) sin marca |
| Q9 | **RESPONDIDA** | N11 (6 unidades) y N12 (8 unidades) son la base de las guías 4 y 6 (§5.4.1, §5.6.1). Abrí, el 2026-12-08, las fuentes de 11 versiones [E1]: PyPI (`langchain`, `langgraph`, `openai-agents`), NuGet (`Microsoft.Agents.AI`, `Microsoft.Extensions.AI`, `OllamaSharp`, `ModelContextProtocol`), npm (`bmad-method` 7.2.1 fija `skills` 1.9.1; `latest` 1.10.1) y las etiquetas v0.40.11 y v0.40.21 de Ollama. Todas coinciden con `ART:L928` y L1071. También abrí dos páginas, y sus citas son literales: https://agentskills.io/specification («A skill is a directory containing, at minimum, a `SKILL.md` file», «Max 64 characters», «Max 1024 characters») y https://openai.github.io/openai-agents-python/ («very few abstractions»). Lo que no se verificó va SIN VERIFICAR: el módulo de BMAD, la versión del estándar Skills y el Agents SDK con Ollama. Sostienen también `AIL:L109`, L216, L4391, L4395 y `KB-DTN:L94` |
| Q10 | **RESPONDIDA** | Con la aplicación de consistencia, `PLAN` y `PROMPT` siguen a `ART`. Con `grep`: RL-3 con U-N7.3 (`PLAN:L197`); 0 de «N6 antes de la 1», «va directo a» y «Falta confirmarlo»; `PROMPT:L118`, L122 y L126 con versiones, rama sin push y origen de las marcas. Si se aplica E-2, `PLAN` §4.3 la refleja en una línea |

**Observaciones (P3):** RL-2 salta la guía 3, que U-N8.1 y U-N8.2 piden; lo cubre el perfil («quien conoce el ciclo tradicional»). U-N2.6 pide N6 entero, como ya marcó el veredicto 1.x.

## 2. Rechazos

Ninguno de los dos aplicadores rechazó un hallazgo. En la aplicación final, 17 se aplicaron enteros y 3 en parte; en la consistencia, 11 enteros y 3 en parte. Las aplicaciones en parte tienen fundamento:
- **H-CC2.2:** las 39 citas sin marca quedan cubiertas por la regla de la fila `DEV` de §0, que lo dice en forma literal [E1].
- **H-RF2.6:** la API dio 403. La etiqueta del módulo `skills/method` sigue SIN VERIFICAR, como pide la regla 2 de la carta 026.
- **H-RF2.9:** el Agents SDK queda como mención, porque tiene base [MC] en `DEV:L200` y PN-1 sigue abierta.
- **H-CS.1:** suma U-N6.6 después de la guía 2, con ancla en `ART:L1088`.
- **H-CS.7:** suma el SIN VERIFICAR de la versión del estándar Agent Skills. Coincide con lo que verifiqué en Q9.
- **H-CS.14:** sigue a `ART` §3.1, donde la pregunta abre la definición.

El argumento de H-RF2.1 («`Caso-De-Estudio.md` es A CONSTRUIR») también vale para la inversión de la guía 1; no cambia nada, porque el caso se hace en la etapa 0.

## 3. Restricciones

| # | Estado | Prueba |
| --- | --- | --- |
| 1 No inventar | Se cumple | Las dos citas falsas se corrigieron (H-RF2.7), y las anclas que abrí sostienen (Q9) |
| 2 y 6 Archivos de quien pidió | Se cumplen | `Establecer-…` es del 2026-12-07 20:56; `INPUTs/` es del 2026-12-06 o anterior; sólo `Redaccion-…` es de la ronda (02:38) [E1: `ls`] |
| 3 Fuentes | Se cumple | `find -newermt '2026-12-08 00:30'` da 0 archivos en Lab-E2E, Lab-Documentos, IA.Knowledge.Base y el relevamiento de SigmaVial |
| 4 y 7 Sin cómputo, sin construcción | Se cumplen | El repo de guías está limpio (`git status`; último commit `b54d991`, 2026-10-18) y `Bitacoras-Redaccion/` está vacía. Los registros se consultaron sólo para leer |
| 5 `Mis-Devoluciones/` | Se cumple | La devolución es de las 01:12:27; ningún archivo es posterior |
| 8 Datos reales | Se cumple | `ART:L1351`, `PLAN:L293`, `PROMPT:L120` |
| P0 de [MC] | Se cumple | `DEV:L81-L87` da 0 en los tres documentos; los dos [MC] del prompt declaran su origen (L69, L126) |
| **9 Versiones** | **VIOLADA en `ART`; P0 que se corrige con E-1** | La 2.0 hace universal la regla (`ART:L208`), pero en N1 a N9 hay herramientas nombradas sin versión y sin SIN VERIFICAR: QGIS (15 líneas de §5), NetTopologySuite (`ART:L662`), Docker Engine y Compose (`ART:L1100`), GitHub Actions, Scalar y Npgsql (`ART:L1415`). Las guías 4 y 6 sí la cumplen |

**Edit E-1, en `ART:L208`, después de «La guía 6 aplica la misma regla.»:** «Las herramientas que N1 a N9 nombran sin número en su fila (QGIS, NetTopologySuite, Npgsql, Docker Engine y Compose, GitHub Actions y Scalar) van con versión: SIN VERIFICAR. La mesa de la etapa 0 las fija con esta regla, con su fuente oficial y su fecha.»

## 4. Veredicto y deuda

**APROBADO CON DEUDA, con una condición:** que la presidencia aplique E-1 antes de la nota para quien pidió. Si no se aplica, la restricción 9 sigue violada y el veredicto es RECHAZADO.

| Id | Deuda | Dueño | Destino |
| --- | --- | --- | --- |
| E-1 | Versiones de N1 a N9 (§3) | presidencia | `ART:L208`, antes de la nota |
| E-2 | En `ART:L386`, agregar: «La misma inversión rige en la guía 2: U-N5.6 usa como dato las historias con criterios del caso y remite a U-N7.3. U-N5.8 se parte: la CI va en la guía 2, y la verificación de la spec, que pide U-N8.4, va en la parte 2 de la guía 5 (§5.5.2).» En la celda de `ART:L781`: «U-N5.4; N6 (CI); U-N8.4 sólo para la parte de spec». Y una línea en `PLAN` §4.3 | presidencia | `ART` y `PLAN`; con esto Q1 pasa a RESPONDIDA |
| E-3 | Fila IC de `ART:L1234`: «U-N11.1 a U-N11.3 (guía 4); después, U-N8.0 a U-N8.4 (`ENM-B` §3.9; §4.3.3, ruta C)» | presidencia | `ART`; con esto Q6 pasa a RESPONDIDA |
| D-Q8 | `PLAN:L212`: escribir `DEV:L86` como «[MC] adoptada» | presidencia | `PLAN` |
| D2 y D3 | 25 temas sin pregunta propia y 60 sin «qué no es» | la construcción | etapa 2, G1 |
| G2 | 80 ejemplos A CONSTRUIR | la construcción | etapas 2 a 4 |
| D8 | El terminado de I1 y la diferencia «sin pantalla» de I2 | la construcción (V-COO) | etapa 4 |
| PQ | PN-1 a PN-4, PA-1, P-ENM-A.1 a 4 y `PLAN` §9, incluida la 9.4: los dos repos son públicos, y `PROMPTs/DEVs/` y `Mis-Devoluciones/` no tienen seguimiento. Medido: el `.Documentacion` tiene además borrados sin confirmar en `PROMPTs/Crear-Temario*/` | quien pidió | la revisión de la 2.0 |
| PP | PP-1 a PP-4 | la construcción | el piloto, etapa 1 |

Sigue: resolución y nota para quien pidió · presidencia
