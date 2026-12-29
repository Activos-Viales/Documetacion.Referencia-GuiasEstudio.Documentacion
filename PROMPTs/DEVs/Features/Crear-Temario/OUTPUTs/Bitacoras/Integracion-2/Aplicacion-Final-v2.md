| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador final 2.0 (carta `EXP/evidencia/036`) |
| Corrige | `ART` 2.0 |
| Caracteres de `ART` | antes 225.883 (1449 líneas); después 231.950 (1453 líneas) [E1: `wc -m -l`] |
| Leído | carta 036 y 026 §2; folio 012 §4; `Insercion.constancia.md`; `Critica-Completitud-v2.md` y `Refutacion-v2.md` enteros; `ART` por secciones; `DEV` en las líneas citadas; `N11` §5 y §9; `N12` índice y §1.3 |

# Aplicación final de la versión 2.0

## Índice

1. Hallazgos: verificación, decisión y cambio
2. Lo que pasó a §10
3. Comprobaciones de cierre

## 1. Hallazgos: verificación, decisión y cambio

Veinte hallazgos: 17 aplicados enteros, 3 en parte y ninguno rechazado. Las líneas son las de `ART` antes de aplicar.

| Hallazgo | Verificación | Decisión | Cambio (sección) | Comprobación |
| --- | --- | --- | --- | --- |
| H-CC2.1 marca PPS | `DEV:L81-L83` sin «>»; L85-L87 bloque «[MC]» [E1 `awk`] | Aplicar | Ancla partida: L81-L83 decisión, L87 [MC] adoptada (§3.1, §5.4.1, §5.6.1, R-N10.4 en §5.8, L-1 en §10) | `grep -c 'DEV:L81-L87'` = 0 |
| H-CC2.2 citas [MC] sin marca | Mi guion: 66 citas en 55 líneas (la crítica: 67 en 54) | Aplicar en parte | Marca en línea en las citas visibles (L164, L239, L279, L403, L416, L425); regla en la fila `DEV` de §0: qué líneas son [MC] y que una cita sin marca se lee «[MC] adoptada» por su ítem | Quedan 39 citas sin marca en línea, cubiertas por la regla de §0 |
| H-CC2.3 SK → MAF | `DEV:L187`, L192, L655, L661; [MC] L201; `N11` §9, propuesta 4 «Adoptada» | Aplicar | T-N11.4.3 lo declara, con la marca [MC] (§5.4.1); PN-4 nueva (§10) | PN-4 en la tabla «Nuevas» |
| H-CC2.4 y H-RF2.2 Ollama (coinciden) | `AIX/11-…/README.md:L85` «Ollama 0.40.11»; `git ls-remote` ollama: `v0.40.21` | Aplicar | 0.40.11, la de la casa, y 0.40.21 candidata, en las dos guías; regla: «sin versión de la casa, la vigente con su fecha; la confirma el piloto» (§3.1, §5.4.1, §5.6.1) | `grep` «Servidor Ollama: versión SIN» = 0 |
| H-CC2.5 marco §2 | §2.1 a §2.3 sin N11, N12, U-N1.9, U-N8.0, CTX-EXISTENTE ni inspector [E1 `sed`] | Aplicar | §2.1, la columna Núcleos completa, con E8 remitido a PP-4; §2.2, CTX-EXISTENTE; §2.3, el inspector (ILUSTRATIVO, `N12` §4) | Las filas de §5 dan esos escenarios |
| H-CC2.6 siglas | MCP, MAF, RAG, SK, MEAI, LLM, OWASP y `PF/` sin definir | Aplicar | Dos filas en §0: `PF/` (`find`) y «Siglas técnicas», anclada en `AIL:L109`, L4391, L4395 y https://owasp.org | Las expansiones citan su fuente; la de OWASP es la frase de su portada |
| H-CC2.7 frases delta | `grep` de las frases | Aplicar | Tabla de comprobación de §4.3.3 en presente (columna «Problema»), §5 «Faltas declaradas», §7 «Queda abierto» y D-1 a D-6 de §10 | `grep` de «Antes (1.0)», «hasta la 1.1», «desde la 1.2», «eran 25», «sin decidir en la 1» y «ahora de la ruta» = 0 |
| H-CC2.8 documentos de detalle | L539 y L1272 | Aplicar | Quedan congelados como insumo; la mesa de la etapa 0 aplica la lista; «10 de 12», con el motivo (§5, §8) | `grep '10 de 10'` = 0 |
| H-CC2.9 hueco de ids | Folio 012 §4.1; `N11` §5, L291-L298 | Aplicar | §6: EJ-N11.3 a 11.7 retirados; marco de EJ-N11.9 a 11.16 | — |
| H-CC2.10 plantillas | `DEV:L623` «Plantilla-Spec.md , Plantilla-Agente, etc.» | Aplicar | Ajuste 7 de §8: cita L623 y da el motivo (dueña, `DEV:L646`) | — |
| H-CC2.11 cierre y tablas | Línea final y §12 viejas; `grep -l` de los temarios sobre `N11` y `N12`: sólo `N11` cita `Temario-SDD-En-Dot.NET.md` | Aplicar | §11: N11 en la fila `ISDD`; §12 fila 2.0 con la inserción, la aplicación final y el autor; nueva línea final | La línea final y el estado de la cabecera son los de la carta |
| H-RF2.1 RL-3 sin la guía 3 | U-N12.2 pide U-N7.3 (L1026); RL-3 = 1, 2, 4 y 6 (L393) | Aplicar la opción (a), acotada a U-N7.3 | RL-3 y la fila de la guía 6 de §4.1.1 suman U-N7.3. La (b) supondría historias dadas que `Caso-De-Estudio.md` no trae (es A CONSTRUIR) | — |
| H-RF2.3 N11 → N8 | L890 dice U-N8.2 y U-N8.3; L375, L937 y L438, U-N8.0; filas de U-N8.2 y U-N8.3 sin U-N11 | Aplicar | Una versión: U-N11.2 y U-N11.3, con U-N11.1, antes de U-N8.0 (§5.4.1); en la Ruta C de §4.3.3, horas SIN VERIFICAR, como P-ENM-A.4 | Ninguna línea dice ya «prerrequisito de U-N8.2» |
| H-RF2.4 E0–E7 | `CDF` L1596-L1640 usa E0 a E7 [E1 `sed`] | Aplicar | T-N12.2.1: «etapas 0 a 7 del CDF», con su equivalencia (§5.6.1) | `grep 'Flujo E0'` = 0 |
| H-RF2.5 `skills` 1.9.1 | `npm`: latest 1.10.1; `bmad-method@7.2.1` fija `skills` 1.9.1 | Aplicar | «1.9.1, la que fija `bmad-method` 7.2.1; vigente 1.10.1» (§5.4.1) | — |
| H-RF2.6 dos SIN VERIFICAR | `git ls-remote`: agent-os `v3.0.0`; BMAD-METHOD `v7.2.1`. La API de releases dio 403 (límite): las fechas de publicación no las verifiqué | Aplicar en parte | Agent OS `v3.0.0` y BMAD `v7.2.1`, con URL y fecha de consulta (§5.4.1). Que la etiqueta sea la del módulo `skills/method` sigue SIN VERIFICAR | `grep 'como familia'` = 0 |
| H-RF2.7 anclas | `KB-DTN:L94` tiene la frase y L176 no; `grep -c '27 de 30'` en `AIL` = 0; `AIL:L216` dice «k de M» | Aplicar | §5.1.1: `KB-DTN:L94`. T-N12.6.1: cita literal de `AIL:L216` y «27 de 30» como ILUSTRATIVO | `grep 'KB-DTN:L176'` = 0 |
| H-RF2.8 preguntas | L1042 y L1053 | Aplicar | T-N12.2.2 y T-N12.6.1 con las preguntas que propone el hallazgo (§5.6.1) | — |
| H-RF2.9 séptimo marco | El Claude Agent SDK tiene base: [MC] `DEV:L200` y `N11` §9, propuesta 3, «Adaptada», con PN-1 abierta. Las dos columnas de `Comparacion.md` (`DEV:L221`) no son un marco | Aplicar en parte | T-N11.4.2: sólo una mención, con la marca [MC]: no es un séptimo marco, no tiene ejemplo ni variante de EJ-N11.11 ni fila en `Comparacion.md` mientras PN-1 siga abierta. Las columnas no cambian | — |

