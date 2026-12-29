Método: aplicador del capítulo (carta 019 §2.5), fase 1145 · 2026-12-09

# Anexo de mapeos · aplicación

**Caracteres finales (`wc -m`):** apertura 2.920; tabla 4.605; notas 3.346; ejemplo, lista y fuentes 3.367; total 14.238 (antes 12.306).

**Hallazgos:**
1. **P0, aplicado.** Nota 2: sin excepción al configurar; esquema creado en los dos (paso 5); `migrations add` sólo con TPT (L1188-L1190); TPC «no se probó [SIN VERIFICAR]»; «nada avisa» pasa a «no salta ninguna excepción», y se dice que no hubo log de EF. **Pendiente de corrida:** `migrations add` del contexto TPC de la falla, con `LogTo`, para ver advertencias. La generalización también está en `SALIDA.md:L63` y en el despacho (para la presidencia).
2. **P2, aplicado.** Filas 5 y 6: 23503 (L505, L629). Fila 7: «que en las filas 5 y 6 la base rechaza, en cambio se guarda».
3. **P2, aplicado.** Hay una línea en «Cómo se lee» que remite a `#cde-tramo` (origen y destino) y a `#cde-cat-estado` (el caso guarda el código). En la fila 10 va la alternativa. Lo verifiqué en `Caso-De-Estudio.md:L198-L199, L259-L265`.
4. **P2, aplicado.** Saqué P-11 de la fila 11 y de la nota 4. La línea «La última fila la pidió… (`REV`, AJ-8 b)» sale del texto y queda acá: la fila 13 viene de AJ-8 b. La nota 1 está reescrita para el lector, sin «el temario dejaba».
5. **P2, aplicado.** Nota 4: se explica qué es el SRC. Se guarda en 4326 y se mide en 5348, ILUSTRATIVOS, y remite a T-N2.2.3 y EJ-N2.10 (despacho 1145). El SRID con que quedó la línea de SRID 0 va [SIN VERIFICAR]. **Pendiente de corrida:** `ST_SRID` de esa fila.
6. **P2, aplicado.** Fila 11: el paquete `Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite` 10.0.3 (`L22`) y «al configurar el proveedor» (`Fila11Geometria.cs:L23`).
7. **P3, aplicado.** EF Core 11: «en desarrollo, pide .NET 11».
8. **P3, aplicado.** Ancla `L19-L22, L30`. Abrí nuget.org el 2026-12-09: EF Core 10.0.16, «Last Updated 12/8/2026»; Npgsql 10.0.4, «11/20/2026», con la dependencia «Microsoft.EntityFrameworkCore (>= 10.0.15 && < 11.0.0)». Las dos URL van en fuentes.
9. **P3, aplicado.** Fila 13: la entidad trae `CostoInternoPorKm` (L991), y la proyección pide `Codigo` y calcula la resta en la base (L994). Lo que el DTO evita publicar es ese costo.
10. **P3, sin cambio aquí.** Es de `SALIDA.md` (paso 7, `-- filas` vacío; paso 8, sin la redirección a `/tmp/anexo-*.txt`), y el aplicador no edita `RG/`. Va a la presidencia.
11. **P3, sin cambio.** El nombre del archivo lo fija el despacho (`Anexo-Mapeos.md`). Va a la cohesión.
12. **P3, aplicado.** En «Cómo se lee» hay una entrada por necesidad: repetido (2, 8, 9), referencia inexistente (5 y 6, y la 7 donde no puede), otra forma en la base (4, 10, 11), ocultar sin borrar (12). La fila 1 no entra porque no prueba un rechazo (`SALIDA.md`, sin 23503 en la fila 1).

**Rechazos:** ninguno.
