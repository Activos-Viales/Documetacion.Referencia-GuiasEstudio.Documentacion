# G1-EF · Refutación del diseño (fase 1826)

Refutador, mié 16/12/2026 08:04. Leí `Diseno.md` (07:57) y `Fuentes.md` (`FU`). `P2` = la parte 2 en `origin/main` (`02be85b`); `TEM` = el temario; `ML` = https://learn.microsoft.com/en-us. Abrí hoy cinco páginas de ML (las que se citan). No corrí nada.

**Veredicto: 0 P0, 8 P1, 10 P2.** Las citas del diseño resisten. Lo que cae es la ruta de los pasantes, la prueba de los dos mapeos nuevos y lo que trae la base heredada.

## 1. Fidelidad a las fuentes

- **Resiste.** Las dos citas de «Resetting all migrations», literales, con «Test both paths before deployment» (ML/ef/core/managing-schemas/migrations/managing, 2026-12-14); los «4 different workflows» y Model First (ML/ef/ef6/modeling/, 2025-02-03); doce líneas de `P2` citadas, doce correctas.
- **F1 · P1 · La base primero está citada a medias.** «Scaffold once only» da dos caminos: migraciones, o «Manually update the entity types and EF configuration when the database changes»; y «Repeated scaffolding» nombra `OnModelCreatingPartial` y las plantillas T4 (ML/ef/core/managing-schemas/scaffolding/). La tabla de §2 sólo trae `scaffold --force`. Falta la base primero sostenida a mano, la respuesta oficial más corta a «base primero y después clase».
- **F2 · P1 · La entidad sin clave ante una migración: sin fuente y sin ejemplo.** ML/ef/core/modeling/keyless-entity-types no dice si la migración le crea una tabla. §4 lo deja «hasta que corra el ejemplo», pero EJ-N2.17 no tiene migraciones (§4, parte 3) y EJ-N2.19 no tiene esa entidad: nadie lo mide. De memoria [SIN VERIFICAR]: con sólo `HasNoKey` EF la lleva a una tabla y la migración la crea, al revés de lo que el diseño espera.
- **F3 · P1 · Los parámetros de salida no tienen piso.** ML/ef/core/querying/sql-queries no nombra `Direction` ni `OUTPUT` (sólo «construct a `DbParameter` and supply it as a parameter value»), y Npgsql los desaconseja (`FU` §3). §5 dice «la forma que corra» y no dice qué pasa si no corre ninguna. Fijar el orden: la fila que devuelve el `CALL` (oficial en PostgreSQL, `FU` §3), después el parámetro `InputOutput`, y si ninguna, SIN VERIFICAR en el tema con remisión al DAO.
- **F4 · P2.** «La hipótesis se confirma» sube el verbo. Las fuentes confirman que Model First existió y que EF Core no lo tiene; qué recuerda quien pidió es una inferencia, y va como pregunta en la entrega.

## 2. Coherencia con la guía

- **C1 · P2.** `P2:L2097` arma SQL con `'{Codigo}'` y `ExecuteSqlRawAsync` («constantes de la prueba»). T-N2.7.6 va a llamar malo a eso, y §6 no lista la remisión ni por qué allí se tolera.
- **C2 · P2.** Tras el fallo de D-EF, el contexto sigue dando por guardado el bacheo del km 13 (el `SaveChangesAsync` ya lo aceptó). Es la lección del `ReloadAsync`, y falta en el caso que falla.
- **C3 · P2.** INY usa `FromSqlRaw` con texto armado. El analizador de EF puede avisar (EF1002, de memoria, SIN VERIFICAR), y `SALIDA.md` publica «0 Warning(s)» (L70). Hay que preverlo: el aviso es evidencia a favor.
- La unidad de trabajo, el DAO y la variante D quedan intactos; el control D-EF-1 es correcto y necesario.

## 3. Las palabras de quien pidió

