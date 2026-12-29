| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N2 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 y §3.3 (L265-L295); `Rule-Escalas-De-Juicio` §3.3 (L105) |
| Lo que cargué de ellas | Clase de ancla por hallazgo; `C` sólo funda pregunta; colisión o ausencia de un término sólo con E1; «comportamiento no es restricción»; P0–P3 de `002` §4 |

# Refutación de N2 — Persistencia y evolución versionada del esquema

## Índice

1. [Alcance y método](#1-alcance-y-método)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Alcance y método

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/02-Persistencia-Y-Esquema-Versionado.md` (335 líneas, 31.908 caracteres), leído entero, con las siglas de su §0 (`CT/`, `P:`, `S:`, `EFL`, `MSV`, `ESQ`, `VPI`, `ARQ`, `LAB/`, `LE/`). Lo contrasté con `001`, `002` §1–§5, `MAPA` §0–§5, `N10` §3.2, §4 y §5, R1 §3 y R6 §3.3 y §5. Abrí 19 grupos de anclas (§3) con `sed -n`, `grep` y `ls`, y las tres URL de §0 con WebFetch el 2026-12-06. K asignadas: K4, K5, K6.

## 2. Hallazgos

### H-N2.1 · P1 · E2 — La semilla elegida no corre por la vía de aplicación adoptada
- **Ancla.** T-N2.4.1 apoya la semilla en «`UseSeeding` y `UseAsyncSeeding` (`MS-APL`)» (L198), y U-N2.3 adopta el script idempotente como única vía (L89, L172). La misma página, en su tabla de estrategias, dice para «SQL script»: «Runs EF seeding delegates | No» (`MS-APL`, 2026-12-06). Además `EFL` §3.3 pone las «semillas» en «SQL a mano dentro de una migración» (`EFL:L137-L139`).
- **Impacto.** EJ-N2.9 y EJ-N2.I («migrar, sembrar, levantar») quedan diseñados sobre un mecanismo que no se ejecuta con el script, y la segunda instancia los rehace.
- **Dirección.** Elegir un único mecanismo de semilla que sea coherente con la vía de aplicación (dentro de la migración, según `EFL` §3.3, o con una vía que ejecute los delegados) y declararlo con su fuente.

### H-N2.2 · P1 · E1 + E2 — El diccionario y el modelado relacional quedan sin dueño
- **Ancla.** N1 delega: «diccionario y catálogo van a N2 y N7» (`01-…:L38`). N2 «toma» el diccionario de N7 (L274). Pero `grep -c -i diccionario 07-Desarrollo-Tradicional-Scrum.md` da 0. El Plan exige «relaciones declaradas» (`P:02_PLAN-ANEXOS.md:L260`), el «rechazo de datos inválidos según el diccionario» (L206) y pruebas de «código repetido, tramo incompleto» (`P:01_PLAN-CUERPO.md:L344`). R1 §3, ítem 12, pide «Modelado de dominio y datos (diccionario, diagrama de entidades…)». N2 §1.4 excluye en bloque `IN/Temario-SDD-En-Dot.NET.md:L107-L110`, que incluye «Modelado relacional» e «Índices y restricciones» (L108-L109). Esos dos ítems no dependen de SQL Server.
- **Impacto.** Falta un tema que el proyecto necesita: claves, relaciones y restricciones únicas, de referencia y de verificación. Nadie enseña cómo el diccionario se vuelve esquema.
- **Dirección.** Agregar a N2 un tema de modelado relacional desde el diccionario. Sacar L108-L109 de la exclusión de §1.4. Asentar la frontera N2/N7 para la integración.

### H-N2.3 · P1 · E1 + E2 — No hay tema de lectura ni de consulta
- **Ancla.** El compromiso incluye «consulta de zonas y rutas iniciales» (`P:01_PLAN-CUERPO.md:L178`), y E1 es «consulta de sólo lectura» (`MAPA` §1.1). La cláusula de baja lógica dice «desaparece de consultas y mapa» (`P:02_PLAN-ANEXOS.md:L219`). Sin embargo, la cadena de §3 y los 17 temas sólo escriben. `grep -c -i linq` da 0 en N2 y en N1, y N3 todavía no existe (`ls Nucleos/ | grep -c '^03'` da 0). La única mención es la lista importada en T-N2.1.1 (`IN/Temario-Stack-Dot-NET.md:L125-L136`: «Consultas LINQ», «Tracking y No Tracking»).
- **Impacto.** El caso conducido E1 no tiene en N2 de dónde leer. Además, el filtrado de las bajas (T-N2.5.2, que hoy está «SIN VERIFICAR») no tiene base.
- **Dirección.** Agregar un tema de consulta (lectura sin seguimiento y filtrado de inactivos) en U-N2.1, o declarar qué núcleo es su dueño.

### H-N2.4 · P1 · E2 — Hay niveles que contradicen el criterio del propio documento
- **Ancla.** El criterio de L123 pone como complementario lo que piden los Bloques, «capas, cuentas, QGIS, guía, respaldo» (`P:02_PLAN-ANEXOS.md:L390`). Contra ese criterio:
  - T-N2.2.2 (cuentas por vía) figura como esencial, y se ancla en «niveles 1 y 2», que son niveles de la aplicación: el propio tema dice que «no es la autorización por niveles de la aplicación (N3)».
  - U-N2.5 figura entera como esencial, pero la baja lógica está en la columna «Qué aborda en los Bloques 1 y 2» (`P:01_PLAN-CUERPO.md:L275`, A; también B) y en «Etapa base completa + baja lógica» (`P:02_PLAN-ANEXOS.md:L294`).
  - El compromiso de C sí trae la «matriz de permisos de la cuenta de la aplicación» y la «separación de cuentas» (fila C de la misma tabla).
- **Impacto.** Hay un nivel inadecuado para noveles: un novel de 60 h carga con temas de los Bloques.
- **Dirección.** Partir los temas: la cuenta App, esencial; Técnico y Consulta, complementarias; la baja lógica, complementaria. La cláusula `P:02_PLAN-ANEXOS.md:L219` pasa a ser su evaluación.

### H-N2.5 · P1 · E1 + E4 — K4 deja de lado el Knowledge que nombró el PO sin tramitarlo, y con una afirmación falsa
- **Ancla.** La resolución funda la carga de `EFL` como «[E4 por F13]» (L286), pero F13 nombra `Migraciones-SQL-Versionadas-Esqueletos` (`001:L64`): el E4 sostiene a `ESQ`, no a `EFL`. La misma resolución dice que «`ESQ` aparece sólo en T-N2.3.4»; sin embargo, `grep -n ESQ` sólo da L38, L284, L286, L298 y L325, y T-N2.3.4 (L180) cita únicamente `EFL`. Por último, `002` §6 prevé `Excepcion-A-Un-Conocimiento` «si una comisión propone no seguir una convención», y `ESQ` 2.1 está ahí como convención de contenido.
- **Impacto.** Una decisión sobre una fuente que nombró el PO queda sin trámite y con un ancla mal clasificada, y la integración puede leerla de dos maneras.
- **Dirección.** Tramitar la excepción o elevarla. Corregir la frase sobre T-N2.3.4. Decidir con su ancla qué aporta `ESQ` como contraste (por ejemplo, `ESQ` §5.1: migración con clase de reversión) y con qué nivel.

### H-N2.6 · P2 · E2 — El script idempotente como camino esencial es un agregado; hay una solución más chica
- **Ancla.** `EFL` rige entero «desde `candidata`» (`EFL:L74`), y la fase de la PPS está SIN VERIFICAR (§8, pregunta 1). Aun así, el script idempotente se fija como esencial (L90). `MS-APL`: «For local development, `dotnet ef database update` … is usually the simplest option» y «For automated deployment, use a migration bundle». El bundle no se considera para E4.
- **Impacto.** El novel carga con un rigor de operación que el Plan no pide en forma explícita («estructura versionada», `P:01_PLAN-CUERPO.md:L343`, se cumple con migraciones).
- **Dirección.** Dejar como esenciales la migración, la instantánea y la actualización local. El script revisado pasa a complementario hasta que se fije la fase. Para E4, contrastar el script con el bundle.

### H-N2.7 · P2 · E2 — Las listas importadas no marcan nivel (F2)
- **Ancla.** T-N2.1.1 remite a `IN/Temario-Stack-Dot-NET.md:L125-L136`, que trae carga «eager, lazy y explicit», «muchos a muchos», «Data Annotations» y «Transacciones». T-N2.3.1 remite a L138-L146, que trae «Reversión de cambios» y «Administración de esquemas entre ambientes», mientras que la reversión es opcional en T-N2.3.4. EJ-N2.8, en una unidad esencial, incluye la compuerta, que T-N2.3.3 llama «complementaria».
- **Impacto.** Desborda el nivel novel sin que esté marcado como opcional.
- **Dirección.** Marcar el nivel ítem por ítem, o recortar la remisión a lo que el tema usa.

### H-N2.8 · P2 · E1 — Siete de los 17 temas no tienen pregunta identificadora (F7, `N10` §5.2)
- **Ancla.** `N10` §5.2 pide, por tema, «la identificadora de cada concepto y al menos dos guías». N2 pone las preguntas, la metodología y los ejemplos por unidad. Recuento de §4: no tienen identificadora T-N2.1.3 (la confirmación está en la cadena de §3, ítem 3, pero no en U-N2.1), T-N2.2.3, T-N2.3.3, T-N2.3.4, T-N2.4.2, T-N2.4.3 y T-N2.6.2.
- **Impacto.** La segunda instancia no tiene con qué identificar esos conceptos, y G1 y G4 de N10 fallan.
- **Dirección.** Dar a cada tema su identificadora, con su vecino, y llevar las guías al tema.

### H-N2.9 · P2 · E2 — Quedan SIN VERIFICAR puntos que la página citada resuelve
- **Ancla.** T-N2.6.2 deja SIN VERIFICAR que las cuentas deban existir en el destino. `PG-DUMP` lo dice: «Before restoring an SQL dump, all the users who own objects or were granted permissions … must already exist». T-N2.2.3 afirma que `NPG-NTS` lo detalla «sólo para EF 6.0»; la página agrega «(later versions do this automatically)».
- **Impacto.** Es una descripción inexacta de una fuente, y EJ-N2.12 queda planteado como medición de algo que ya está documentado.
- **Dirección.** Reemplazar la marca por la cita literal con su URL y su fecha.

### H-N2.10 · P3 · E2 — Ancla imprecisa en §1.4
- **Ancla.** §1.4 atribuye «`sqlcmd`» a `IN/Temario-SDD-En-Dot.NET.md:L107-L110`, pero esas líneas dicen «SQL Server», «Modelado relacional», «Índices y restricciones» y «Stored Procedures». `sqlcmd` sale de `ESQ:L50`.
- **Impacto.** La cita no sostiene lo que se le atribuye.
- **Dirección.** Citar cada término con su fuente (ver H-N2.2).

## 3. Anclas verificadas

| # | Ancla | Comando o medio | Resultado |
| --- | --- | --- | --- |
| 1 | `P:01_PLAN-CUERPO.md` L178, L233, L237, L275, L343, L344 | `sed -n` | Coinciden; L275 sustenta H-N2.4 |
| 2 | `P:02_PLAN-ANEXOS.md` L206, L228, L239, L260–L262, L386, L387, L390 | `sed -n` | Coinciden |
| 3 | `P:05_…:L85`; `S:07_…:L80`; `S:03_DOMINIO.md` | `sed -n`; `ls` | Coinciden; existe |
| 4 | `EFL` L27-L28, L72, L74, L85, L87, L88, L115, L126-L127, L148, L214-L215, L261, L262 | `sed -n` | Coinciden |
| 5 | `MSV` L7, L31-L35, §4.1, §4.3, §4.7 | `sed -n` | Coinciden |
| 6 | `ESQ` L25, L50; `VPI` L286 | `sed -n` | Coinciden |
| 7 | `ARQ` L1178, L1526, L1530, L1715, L1717, L1731, L1799, L2238 | `sed -n` | Coinciden |
| 8 | EJ-N2.1 a EJ-N2.3: capturas L16, L17, L18, V02, `IUnitOfWork.cs` | `ls` | Existen los 7 archivos |
| 9 | EJ-N2.4: `DatabaseInitializer.cs:L10-L11`; `Program.cs:L20`, `L34` | `ls`; `sed -n` | Coinciden; el clon está en `59399ba` |
| 10 | EJ-N2.5 y EJ-N2.6: Patrones L162, Deployment L200 y L331, Pruebas L159, L161 y L263, `Referencias.md:L116` | `ls`; `sed -n` | Existen y coinciden |
| 11 | `IN/Temario-Stack-Dot-NET.md` L125-L136, L138-L146, L164-L171 | `sed -n` | Coinciden |
| 12 | `IN/Temario-SDD-En-Dot.NET.md:L107-L110` | `sed -n` | **Falla parcial** (H-N2.10) |
| 13 | R6 §3.3 (L101) y §5 (L165) | `grep -n` | Coinciden |
| 14 | `MS-APL`: seis citas | WebFetch, 2026-12-06 | Coinciden; la tabla funda H-N2.1 |
| 15 | `NPG-NTS`: tres citas | WebFetch | Coinciden; «sólo EF 6.0» es inexacto (H-N2.9) |
| 16 | `PG-DUMP`: dos citas | WebFetch | Coinciden |
| 17 | «`ESQ` aparece sólo en T-N2.3.4» | `grep -n ESQ` | **Falla** (H-N2.5) |
| 18 | N7 entrega el diccionario | `grep -c -i diccionario 07-…` = 0 | **Falla** (H-N2.2) |
| 19 | §10.2: PostGIS ausente en LD; Npgsql presente; sin `.sql` | `grep -rli` = 0 y 8; `find -name '*.sql'` = 0 | Coinciden |

## 4. Lo que revisé y está bien

1. **K5 queda bien resuelta como contradicción de fase.** Está anclada en `ARQ:L1717` («en un proyecto real se usan migraciones») y en `LE/…/DatabaseInitializer.cs:L10` («a propósito»), con «comportamiento no es restricción» aplicado como manda Mesa §3.3.
2. **Las citas al Plan son literales y de la línea correcta.** Revisé 16 de 16. El tramo como eje coincide entre el Plan y SigmaVial.
3. **Las marcas de estado de los ejemplos son correctas.** Todo ejemplo «existente» existe (`ls`), y lo que falta va A CONSTRUIR con lo que demuestra.

Sigue: aplicación · aplicador N2
