| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | integrador de estructura de la versión 2.1 (carta `EXP2/evidencia/005-carta-integrador-estructura-2-1.md`), fase 1134 |
| Documento | `ART`: 2.0 con la sección de la guía 7 de la presidencia (236.103 caracteres, 1.474 líneas, `wc -m`) → 2.1 sin bloques (303.045 caracteres, 1.633 líneas) |

# Integración de estructura de la versión 2.1

Edité sólo `ART`, con Edit y en cambios acotados. Insumos: carta 002 §1-§2, providencia §3, `REV` entero, ENM-D, ENM-E y ENM-F 1.1 enteros con sus `.aplicacion.md`, N13 §1, §6, §7 y §9, y `PLAN` §4. Las anclas `ART:L<n>` de las enmiendas son de la 2.0: hasta L1074 coinciden, y después corren 4 líneas.

## Lo aplicado

| Punto | Sección | Cómo quedó |
| --- | --- | --- |
| Cabecera (§2.1) | cabecera | Versión 2.1; estado «EN REVISIÓN: jurado de la versión 2.1 (fase 1135)»; autor con «integración de la 2.1 (cartas 005 y 006 del expediente 0002)». La revisión de quien pidió pasó del estado a §12 |
| D1-D3 (U-N1.10) | §5.1.2, §4.3.1, §4.3.3 | Fila después de U-N1.1, T-N1.10.1 a .8 y párrafo con metodología, guías y ejemplos; T3 con núcleo y cierre; EJ-N1.20 al cerrar U-N3.1 |
| D2 | §5.1.2 | U-N1.3: «elige el ciclo de vida (el cómo del registro, en T-N1.10.3)»; T-N1.3.2 remite |
| D4, D15 | §4.1.1, §4.1, §4.3.3 | Dueños nuevos y cuentas en [CUENTA 2.1]; ruta T6–T7 |
| D5-D11 | §5.1.3 | Tres secciones con su mermaid; U-N2.7 a U-N2.9 y sus once temas; D10 en T-N2.1.3, T-N2.1.4, T-N2.2.1 y la metodología; el anexo con sus 13 filas |
| D12-D14 | §5.1.4, §9 | T-N3.1.2 a controladores; T-N3.1.3 «Validación, códigos y ProblemDetails»; T-N3.1.4 y T-N3.1.5; EJ-N3.16 |
| D16 | §3.1, §5.1.3 | Tabla de versiones; Npgsql 10.0.3 como excepción declarada a la regla |
| E1-E5, E7, E8 | §5.1.5 | U-N4.9 después de U-N4.1 y U-N4.10 después de U-N4.6; T-N4.3.2 completado; T-N4.3.4, T-N4.3.5, T-N4.4.6, T-N4.9.1 a .3 y T-N4.10.1 a .4; T-N4.4.1 a .5 ampliados; T-N4.6.1 con su pregunta nueva; hoja mínima propia, costura, EJ-N4.19 a 4.21 |
| E6 | §5.8.2, §9 | U-N9.4 pide U-N4.10; T-N9.4.7 reescrito; EJ-N9.6 sobre EJ-N4.21; reparto de N9:L58 en «Correcciones de texto» |
| E9 | §4.2, §4.3.3, §4.5, §6 | Flecha N4 → N9 «panel, interop, costura»; T5 «U-N4.1 → U-N4.9 → U-N3.3»; U-N4.10 complementaria; capacidades 2 y 8 |
| Aviso de ENM-E §6 | §4.4 | K-I.5 se ancla en `LF-INS`, no en `LF-REF` |
| F-1 (barrido) | todo `ART` | «la casa» → «de referencia» o «guía de referencia» en §3.1, §5.4.1, §5.5.1 (L970 de la 2.0, que ENM-F señaló fuera de su barrido), §5.6.1, §6, §10 y §11. `grep -ci casa` = 1, sólo en la fila 2.1 de §12, que nombra el barrido; `grep -ci 'pushdispatch\|myai\|i9dev'` = 0 |
| F-2 | §5.4.1, §5.6.1 | Línea de la suscripción en la metodología de N11; T-N12.1.3 con el proveedor; propósito de N12 con los tres proveedores |
| F-3 a F-7 | §5.6.1, §5.1.5 | U-N12.9 después de U-N12.2, con sus cinco temas; T-N12.3.4 y T-N12.3.5; tabla de configuración; aviso de datos en T-N12.7.2; EJ-N12.25 y 12.26; versiones. El token de capas que ENM-F pide a N4 va en T-N4.4.4, y la remisión de N4 a U-N12.9 en una sola línea (E7 y F-6 juntos) |
| Guía 7 (§2.3) | §1.1, §3.1, §4.1, §4.1.1, §4.2, §4.3.1, §4.3.2, §4.3.3, §7, §8, §2.1, §2.2 | Siete guías y dos complementos; N13 como núcleo de la 7, derivado de A; marca opcional; RL-6; flecha `N1 & N3 & N4 & N5 & N9 --> N13`; dependencia de UICascaron declarada (e63fe48, fases 537 y 594, RelevamientoVial); E5 con N13 |
| K-N13.1, K-N13.4 | §4.4, §5.1.4, §5.1.5 | Elevadas a la integración y adoptadas: U-N4.8 remite a la guía 7 y T-N4.8.1 y T-N4.8.3 quedan como alias de T-N13.3.1 y T-N13.8.1; U-N3.7 remite a T-N13.6.5 |
| Anexo de mapeos (§2.4) | §4.1.1, §5.1.3, §8 | Nombrado en las piezas de la guía 1 y en el árbol del repo (ajuste 8) |
| Cuentas (§2.5) | §3.3, §4.1, §4.1.1, §6, §7, §8 | 15 «[CUENTA 2.1]» |
| Preguntas abiertas | §10 | P-ENM-D.1 y P-ENM-D.2, con su recomendación, sin vencimiento; P-N13.1 a P-N13.3 (aviso de Blazor Hybrid, reportes de fricción, semilla de conocimientos) y una línea sobre U-1 a U-5 |
| §12 (§2.7) | §12 | Fila 2.1 con AJ-1 a AJ-4 y AJ-6 a AJ-10, AJ-5 diferido, y los cuatro ítems |
| Lo privado (§2.9) | §0 | La «Regla de este documento» dice que los `KB/` son fuente interna y que el texto de las guías no los enlaza ni nombra su origen |

