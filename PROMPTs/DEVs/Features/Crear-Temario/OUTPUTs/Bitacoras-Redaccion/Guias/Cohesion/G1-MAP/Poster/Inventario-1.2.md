# LG-01E · inventario de la extensión (la nueva sobre la vigente 1.1 = 1.2) · 2026-12-17

La vigente es la **1.1** (última fila del control de cambios del LEEME: la aplicación subió la 1.0). Por eso este
inventario, la nota y los recortes llevan «1.2» donde el pedido decía «1.1». Fuentes: Diseno.md §7 (filas 14 y 15
firmes; la 16, vista, fuera porque el anexo no la tiene), cotejado con T-N2.7.6 (`U-N2.7.md`), el anexo de la
cohesión (`01-Arquitectura-NET-Clean/Anexo-Mapeos.md`, filas sumadas por la 1828) y los ejemplos leídos con
`git show c0919ba:` (EJ-N2.15 y EJ-N2.17 «D con EF»). **Manda lo que corrió.**

## 1. Elementos

| # | Elemento | Texto literal | De dónde (archivo:L) | ¿Corrió? |
| --- | --- | --- | --- | --- |
| E0 | Necesidad (panel nuevo, E) | «leer lo que calcula la base, con una función, filas 14 y 15» | Anexo-Mapeos.md:L10 | — (prosa) |
| 14a | Caso · ejemplo vial · dueño | «Entidad sin clave» · «Bacheos de un tramo que devuelve una función de la base» · T-N2.7.6 | Anexo-Mapeos.md:L38 | sí |
| 14b | Configuración | `HasNoKey().ToTable("BacheosDeTramo", t => t.ExcludeFromMigrations())`, y la lectura con `FromSql($"SELECT * FROM bacheos_de_tramo({tramoId})")` | Anexo-Mapeos.md:L38; código en EJ-N2.17 `ContrasteDbContext.cs`:L58-L59 | sí: EJ-N2.15 SALIDA.md:L2002-L2008; EJ-N2.17 SALIDA.md:L341-L348 (F-1) |
| 14c | Qué queda en la base | «Ninguna tabla `BacheosDeTramo` (L2000); la función `bacheos_de_tramo`, que crea la migración con `migrationBuilder.Sql` (L2001). El `Where` de LINQ va alrededor de la función, con el `Guid` como parámetro (L2002-L2008), y no queda ninguna entidad seguida (L2011). Con sólo `HasNoKey()`, la migración crea la tabla `BacheosDeTramo` (paso 24, L2094-L2095)» | Anexo-Mapeos.md:L38 | sí: EJ-N2.15 SALIDA.md L2000, L2001, L2002-L2008, L2011, L2094-L2095 (cotejadas una por una en c0919ba) |
| 15a | Caso · ejemplo vial · dueño | «Función mapeada» · «Área bacheada de un tramo, calculada en la base» · T-N2.7.6 | Anexo-Mapeos.md:L39 | sí |
| 15b | Configuración | `HasDbFunction(…).HasName("area_bacheada_m2")` sobre un método estático, que fuera de una consulta lanza `NotSupportedException` | Anexo-Mapeos.md:L39; EJ-N2.17 `ContrasteDbContext.cs`:L61-L62 | sí: EJ-N2.15 SALIDA.md:L2073, L2078; EJ-N2.17 SALIDA.md:L350-L356 (F-2) |
| 15c | Qué queda en la base | «La función `area_bacheada_m2`, que crea la migración con `migrationBuilder.Sql` (L2071). El `Select` la llama dentro del SQL: `area_bacheada_m2(t."Id")` (L2073); un tramo sin bacheos da 0 (L2077). Fuera de LINQ, `NotSupportedException` (L2078)» | Anexo-Mapeos.md:L39 | sí: EJ-N2.15 SALIDA.md L2071, L2073, L2077, L2078 |
| T14, T15 | Celdas del tablero | 14 y 15 con su letra E (las dos celdas libres de la grilla 5 × 3) | tablero de la 1.1 | — |
| — | Fuera | vista como entidad sin clave (Diseno §7 fila 16: no está en el anexo ni corrió), `SqlQuery<T>`, procedimientos (`CALL`), parámetros, SQL Server (Diseno §7 «Fuera») | Diseno.md §7 | Q y P-OUT corrieron en EJ-N2.17, pero no son filas del anexo |

Las configuraciones coinciden letra por letra con las filas 14 y 15 del anexo de la cohesión; la definición en
piezas está en `Inventario-1.2.casos.json`, lista para entrar.

## 2. Medidas: la reserva no alcanza

Reserva declarada: R1 «Lugar para una fila nueva (ad.)», 60-1912 · 4114-4771 = **1852 × 657** (`alto_min` 480,
pensada para **una** fila). Medido con `Lamina.poste(…, dibujar=False)` del generador:

| Forma | Fila 14 | Fila 15 | Con panel E (175 + 30) y carril (32 + 40) | Falta |
| --- | --- | --- | --- | --- |
| Completa, ancho de carril (1820) | 1113 (cabeza 209, placa 486, calzada 36, corte 348) | 835 (149, 330, 36, 286) | ≈ 2241 | **1584** |
| Mínima (código ≥ 52, base en un renglón) | 744 | 647 | ≈ 1684 | **1027** |
| Lado a lado (902 cada uno) | 2037 | 1470 | — | `FromSql(…)` mide 1934 px en Mono 60 y el poste tiene 866 |

Corrimientos medidos, ninguno suficiente sin mover carriles: quitar los bloques reubicables de S-B (fichas y
mojón, 1656 × 800) da una franja de 3548 × 657, donde los postes lado a lado (1740) miden 1175 y 835; sacar la
banquina (911 + 40) deja una R1 de 1608 y la forma mínima pide 1684. Conforme a la regla de extensión (§3.3.6:
«si no entra, se informa un bloqueo con opciones medidas, no se rehace en silencio»), **los postes 14 y 15 no se
dibujan** en esta versión.

## 3. Opciones para decidir

1. **Hoja compañera** «Lo que se mapea fuera de las tablas» (A3 apaisado, mismo pórtico con el panel E y los dos
   postes completos), con las celdas 14 y 15 del tablero de la LG-01E remitiendo a ella. No mueve nada aprobado.
   Recomendada.
2. **Rehacer la franja inferior** (banquina, R1, S-B y leyenda) para un carril E: mueve lo aprobado; no se mide
   aquí porque es otra composición.
3. **Sólo el tablero:** celdas 14 y 15 con «→ T-N2.7.6» y sin carril: cabe, pero deja una consulta sin su poste
   (falla la prueba de 10 segundos en «la línea y la base»).
