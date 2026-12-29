| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N2 |
| Corrige | — |
| Secciones leídas | `Mesa-De-Expertos-A-Pedido` 3.3: §3.2 y §3.3 (L265-L295); `Rule-Escalas-De-Juicio` §3.3 (L105-L125); `Excepcion-A-Un-Conocimiento` §3 (L84-L106); `001` entero; `002` §1–§6; `003`; `MAPA` §0, §1, §2 N2, §3, §4 K4–K6, §5; `N10` §5.2 y §5.4 |
| Lo que cargué de ellas | Quien aplica verifica; `C` sólo funda pregunta; la unidad de aplicación es el documento; P0–P3 de `002` §4 |

# Aplicación — N2 Persistencia y evolución versionada del esquema

## Índice

1. [Hallazgos y decisiones](#1-hallazgos-y-decisiones)
2. [Comprobación posterior](#2-comprobación-posterior)

## 1. Hallazgos y decisiones

Siglas como en §0 del documento. Páginas web abiertas el 2026-12-06: `MS-APL`, `NPG-NTS` (además con `curl` y `grep`), `PG-DUMP`; para aplicar, `MS-SEED`, `MS-QF` y `MS-TRK`. Ningún hallazgo es de clase `C`, así que no hace falta sección de preguntas abiertas: las preguntas nuevas van a §8 del documento.

| Hallazgo | Verificación de la evidencia | Decisión | Cambio (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N2.1 · P1 · E2 | `MS-APL`, tabla: fila «SQL script», «Runs EF seeding delegates: No». `EFL:L137-L139` pone las «semillas» en una migración. Se sostiene | Aplicar | Mecanismo único: operaciones de datos en la migración, con dos fuentes (`EFL` §3.3; `MS-SEED`: «seed data is represented by migration operations»). `UseSeeding` queda como lo que el script no ejecuta. §3, T-N2.4.1, U-N2.4, EJ-N2.9, EJ-N2.I | `grep UseSeeding` sólo da T-N2.4.1, y lo da como «Qué no es» |
| H-N2.2 · P1 · E1+E2 | `grep -c -i diccionario 07-…` = 0. N1 «diccionario y catálogo van a N2 y N7» está ahora en L39 (el aplicador de N1 corrió la línea). `P:02:L260` «relaciones declaradas», `L206`; `IN/Temario-SDD-En-Dot.NET.md:L108-L109`. Se sostiene | Aplicar | T-N2.1.4 «Del diccionario al esquema relacional», con su nivel; §1.2 suma la capacidad 12 como parcial; §1.4 deja L108-L109 adentro; frontera N2/N7 en §6 y §8 (pregunta 6). API de EF para índices únicos: SIN VERIFICAR | §1.4 cita L107 y L110; T-N2.1.4 existe y tiene fila de preguntas |
| H-N2.3 · P1 · E1+E2 | `grep -c -i linq` en N2 = 0; en N1 = 1, pero es LINQ del lenguaje (T-N1.0.1), no consulta a la base. `ls Nucleos \| grep -c '^03'` = 0. `P:01:L178` «consulta de zonas y rutas iniciales». Se sostiene | Aplicar | T-N2.1.5 «Consulta de sólo lectura» (`MS-TRK`, `AsNoTracking`), en U-N2.1. T-N2.5.2: filtro global `HasQueryFilter` (`MS-QF`), que reemplaza el SIN VERIFICAR | T-N2.5.2 ya no dice SIN VERIFICAR; `IN/…Stack:L132-L133` está asignado |
| H-N2.4 · P1 · E2 | `P:01:L275-L276`: «Baja lógica» en la columna «Qué aborda en los Bloques 1 y 2» (A y B). `L277`: «cuentas de técnico y de consulta» en los Bloques de C; «matriz de permisos de la cuenta de la aplicación» en el compromiso. `P:02:L219`, `L294`. Matiz: U-N2.5 no era «entera» esencial (QGIS ya era complementario), pero la baja lógica sí. Se sostiene en lo que corrige | Aplicar | Nivel de U-N2.2: cuenta App esencial, Técnico y Consulta complementarias. Nivel de U-N2.5: T-N2.5.2 complementario; la evaluación es la cláusula `L219` | Las fichas de nivel citan `L277` y `L275-L276` |
| H-N2.5 · P1 · E1+E4 | `grep -n ESQ` da L38, L284, L286, L298 y L325; T-N2.3.4 citaba sólo `EFL`. `001:L64` nombra `ESQ`. `002` §6 prevé la excepción. Se sostiene | Aplicar en parte | §7.1: se corrige la frase falsa y la clase de ancla (F13 sostiene leer `ESQ`; la realización se funda en `MSV:L31-L35` y `P:01:L233`). `ESQ` §5.1 entra como contraste opcional en T-N2.3.4 (`ESQ:L96`). **No se escribe la ficha** de `Excepcion-A-Un-Conocimiento`: su análisis de caminos (§5.3) es diseño y no le toca al aplicador. Queda elevada a la integración (§8, pregunta 7), con la resolución como provisoria | T-N2.3.4 cita `ESQ:L96`; §7.1 ya no dice «sólo en T-N2.3.4» |
| H-N2.6 · P2 · E2 | `EFL:L74` «desde `candidata` rige todo este documento». `MS-APL`: «For local development, `dotnet ef database update` … is usually the simplest option» y «For automated deployment, use a migration bundle». Se sostiene | Aplicar | §2, desacuerdos 2 y 3; U-N2.3: la actualización local es esencial (T-N2.3.1); script idempotente complementario (T-N2.3.2) con contraste script frente a *bundle* para E4; evaluación DoD 4 sin script; mermaid | «script idempotente» sólo aparece como complementario o como adopción de `EFL` |
| H-N2.7 · P2 · E2 | `IN/Temario-Stack-Dot-NET.md:L125-L146`: L130 «Data Annotations», L131 «muchos a muchos», L134, L135, L143, L145. EJ-N2.8 traía la compuerta. Se sostiene | Aplicar | Nivel por ítem en T-N2.1.1 y T-N2.3.1; L135 a T-N2.1.3 (opcional); EJ-N2.8 marca lo esencial y lo complementario | Cada línea de L126-L146 tiene tema y nivel |
| H-N2.8 · P2 · E1 | Recuento en la v1.0: sin identificadora T-N2.1.3, T-N2.2.3, T-N2.3.3, T-N2.3.4, T-N2.4.2, T-N2.4.3 y T-N2.6.2 (7 de 17). `N10` §5.2 pide «la identificadora de cada concepto y al menos dos guías». Se sostiene | Aplicar | En cada unidad, una tabla de preguntas por tema: identificadora, vecino y dos guías | 19 temas y 19 filas de preguntas; `diff` de los identificadores: coinciden |
| H-N2.9 · P2 · E2 | `PG-DUMP`: «Before restoring an SQL dump, all the users who own objects or were granted permissions on objects in the dumped database must already exist». `NPG-NTS` (por `curl`): «If you're using EF 6.0, … (later versions do this automatically)». Se sostiene | Aplicar | T-N2.6.2 y T-N2.2.3 con la cita literal, la URL y la fecha; EJ-N2.12 pasa de medición a demostración | No queda «sólo para EF 6.0» ni «a medir en EJ-N2.12» |
| H-N2.10 · P3 · E2 | `IN/Temario-SDD-En-Dot.NET.md:L107-L110` = SQL Server, Modelado relacional, Índices y restricciones, Stored Procedures; `sqlcmd` está en `ESQ:L50`. Se sostiene | Aplicar | §1.4: cada término con su fuente | §1.4 cita L107, L110 y `ESQ:L50` |

## 2. Comprobación posterior

- **El documento es uno solo.** Se reescribió §4 completa, no por parches; §3 (mermaid y cadena de 10 preguntas), §5, §6, §7.1, §8 y §9 quedaron alineados. Comandos: `grep -c '^- \*\*T-N2\.'` = 19 y `grep -c '^| T-N2\.[0-9]\.[0-9] | «'` = 19.
- **No se agregó contenido que ningún hallazgo pida.** Las preguntas nuevas de §8 (5, 6 y 7) salen de H-N2.1, H-N2.2 y H-N2.5.
- **Al pie:** §11 «Control de cambios» (1.0 comisión; 1.1 esta aplicación) y última línea `Sigue: integración (WF3) · presidencia` [E1: `tail -n 1`].
- **Para la integración:** el documento de N1 cambió durante esta corrida (lo editó su aplicador), así que su línea L38 ahora es L39; el documento de N2 cita L39.

Sigue: integración (WF3) · presidencia