No hubo hallazgos opuestos. H-CC2.4 y H-RF2.2 piden lo mismo; se aplicó la redacción de H-RF2.2, que trae el ancla de la casa.

## 2. Lo que pasó a §10

- **PN-4 (nueva, para quien pidió, sin vencimiento):** ¿alcanza MAF con SK al lado o SK lleva su ejemplo propio? Recomendación: MAF con SK al lado (`AIL:L2115`, L2333); si quiere el ejemplo propio, se agrega en EJ-N11.12; no frena. Viene de H-CC2.3.
- PN-1 no cambia: H-RF2.9 la remite.
- Ningún hallazgo era de clase C.

## 3. Comprobaciones de cierre

- 76 unidades y 243 temas, los mismos que antes [E1: ids únicos de fila].
- 12 cercos, sin encabezados duplicados. Los ids EJ sólo suman menciones de ids existentes (`diff`); EJ-N11.3 y 11.7 figuran como retirados.
- Estado de la cabecera: «EN REVISIÓN: jurado de la versión 2.0 (WF4c)».
- §12, fila 2.0: «Aplicación final: 20 hallazgos aplicados (17 enteros y 3 en parte)», con remisión a este informe.
- Copia previa (temporal): `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-pre-aplicacion.md`.

Sigue: consistencia y jurado (WF4c) · presidencia
