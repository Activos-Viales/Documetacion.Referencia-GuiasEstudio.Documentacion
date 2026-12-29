# U-N2.6 · EJ-N2.I · ejecución (fase 1215, ola 3, pieza 2)

| Ejemplo | Estado | Salida | Turnos |
| --- | --- | --- | --- |
| EJ-N2.I (AC) | construido y corrido, verde | `RG/Ejemplos/01-Clean/EJ-N2.I-…/SALIDA.md` y `README.md` | 1134 (cancelado) y 1135 migración; 1138/1139 ayer; 1141/1142 nueva (descartada); 1145/1146 nueva; 1147 restaurada. `prioritario`, i9dev, 09:31–09:40 |

**Qué es.** Una copia de EJ-N3.16 (último paso de la cadena), sin pruebas, más el catálogo y la semilla de EJ-N2.9 (`Catalogos/`, `Semilla/`, dos FK) y la migración `CatalogoYSemilla` generada con `dotnet ef`, sin editar (igual a la de EJ-N2.9 por `diff`). Tres guiones y `comun.sh`. La «otra computadora»: contenedor y volumen nuevos; repo montado en sólo lectura, copiado sin `bin/`/`obj/`, `HOME` vacío.

**Lo medido**:
- 2.1: `dotnet ef` sin `dotnet tool restore` da rc 1 («Run "dotnet tool restore"…»).
- 2.2: base inexistente, tres migraciones `(Pending)`.
- 2.3 (falla provocada): la API levanta sin migrar; `/capas` 200; `GET /api/tramos?ruta=RN9999` 500 en ProblemDetails; el registro: `3D000: database "tramos" does not exist`. No es 42P01: la base ni existe.
- 2.4–2.5: `database update` crea la base y aplica las tres; la segunda, «No migrations were applied».
- 2.6: la ruta da los 2 tramos sembrados y no `RN99990040` (cargado ayer); el sembrado por `Guid`, 200. Conteos: 2, 2, 6, 2, 3, 2 y 3 migraciones.
- host: `pg_dump -Fc` de ayer (12.955 bytes) → `createdb tramos_de_ayer` + `pg_restore --exit-on-error` rc 0.
- 3.1–3.2: sobre lo restaurado, historial con las tres, `database update` no aplica nada, la ruta da 3 tramos con el mismo `Guid`.
- Digests: SDK `sha256:212fe4cb…efe61e`; PostGIS `sha256:d15ce495…3f21269` (prueba de T-N6.3.4).

**Decisiones técnicas que se avisan:**
1. Base de código: EJ-N3.16 + semilla de EJ-N2.9, para que «levantar» sea la API real de la cadena. El alcance cubre U-N2.2 (T-N2.2.1), U-N2.3, U-N2.4 y U-N2.6. **No integra** U-N2.5 (EJ-N2.11), la geometría (EJ-N2.10) ni las cuentas por vía: cada uno trae su migración y no entran. Dato para la marca de cohesión ART §7 / TR §3.
2. Sin pruebas propias: las de EJ-N3.16 chocan con la semilla. La prueba es el guion.
3. U-N2.6 entra como restauración en una base aparte de la computadora nueva; restaurar sobre la base ya sembrada no se probó (SIN VERIFICAR, en el README).
4. `EJ-N2.I` no se sumó a `Ejemplos.sln` de la raíz (archivo común): queda para la presidencia.

**Lo descartado:** la 1.ª corrida de 2 (1141/1142): el `grep` del registro no mostraba la excepción. Guion corregido y repetido con base y volumen nuevos.

**Del host,** fuera de `docker run` con turno y de las versiones: `docker image inspect` (digests), `docker exec` en mis bases (`pg_isready`, `pg_dump`, `createdb`, `pg_restore`, `psql`) y `docker stop`. Exceden la lectura de la carta 019 §2.2: se avisa.

**Al terminar:** nada mío encendido (`docker ps --filter name=guias-`), volúmenes borrados; `guias-ia-` y lo ajeno, sin tocar.