- **R1 · P1 · La segunda estrategia que nombra descansa en un tema opcional.** T-N2.8.4 (esencial) usa los pasos 1 a 3 de EJ-N2.19, que son el *scaffold*. La orden, `Name=`, `--no-onconfiguring`, `--force` y la clase parcial sólo se enseñan en T-N2.8.2, opcional (`TEM:L513`), y T-N2.8.5 lo pide como requisito. La alternativa de §8.4 no es optativa: T-N2.8.2 sube a complementario, o T-N2.8.4 lleva el ciclo entero.
- **R2 · P1 · La ruta no cambia en el diseño.** `TEM:L472` (T6–T7, «hasta 51 h») dice «U-N2.3 con T-N2.8.1»: T-N2.8.4 no entra, y §3 sólo avisa que las horas no se miden. `TEM:L476` dice que U-N2.9 «no entra en la ruta», y T-N2.7.6 hace correr su ejemplo. Faltan el texto nuevo de L472 y L476 y las horas estimadas, con rango.

## 4. Ids y cuentas

- **Resiste.** T-N2.7.6, T-N2.8.4, T-N2.8.5, EJ-N2.19, CON-9 y CON-10 están libres; 344 temas, 124 en la guía 1 y 31 en N2, por id único.
- **I1 · P1 · La decisión 7 choca con una regla literal.** `TEM:L1544`: «un modelo por fila con su migración» y «Cada fila está compilada en EJ-N2.15, y una fila sin compilar no se publica»; su README: trece contextos, cada uno con migración y prueba. «Extender EJ-N2.15 no agrega prueba» es falso: agrega la de F2. Las filas 14 y 15 van a EJ-N2.15.
- **I2 · P2.** La fila de U-N2.8 suma E7, pero T-N2.8.4 usa E3 y C5, que no están en la fila.

## 5. Los ejemplos

- **E1 · P2.** El bloque (a) enseña tres métodos y las variantes corren dos: `SqlQuery` no tiene variante propia.
- **E2 · P2.** Paso 2 de EJ-N2.19: el *scaffold* dentro del proyecto deja un `#warning` con la cadena, salvo `Name=` y `--no-onconfiguring` (`P2:L4347`). El diseño no fija la orden.
- Versiones, imágenes, base sin puertos y turno: declarados; el turno es estimado y lo dice. Sin `tests/`: coherente con EJ-N2.17 y EJ-N2.18 de hoy.

## 6. Público y privado

- **V1 · P1.** La marca «esencial (pedido de quien pidió, D63)» llega a la tabla pública: `00-Temario/README.md` copia el paréntesis de la marca (L96). Un id de decisión interno no es un motivo didáctico. Va el motivo (quien viene de procedimientos lo necesita), y D63 queda en el control de cambios.
- **V2 · P2.** `Visibilidad-Fuentes.md` no figura entre lo que cambia; la ampliación de la guía 6 sumó sus filas (L65).

## 7. Lo que falta

- **F5 · P1 · La base heredada no trae procedimientos, y el procedimiento sigue fuera de la migración.** `P2:L7479` dice que «lo crearía una migración», T-N2.7.6 lo repite en E4, y su único ejemplo lo crea con `esquema.sql`. Y `base-existente.sql` no tiene ninguno, cuando el público viene justo de ahí. El *scaffold* lee «tables, columns, constraints, and indexes» y vistas; que no lea procedimientos ni funciones es medible. Sumar una función a la base existente: el paso 8 la muestra perdida y se repone con `migrationBuilder.Sql` («Stored procedures», «Functions», página *managing*). Une los dos pedidos.
- **F6 · P2.** Cuándo `SqlQuery<T>` y cuándo la entidad sin clave: «Unmapped types… don't have keys defined and cannot have relationships» (*sql-queries*). El tema enseña las dos sin criterio.
- **F7 · P2.** El recuadro tiene que decir la diferencia que más pesa para este público: en SQL Server el procedimiento devuelve filas (`FromSql` con `EXECUTE`, sin componer); en PostgreSQL eso es una función.
