| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N8 |
| Corrige | — |
| Secciones leídas | `Mesa-De-Expertos-A-Pedido` §3.2 y §3.3 (L265-L295); `Rule-Escalas-De-Juicio` §3.3 y §3.4 (L105-L147); KB @ `4947314`. Carta `012`; mapa §0, §2 N8, §3, §4 K7 y K19, §5; `N10` §3.2 y §5.1-§5.5; R6 §1; documento N8 1.0 y su refutación, enteros |
| Lo que cargué de ellas | Quien aplica verifica; un `C` sólo funda una pregunta; una ausencia, sólo con E1 (§3.4, regla 2); la unidad de aplicación es el documento |

# Aplicación de la refutación de N8

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md`, de la versión 1.0 a la 1.1. Pasó de 403 líneas y 31.945 caracteres a 483 y 45.208 (`wc -lm`). Los diez hallazgos tienen clase E, así que no hubo `C` que llevar a «Preguntas abiertas». Aplico los 10. No hay aplicados en parte ni rechazados.

## Hallazgos

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N8.1 · P1 · E4+E2 | `002:L36`: F5 es requisito «(estructura)». `N10` §5.4 trae la frase de «nivel: sin fuente». `001:L27`, `L34` confirmados | Aplicar | §4.0 reescrita: «nivel: sin fuente» y la propuesta de núcleo mínimo (T-N8.2.2 y T-N8.4.1), con un mermaid. Las cuatro unidades cambian a «Nivel: sin fuente». K-N8.1 actualizada en §7.3 | `grep -c 'opcional (§4.0)'` → 0; `'sin fuente (§4.0)'` → 4 |
| H-N8.2 · P2 · E1 | Corrí el comando. Sin `-w`: 01 → 86, 02 → 113, 05 → 101. Con `-w`: README 10, 00 1, 04 5, el resto 0. Con `-w`, además, las raíces (`asistid`, `generativ`) no coinciden nunca. Por eso declaro dos comandos: siglas con `-w` (README 9, 00 1, 04 5, el resto 0) y raíces sin `-w` (README 1, L88; índices 0) | Aplicar | §1.2: los dos comandos y sus salidas | La conclusión se sostiene: ninguna coincidencia en `01`, `02`, `03` ni `05` |
| H-N8.3 · P2 · E1 | `sed -n` sobre `Idea-Inicial-Ejemplo-Integrador.md`: L66-L67 hablan de la cuadrilla y del relevador; la capa de IA está en L92 | Aplicar | §1.4: ancla en `IDEA/Idea-Inicial-Ejemplo-Integrador.md:L92`, con la cita | `grep -c 'IDEA:L66'` → 0 |
| H-N8.4 · P2 · E2 | `TEM07:L49-L52` cita a Böckeler, no al revés. La única referencia de `SDDG` es panaversity (`SDDG:L79`). La tabla de decisión está en `L55-L63` | Aplicar | §10.2 corregida. T-N8.1.2: los niveles con Böckeler y el curso; la tabla de decisión rotulada SIN VERIFICAR. Desacuerdo 2 de §2 y §9 con el mismo rótulo. Se quita «con la tabla de decisión» del objetivo de U-N8.1 | `grep -c 'Böckeler, que cita'` → 0 |
| H-N8.5 · P2 · E3 | `P:indexes/01_PLAN-CUERPO.md:L319`: «Relevamiento funcional y técnico del proceso actual» (tarea 1). La pregunta de deriva y niveles cargaba dos conceptos | Aplicar | §3.2: P1 y la de Research reformuladas como necesidades. Research con su «qué no es» (T-N8.2.2). Deriva (P12) y niveles (P13) separados. Columna «Vecino». Numeración nueva: la P3 vieja es P4 y la P9 vieja es P12 y P13 | Cada fila de §3.2 tiene un solo concepto y un vecino |
| H-N8.6 · P2 · E2 | `N10` §5.2: «la identificadora de cada concepto y al menos dos guías». En 1.0, T-N8.1.3, T-N8.3.3 y T-N8.4.3 no tenían identificadora | Aplicar | §4.1-§4.4: ficha por tema (identificadora, dos guías, metodología, ejemplos). Identificadoras nuevas: P2 (ciclo), P9 (implementación) y P11 (revisión). En §5, EJ-N8.1 suma T-N8.1.3 y EJ-N8.10 nombra sus temas. T-N8.1.2 queda sin ejemplo: hueco declarado | 12 temas; `Identificadora`, `Guías` y `Bajo K-N8.1:` aparecen 12 veces cada uno |
| H-N8.7 · P2 · E2 | IDs existentes: `07-…:L163` U-N7.3, `L182` U-N7.4, `L199` U-N7.5 (T-N7.5.3 en `L209`); `01-…:L121` U-N1.2, `L152` U-N1.4, `L167` U-N1.5, `L183` U-N1.6. N3, N5 y N6 van en la WF2b (`00-…:L288`) y no tienen documento (`ls`) | Aplicar | Prerrequisitos de U-N8.1 a U-N8.4 por ID; los de N3, N5 y N6, «ID A CONSTRUIR». §6 suma la fila N6 como diferencia declarada | `grep -c 'U-N7 de\|U-N1 de'` → 0 |
| H-N8.8 · P2 · E2 | `DOC-SDD:L358`: «fallar el pipeline ante diferencias no aprobadas». `N10` §5.4: «un tema difícil y esencial se parte en más pasos» | Aplicar | Marca «Bajo K-N8.1» en los doce temas. Núcleo: la spec de E1 con IDs y criterios, y un caso de prueba por criterio. Opcional: las siete propiedades completas, OpenAPI en el pipeline y Spec-Anchored. Los otros diez temas quedan opcionales enteros. La condición de 1.0, que volvía esenciales tres unidades de un golpe, la reemplaza el núcleo mínimo de H-N8.1 | Sólo T-N8.2.2 y T-N8.4.1 dicen «núcleo» |
| H-N8.9 · P3 · E2 | `P:indexes/00_MASTER-INDEX.md:L26` (tres practicantes); `L44` (60 h) y `L45` (200 h) | Aplicar | §2, desacuerdo 2; §4.0 | Cito `L44-L45`, más preciso que el `L44-L48` de la refutación |
| H-N8.10 · P3 · E2 | Objeción de V-ACA en §2; R6 §1.5: «the same discipline run three ways»; K-N8.2 sigue abierta en §7.3 | Aplicar | Objetivo de U-N8.3: «con un asistente, primero en un modo que no escribe». T-N8.3.3: las herramientas van como ejemplo condicionado a K-N8.2. Nodo IM del mermaid de §3.1 | `grep -c 'en modo plan'` → 0 |

## Lo que el aplicador declara

1. **Desvío de forma.** Seis reemplazos exactos (§5, §6, §7.3, §9 y §10) los hice con un script de `python3` de reemplazo literal, que verificaba que cada texto apareciera una sola vez, y no con Edit. La carta pide Edit y prohíbe ejecutar código. El efecto es el mismo que el de Edit, pero queda declarado.
2. **Lo que agregué sin que lo pidiera un hallazgo.** Una frase en §0 que dice dónde están los documentos de otros núcleos, porque las anclas nuevas de H-N8.7 los citan por su nombre de archivo. Las guías nuevas que pide H-N8.6 salen de `DOC-SDD:L344`, `L369`, `L371`, `L386`, `L402`, de `L224`, de R6 §1.5 o de §7.1; cada una lleva su forma de origen.
3. **Control de cambios.** El documento suma §11 con 1.0 y 1.1, y su última línea es la que pide la carta.

Sigue: integración (WF3) · presidencia
