| Fila | Valor |
| --- | --- |
| Tipo | consistencia, 2026-12-08 |
| Autor | revisor de consistencia de la 2.1 (carta `EXP2/evidencia/009`), fase 1135 |
| Entrada | `ART` 2.1 (1.737 líneas), `PLAN` 1.1, `CT/Redaccion-Guias-Y-Ejemplos.md` (el prompt, «P»), `REV` |

# Consistencia entre el temario 2.1, el Plan 1.1 y el prompt

1. [Cotejo](#1-cotejo) · 2. [Hallazgos](#2-hallazgos) · 3. [Lo que revisé y está bien](#3-lo-que-revisé-y-está-bien)

## 1. Cotejo

| Punto | `ART` 2.1 | `PLAN` 1.1 | Prompt | Estado |
| --- | --- | --- | --- | --- |
| Guías, complementos, N13 | L123; L357-L365 | L193-L205 | L65-L74 | Iguales; `PLAN` con cuentas de la 2.0 (H-CS21.5) |
| Temas dueños | L368-L381 | §4.2 | Reglas | H-CS21.10 |
| RL-1 a RL-6 | L433 | L242; L309 | — | H-CS21.4 |
| Ruta de la PPS | L495 | L257 | — | H-CS21.5 |
| Etapas y compuertas | L257-L265 | L383-L392 | L81-L93 | Iguales; H-CS21.14 |
| Voces | L278 | L419, L431 | L111 | H-CS21.3 |
| Árbol, `07-…`, anexo | L1424-L1426; L1500-L1509 | §5.3; §5.4 | — | Iguales |
| Reglas de ejemplos | L112; T-N3.1.2/4; T-N12.3.4/5 | §5.5 | L156 | Iguales; H-CS21.9 |
| Cuentas | 91 u., 313 t., 97 AC, 25 E\* | L205; L482-L488 | — | H-CS21.7 |
| Preguntas | L1612-L1632; L1511 | L530-L546 | — | H-CS21.1, H-CS21.2 |
| Lo privado | L41, L54-L103, fichas `KB-…` | §5.7; L517 | no pasa a guías | H-CS21.8 |

## 2. Hallazgos

**H-CS21.1 · P1 · `ART` §10 y §8 no asientan lo que quien pidió ya decidió.**
- **Ancla:** `PLAN:L530`: «Rige la opción recomendada en cada punto, de 9.1 a 9.11». Son L536 (9.3, PN-1), L537 (9.4), L538 (9.5: P-ENM-A.2 y D-1 a D-6), L540 (9.7, PA-1), L543 (9.10, PN-3) y L544 (9.11, PN-4). `ART:L1735` dice «aceptó las recomendaciones de §10».
- **En `ART` siguen abiertas:** L1614 y L1621 («en la revisión»), L1624 («en la revisión de la 2.0»), L1625, L1627 y L1628. L1511 dice que la visibilidad «lo decide quien pidió».
- **Documento:** `ART`.
- **Dirección:** pasan a «Respondidas por quien pidió», con la opción aceptada y el ancla `PLAN` §9 (14:40). L-3 y L-4 siguen como propuesta (9.6). L1511 pasa a decirlo decidido: `RG/` (a) y `.Documentacion` (a), con el barrido de G5. Tiene razón el `PLAN`.

**H-CS21.2 · P1 · PN-2: el `PLAN` aprobado dice «los cita», la regla de lo privado lo prohíbe, y `ART` perdió la mitad de la opción aceptada.**
- **Ancla:** `PLAN:L541`, 9.8 (a): «La guía 6 los cita como criterio, con su aviso, y el asistente vial se propone como segundo sistema si pasa su medición». `REV:L29`, AJ-7 (15:0x): «el contenido se traslada, sin enlazar repos privados». `ART:L1626`: «sin esa aceptación y sin citarlos».
- **Documento:** `PLAN` (nota) y `ART`.
- **Dirección:** manda AJ-7, que es posterior a la aceptación de las 14:40. Nota fechada en `PLAN` §9: en 9.8 (a), «los cita» se lee «traslada su criterio sin citarlos ni nombrarlos». En `ART`, PN-2 pasa a respondida y conserva la otra mitad: el asistente vial se propone como segundo sistema fuera de las guías, como insumo para quien mantiene esos conocimientos. Si no se puede aplicar, va como pregunta a §10. No se descarta.

**H-CS21.3 · P1 · Falta V-MOV en `ART`.**
- **Ancla:** P:L111 («uno en aplicaciones móviles con UICascaron, para la 7»); `PLAN:L419`, L431. `ART:L278`, L1392 y L1669 nombran sólo V-AGT, V-CAI y V-NOV; `grep -c V-MOV` da 0.
- **Documento:** `ART`.
- **Dirección:** sumar V-MOV en §3.3 «Roles» (la guía 7 y su revisión del foco), en R-N10.8 y en L1669, con ancla en el prompt y en `PLAN` §6.2. Tiene razón el prompt.

**H-CS21.4 · P2 · RL-6 en el `PLAN` no tiene el complemento de Entorno.**
- **Ancla:** `PLAN:L242`, «propuesta para la 2.1»: «1, 2, el complemento de Mapas y 7». `PLAN:L309`: «RL-6, si la 2.1 la adopta». `ART:L433` suma U-N6.1 a U-N6.3 y U-N6.6, que piden U-N13.5 y U-N13.7.
- **Documento:** `PLAN` (nota en §4.3 y §5.4).
- **Dirección:** RL-6 queda adoptada con el recorrido de `ART:L433`. Tiene razón `ART`, por los prerrequisitos de §5.7.1.

**H-CS21.5 · P2 · El `PLAN` §4.1 y §4.4 sigue con lo que la 2.1 dejaba por definir.**
- **Ancla:** `PLAN:L200` (la guía 6 con 8 unidades); L201 (la guía 7, «por definir», y «Usa la 1, la 2 y el complemento de Mapas»); L202-L203 (los complementos, sin la 7); L205 («Las unidades suman 76»); L257 (la marca de la guía 7).
- **En `ART`:** L357-L365 da la guía 1 con 37 unidades, la 6 con 9 y la 7 con 8, y los dos complementos los usa la 7. L495 marca N13 entero como opcional, y L1447 y L1474 dejan E5 y PdC-8 en `X`.
- **Documento:** `PLAN` (nota en §4.1 y §4.4).
- **Dirección:** la nota trae las cifras y la marca de `ART`. El texto aprobado no se toca.

**H-CS21.6 · P2 · El prompt todavía describe el temario 2.0.**
- **Ancla:** P:L12 («en su versión 2.0»); P:L48 («El temario 2.0 … Es la fuente del contenido»); P:L49 («N11 y N12 no tienen», y N13 tampoco, `ART:L1513`); P:L50 (sólo ENM-A a ENM-C); P:L51 (sólo el expediente 0001). En cambio, P:L61 y P:L81 dicen «temario 2.1».
- **Documento:** prompt.
- **Dirección:** en la voz de quien pidió: «2.1», «N11, N12 y N13 no tienen», «ENM-A a ENM-F», y el expediente 0002 junto al 0001.

**H-CS21.7 · P2 · La 2.1 cambia las cuentas que usa la estimación.**
- **Ancla:** `PLAN:L482-L488` (~77 unidades, ~245 temas, ~84 A CONSTRUIR y «19 o más» E\*); L503-L504 (AJ: ~7 capítulos y ~12 A CONSTRUIR; guía 7: ~7 capítulos y ~6 ejemplos); L516 (guía 1: 31 unidades).
- **Medido** (filas `| U-` y `| T-` de §5, contra `Integracion-21/ART-2.0.copia.md`):
  - 91 unidades;
  - 313 temas. Son 70 más: 31 en las 7 unidades de los AJ, 7 en unidades viejas y 32 en N13;
  - 97 A CONSTRUIR. Son 17 más: 13 de los AJ, EJ-N11.8 reclasificado y 3 de N13;
  - 25 E\* (L1403);
  - la guía 1, con 37 unidades y 123 temas (tenía 92).
- **Documento:** `PLAN` (nota en §7 y §8). Las cifras no se tocan.
- **Dirección:** asentar la cuenta. Las unidades de los AJ traen 4,4 temas por capítulo, contra 3,2 de la 2.0 (243/76), y N13 tiene 8 capítulos, no ~7. El piloto recalcula por tema, y también la fila de la guía 7 y el riesgo del largo de la guía 1.

**H-CS21.8 · P2 · El temario publicado en `00-Temario/` llevaría fuentes privadas.**
- **Ancla:** `ART:L1507`, ajuste 6: el temario va «con sus rutas revisadas», sin más. Lo privado en `ART`:
  - L54-L103: rutas de `IA/IA.Knowledge.Base/`;
  - L41: Mi-Claudia;
  - L857-L878: citas literales con `KB-HV2`, `KB-HPC` y `KB-BJS`;
  - L1702-L1704.

  La regla está en `PLAN` §5.7 y en el barrido de `PLAN:L517`.
- **Documento:** `ART` (§8, ajuste 6).
- **Dirección:** el temario se publica sin las siglas, las rutas ni las citas literales de fuentes privadas (§0, «Lo privado»), y con el barrido de G5.

**H-CS21.9 · P2 · Hueco: ninguno de los tres dice cómo se ancla en una guía pública lo que sólo tiene fuente privada.**
- **Ancla:**
  - las únicas anclas de T-N4.3.4 y T-N4.3.5, T-N4.4.x, T-N4.9.x y T-N4.10.x (`ART:L857-L878`) y de U-N12.9 (L1163) son `KB-…` o `KAI-…`;
  - el prompt pide que «Toda afirmación» tenga «evidencia verificable» (P:L142);
  - `ART:L112` y `PLAN` §5.7 prohíben enlazar esas fuentes o nombrarlas.
- **Documento:** `ART` (§0, «Lo privado») y `PLAN` (nota en §5.5).
- **Dirección:** fijar la regla antes de la etapa 0. Se publica como ancla el ejemplo propio (EJ-N4.19 a EJ-N4.21 y EJ-N12.26, con su `SALIDA.md`) o una fuente oficial pública. Lo que no tenga ninguna de las dos va como criterio propio del material, sin cita y declarado así. Es técnico: lo decide la presidencia.

**H-CS21.10 · P3 · Al `PLAN` §4.2 le faltan tres dueños que fija la 2.1.**
- **Ancla:** `ART:L378`: cómo cruza el dato es de U-N4.10 y qué capa cruza, de U-N9.4. `ART:L380`: el servidor Ollama local es de T-N12.3.5, y la guía 4 remite. `ART:L381`: U-N4.8 y la «auth en MAUI» de U-N3.7 remiten a N13 (K-N13.1).
- **Documento:** `PLAN` (nota en §4.2).
- **Dirección:** agregar las tres filas.

**H-CS21.11 · P3 · El `PLAN` remite a «`ART` 2.0».**
- **Ancla:** `PLAN:L189`, L259, L263, L337, L361 y L387.
- **Documento:** `PLAN` (nota al inicio de §4).
- **Dirección:** donde dice «`ART` 2.0», rige la 2.1. Cambiaron las rutas, el catálogo y la ruta de la PPS.

**H-CS21.12 · P3 · P-N13.1 sigue con «el aviso queda pendiente».**
- **Ancla:** `ART:L1632`. Contra eso: `PLAN:L92`, AJ-2: «no Blazor Hybrid (consulta 40)», aprobado a las 15:35 (`REV:L82-L83`: «aprobó el Plan con la guía 7»); y P:L70, en la voz de quien pidió.
- **Documento:** `ART`.
- **Dirección:** P-N13.1 pasa a respondidas: el aviso se dio en el `PLAN` aprobado y está asentado en el prompt.

**H-CS21.13 · P3 · El dictamen de §9 tiene las cifras de la 2.0.**
- **Ancla:** `ART:L1564` («60 temas» sin «qué no es»), L1566 («80 A CONSTRUIR») y L1567 («25 de 243»). La 2.1 tiene 97 A CONSTRUIR y 313 temas, y los 70 temas nuevos no tienen recuento de D2 ni de D3.
- **Documento:** `ART` §9. Lo asienta el jurado; el aplicador no toca el dictamen de la 2.0.
- **Dirección:** el jurado vota la 2.1 con las cifras de la 2.1 y recuenta D2 y D3 sobre los temas nuevos.

**H-CS21.14 · P3 · Al prompt le falta la fase 594.**
- **Ancla:** P:L87 nombra sólo «su fase 537». `ART:L363` y `PLAN:L451` suman la 594 (tokens y guía de estilo) si la guía cubre estilo, y P:L156 aplica el V2 a «la app móvil».
- **Documento:** prompt.
- **Dirección:** agregar «y la 594, si la guía cubre estilo».

## 3. Lo que revisé y está bien

1. **Las 33 rutas del prompt existen** (`ls`), con los 11 conocimientos. UICascaron: `e63fe48` es el HEAD local.
2. **Los AJ están en `ART` con sus ids** (U-N1.10, U-N2.7 a U-N2.9, T-N3.1.2/4/5, U-N4.9, U-N4.10, U-N12.9, T-N12.3.4/5 y N13), y AJ-5 queda diferido en los tres. El anexo trae las filas de `PLAN` §5.3. En `ART`, `grep` da 0 para «de la casa», MyAI, PushDispatch y los hosts.
3. **Las etapas coinciden:** de la 0 a la 6, con G1 a G5, iguales en `ART` §3.3 y `PLAN` §6.1. El piloto es T-N1.1.2 (T-N7.3.3 sin cómputo), la guía 7 va última y N6 va por tramos. La marca opcional de N13 es coherente con E5 y PdC-8 en `X`.

Sigue: aplicación de consistencia · aplicador 2.1
