# U-N2.6 · Ejecución (fase 1145, carta 019 §2.2)

| Ejemplo | Estado | SALIDA | Turnos |
| --- | --- | --- | --- |
| EJ-N2.12 Volcado y restauración | AC, **construido y corrido** | `RG/Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/SALIDA.md` | 978 (esquema, falló: NETSDK1004, faltaba el build), 1000 (esquema), 1015 (origen), 1019 (sin cuentas), 1023 (con cuentas); 2026-12-09, 06:08 a 07:02 ART, casi todo en cola; cómputo, unos 3 min |
| EJ-N2.I | A CONSTRUIR: se construye en la ola 3 | — | — |

**Qué quedó medido** (imágenes `sdk:10.0.403` y `postgis/postgis:18-3.7`, PostgreSQL 18.7):
- El esquema sale de `Inicial` de EJ-N2.7 con `dotnet ef migrations script --idempotent`, sin copiar ni tocar la cadena. El archivo trae la marca BOM, y `psql -f` lo aplica sin error.
- El volcado trae tablas, datos, `__EFMigrationsHistory`, `OWNER TO` y 14 `GRANT`, 2 de ellos por columna; ningún `CREATE ROLE`. `pg_dumpall --roles-only --no-role-passwords` vuelca las cuentas aparte.
- **La falla provocada** (sin las cuentas): con `ON_ERROR_STOP` se detiene en la línea 37 (rc 3); sin él, 18 errores `role … does not exist` y **rc 0**: los datos quedan completos, las tablas son de `postgres` y no queda ningún permiso; `tramos_app` no puede entrar.
- Con las cuentas creadas antes: `diff` de `\dt` y `\dp` contra la base de ayer, **iguales**, tanto con texto y `psql` (restaurado por la dueña, sin superusuario) como con el formato personalizado y `pg_restore`. Las 7 pruebas por cuenta dan lo mismo que en el origen.

**Decisiones técnicas que se avisan:**
1. Las cuentas: `tramos_duenio` (dueña, aplica migraciones), `tramos_app`, `tramos_tecnico` y `tramos_consulta`, con los permisos de `sql/permisos.sql` (consulta lee; la aplicación lee, da de alta y modifica tramos, y no borra; el técnico da de alta tramos y corrige sólo código y ruta, por columna), sacados de T-N2.2.2 y de la matriz del caso. Son ILUSTRATIVAS. Si EJ-N2.10 fija otros nombres, se unifican. Los permisos van en un script, no en una migración.
2. Cada guion corre dentro de su contenedor de PostGIS (arranca el servidor, hace su paso y se cierra): uno por turno. Los contenedores de PostGIS corren sin `--user`: el volumen nuevo es de root y el servidor tiene que ser dueño de sus datos.
3. Saqué de `1-origen.sh`, después de la corrida, una rama para quitar la BOM que no se ejecutó: la salida es la misma.

**Para la presidencia:**
- El digest de `postgis/postgis:18-3.7` no se leyó; la versión, 18.7, sale de la cabecera del volcado.
- Del host: `docker run` con turno y `docker volume rm` de los dos volúmenes `guias-ej-n2-12-*`, borrados (rc 0). Las corridas, sobre una copia de `RG/`. Sin commit ni push.
- La carpeta no suma fila al catálogo `Ejemplos/README.md` ni proyecto a `Ejemplos.sln` (no tiene proyectos .NET): queda para la presidencia.
- Los techos declarados en los turnos suman 1,35 h, por encima de la hora de la carta, aunque el uso real fue de minutos (falta mía al declararlos).