## Las marcas y su línea

- `<!-- INSERTAR: FUENTES -->`, §0: **L87**, después de la tabla de siglas. No existía: la agregué en una línea sola.
- `<!-- INSERTAR: N13 -->`, §5.7: **L1214**, donde la dejó la presidencia.
- `<!-- INSERTAR: CATALOGO -->`, §6: **L1347**, al final de §6. No existía: la agregué.
- `<!-- INSERTAR: FUENTES -->`, §11: **L1603**, después de la tabla de fuentes principales. No existía: la agregué.

## Contradicciones y lo que no pude aplicar

1. **P-ENM-D.1, ¿al piloto o a quien pidió?** ENM-D la dirige al piloto, y la carta manda a §10 «como pregunta para quien pidió». Va en la tabla de quien pidió, como P-ENM-A.3, con «Quien pidió; lo mide el piloto».
2. **Node 22 (ENM-E, costura del bundle) y Node 26.14.0 (N11, guía 4)** conviven en `ART`. Son contextos distintos y no los unifiqué; lo resuelve el piloto.
3. **T-N4.3.4.** ENM-E dejó la marca «a la integración». La dejé «sin fuente en el Plan», por el criterio de §3.1: el compromiso pide la consulta, no el orden ni el paginado.
4. **«El árbol (§7)» de la carta.** El árbol del repo está en §8; el «Árbol» de §7 es el de los ejemplos del caso. Nombré el anexo en §8 y en §4.1.1, y en §7 sólo cambié la cuenta.
5. **Siglas que usa el texto integrado y que no están en §0:** `REV`, `PLAN` (cito `CT/OUTPUTs/Plan-De-Desarrollo.md`), `MS-HOST`, `MS-MW`, `MS-DI`, `MS-DIN`, `MS-DIG`, `MS-REG`, `MS-FS`, `MS-CT`, `MS-REL`, `MS-INH`, `MS-CPLX`, `MS-KEYS`, `MS-IDX`, `MS-CONV`, `MS-QF`, `MS-CLI`, `MS-SCAF`, `MS-MIG`, `MS-LOG`, `MS-TX`, `MS-APIS`, `MS-JS`, `NPG-NTS`, `SER`, `TMIN`, `KB-DT`, `KB-BJS`, `KB-HV2`, `KB-HPC`, `KB-HPR`, `KB-BSDD`, `KB-BV2`, `LF-INS`, `NODE-REL`, `UIC`. Son siglas nuevas, de la carta 006 (Bloque-FUENTES). Si alguna falta en su bloque, la presidencia la toma de la cabecera de ENM-D, ENM-E o N13. En §0 sólo amplié dos filas existentes: ENM-D a ENM-F y N13.
6. **Ids nuevos de la integración:** P-N13.1 a P-N13.3 (`grep -c 'P-N13'` en `ART-2.0.copia.md` y en N13 = 0; los creé yo). Ningún id existente cambió; T-N3.1.3 conserva id y pregunta, y cambió de título, como manda D14.
7. **No apliqué:** las filas del catálogo de los ejemplos nuevos ni la carpeta `Ejemplos/07-Movil/` en detalle (carta 006); las unidades de N13 (bloque); §9, «Dictamen», salvo tres correcciones de texto de núcleos. Las cuentas quedan para la presidencia.

Sigue: inserción de bloques · presidencia
