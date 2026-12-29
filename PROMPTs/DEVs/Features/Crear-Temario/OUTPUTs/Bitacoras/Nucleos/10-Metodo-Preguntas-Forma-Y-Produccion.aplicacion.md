| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N10 |
| Corrige | — |
| Secciones leídas | Carta 012 entera; `001` entero; `002` §1 a §5; `003` entero; `00-Nucleos-Y-Cohesion.md` §0, §1, §2 (N10), §3 (fila N10), §4 (K11, K12, K13, K18) y §5; R1 §3; R2 §4 (L88-L94) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 y §3.3 (L265-L295); `Rule-Escalas-De-Juicio` §3.3 y §3.4 (L105-L147) |
| Lo que cargué de ellas | Quien aplica verifica (§3.2); la unidad de aplicación es el documento (§3.3); un `C` sólo funda una pregunta; un hallazgo heredado entra como `C` hasta abrir su fuente |

# Aplicación de la refutación de N10

## Índice

1. [Alcance](#1-alcance)
2. [Hallazgos, verificación y decisión](#2-hallazgos-verificación-y-decisión)
3. [Resultado](#3-resultado)

## 1. Alcance

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md` (1.0: 331 líneas, 31.984 caracteres) y su refutación (12 hallazgos). `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. Siglas de anclas como en N10:L12. Sin cómputo: sólo `sed`, `awk`, `grep`, `ls` y una página web reabierta.

## 2. Hallazgos, verificación y decisión

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N10.1 · P1 · E2 | N10 1.0 L75 «El mismo ejemplo atraviesa todos los pasos» frente a L129 «de cada tema» y L140: se sostiene. `001:L38` y `L40` abiertos; `R-Dual-Audience:L12` («de punta a punta con un caso concreto») lo refuerza | Aplicar | Caso conducido único, E1 → E2, anclado en la idea (F8); E3–E7 como variaciones (§3.3, §3.5, fila 4 de §4) | `grep -n 'de cada tema'` ya no halla el caso por tema |
| H-N10.2 · P1 · E2 | L256 (G1 sin discriminación), L259 (G4 remite a G1) y L138 (pregunta junto al concepto): se sostiene | Aplicar | Las tres condiciones de §3.2 como criterio verificable de G1; G4 con el concepto oculto (§3.2, §7.3) | El modelo malo «¿Qué es un repositorio?» lo rechaza G1 por la condición 1 |
| H-N10.3 · P1 · E3 | `01_PLAN-CUERPO.md:L178` no nombra C# ni Git; L229 (C#) y L341 (Git) sí; L401-L403: «C: 97–132», «C: 133–140», «C: 141»: se sostiene | Aplicar | «Esencial» anclado también a R1 §3, ítems 1 y 11, con prerrequisitos; cortes del perfil C (§5.4) | La tabla cita L229, L341 y los cortes C |
| H-N10.4 · P2 · E2 | L207 («sin salida registrada») frente a L257 (G2): se sostiene | Aplicar | Ese estado cuenta como A CONSTRUIR hasta capturar la salida (§6.2, G2 en §7.3) | §6.2 y G2 nombran el mismo tránsito |
| H-N10.5 · P2 · E2 | `PRF:L46`: «Tablas de entrada por escenario, por contexto y por artefacto»: no habla de preguntas. Se sostiene | Aplicar | Tres entradas del Profile conservadas; la entrada por pregunta, propuesta de la comisión (§3.5, §8.1, fila K11 de §9) | `grep -n 'encabezad'` ya no atribuye la pieza al Profile |
| H-N10.6 · P2 · E1 | `awk 'NR<=16' REST`: `title` en L4, `sdk_validado` en L13; ARQ igual, con `traces` en L14; R2:L90 los omite; `R-Dual-Audience:L21` exige `title`. Se sostiene | Aplicar | Lista completa contra REST y ARQ; `sdk_validado` obligatorio y revisado por G2 (§5.3, §7.3) | §5.3 lista los 13 campos de REST |
| H-N10.7 · P2 · E2 | `03_DOMINIO.md:L57` trae el valor `RI05020010`; N10 1.0 L129 prohíbe transcribir datos de SigmaVial. Se sostiene | Aplicar | Código sintético `RN99990020`, citando el formato (L52, L53, L57) y no el valor (§3.4) | `grep -rn RN9999` en la ia-db de SigmaVial: 0 líneas; la ia-db sólo trae 4 códigos de ruta, así que la no coincidencia queda SIN VERIFICAR |
| H-N10.8 · P2 · E2 | R2:L93 («el modelo más cercano al pedido»); `REST:L47`, `L49`, `L159` abiertos: se sostiene | Aplicar | «Qué se aprende» y «Qué se necesita» abren la sección 1; «Puntos clave» cierra la 6, sin secciones nuevas (`CONV:L65`) (§4) | La plantilla sigue con siete secciones |
| H-N10.9 · P2 · E2 | L222 y L226 se solapan en el índice: se sostiene. Página de O'Reilly reabierta (2026-12-06): el editor de desarrollo sí tiene tareas de gestión («Performing project management duties, including keeping your book schedule on track, coordinating tech reviews»): esa parte **no** se sostiene. El índice aparece dentro de la producción, sin decir quién lo hace | Aplicar en parte | V-EDL = corrector de estilo; V-PRO = maquetación, publicación e índice; V-COO conserva su equivalente con la cita literal, no rebajado (§2, §7.1, §10) | Un solo responsable por tarea en la tabla de §7.1 |
| H-N10.10 · P2 · E1 | `grep -n -i integrativ` sobre N10 1.0: sólo L18 y L64, títulos. Se sostiene | Aplicar | §3.6 «Qué integra el método», lectura de la comisión anclada en `001:L38`, con mermaid; confirmación a §12 | `grep -n -i integrativ` halla §3.6 |
| H-N10.11 · P3 · E2 | L268: dos convenciones de la mesa con [E4] (Mesa:L280 abierta); L188: `02_PLAN-ANEXOS.md:L239` define lo terminado, no la evaluación de los tutores. Se sostiene | Aplicar; lo de los tutores, a pregunta | §7.4 rebajado a propuesta por analogía; §5.5 sin la afirmación sin ancla; §12, pregunta 1 | §7.4 ya no lleva [E4] |
| H-N10.12 · P3 · E2 | Flujo L245-L246 sin rama de falla de G5; `CONV:L67-L73` numera 1 a 7: se sostiene | Aplicar | Rama `G5 -- falla --> D`; plantilla 1 a 7 y referencias a «sección 2» y «sección 5» ajustadas (§3.5, §4, §7.2, §9) | `grep -on 'sección [0-9]'`: 1, 2, 5 y 6, todas en la numeración de CONV; §7.4 sin [E4] (`grep -c` 0) |

Ningún hallazgo era de clase C. Del H-N10.11, la parte que el refutador marcó como pregunta («[C → pregunta]») va a §12 y no funda corrección.

## 3. Resultado

- Aplicados: 11. En parte: 1 (H-N10.9). Rechazados: 0.
- El documento sigue autocontenido: las correcciones reescriben las secciones en su lugar, sin notas de delta. Se agregaron §12 «Preguntas abiertas» y §13 «Control de cambios» (1.0 comisión, 1.1 aplicación).
- N10 1.1: 40.406 caracteres (`wc -m`).

Sigue: integración (WF3) · presidencia
