# Aplicación de la refutación · G1

| Campo | Valor |
| --- | --- |
| Tipo | aplicación (carta `EXP2/evidencia/012` §3.3) |
| Fecha | 2026-12-08 |
| Objeto | `Trazado.md` 1.0 → 1.1, con `Trazado.refutacion.md` |

| H | Verificación | Decisión | Cambio en `Trazado.md` |
| --- | --- | --- | --- |
| H1 P1 | N2 núcleo `02-…md:L308`: EJ-N2.7 cubre T-N2.1.4, .1.1, .1.5 y T-N2.3.1, «en PostgreSQL… primera migración» [E1] | Aplicado (partición) | §3 caps. 14, 16 y 19: EJ-N2.7 en tres tramos (modelo sin base; lectura como código; migración y salida tras el cap. 17); §8 cadena y ola 2; §9 hacia adelante |
| H2 P1 | Boceto apilado; LC-00 §3.8 (`Veredicto-y-Especificacion.md:L139`) rotula «Web API REST con OpenAPI», «EF Core · PostgreSQL con PostGIS», «.NET 10 y C#» [E1] | Aplicado | §6: flechas obligatorias hacia el núcleo; boceto con núcleo central y capas alrededor; textos 14 a 17 con los rótulos literales de LC-00; pedido a LG-02 sobre 12 a 17 |
| H3 P2 | `ART:L1432`: EJ-N1.21 «por capa»; EJ-N1.22 «autorización antes de autenticación» [E1] | Aplicado | §3 caps. 4, 7 y 30; §9 |
| H4 P2 | EJ-N1.20 en ola 3 (§8); ADR = cap. 12 [E1] | Aplicado | §6: paso 2 → EJ-N1.21; ADR pasa a paso 5, antes de la persistencia; boceto renumerado |
| H5 P2 | `ART:L620` y `L453`: cierre de U-N1.9 «con U-N5.2» [E1] | Aplicado | §4, guía 2, con la frontera T-N1.5.3 / U-N5.2; §3 cap. 10 |
| H6 P2 | `PLAN:L366`: lo privado necesita ancla pública; EJ-N4.13 trae `Dialog` y `Wizard` (N4 `04-…md:L305`) [E1] | Aplicado | §3 cap. 35 (EJ-N4.20) y cap. 36 (EJ-N4.13; EJ-N4.19 y EJ-N4.20), resto SIN VERIFICAR |
| H7 P3 | (a) `ART:L1428` ✓; (b) `ART` §4.2: `N2 & N3 & N4 --> N6b`, frente a `PLAN:L468` N1, N3, N4; (c) `ART:L620`, el recorrido entra por U-N7.4 ✓; (d) ✓ | (a), (c) y (d) aplicados; (b) rechazado: el trazado sigue `ART`, que es el que fija las dependencias | §4 guía 7 y Entorno; §1 RL-5; §7 `related` con las guías 4 a 7; §9 la diferencia `ART`/`PLAN` para la coordinación |
| H8 P3 | `ART:L473`: U-N1.6 «evaluación hacia adelante» con U-N6.5 [E1] | Aplicado | §2 cap. 11 (sin id ajeno en el índice); §9 |
| H9 P3 | `ART:L600` (DAL), `L238-L240` (A, B, C), `L175` (C2) [E1] | Aplicado | §2: partes sin código de núcleo; glosas de DAL (cap. 2), B y C (cap. 26) y C2 (cap. 41); §7 `audience` sin perfiles. Los títulos fijos de `ART` no cambian |
| H10 P3 | `ART:L225` (partición) frente a `PL` §3 [E1] | Aplicado | §10, `PL` punto 9: frontmatter, `traces`, `related` y anclas por documento parcial |
| H11 P3 | `grep -n`: `ENM-E` E1 a E6, E9 y §2 D1, D3 a D5; `ENM-A` A1, A2, A4 y §2; `ENM-D` D1, D2, D5 a D14, D16; `ENM-F` F-6 (L143, la escala de capas) existen y tratan lo que la fila cita [E1] | Aplicado | Cabecera, «Otras lecturas»: anclas comprobadas |

**Comprobaciones finales** [E1]: `Trazado.md` 1.1 tiene 49.5xx caracteres (tope 50.000); §2 sigue con las mismas 37 unidades y 123 temas (las glosas no agregan ids); la última línea no vacía no cambia. Copia de la 1.0 fuera del repo, en el scratchpad de la sesión.

**No rediseñé:** las particiones de H1 y H3 son las que propone la refutación; el orden de capítulos de §2 no cambia.

Sigue: coordinación de los trazados · V-COO
