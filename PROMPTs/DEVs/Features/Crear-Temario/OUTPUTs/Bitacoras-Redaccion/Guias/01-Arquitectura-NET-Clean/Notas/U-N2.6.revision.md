# U-N2.6 · Revisión (fase 1145, cap. 23)

2026-12-09. Voces: revisor PostgreSQL y .NET que no escribió, V-EDL y V-NOV. Contrasté con la `SALIDA.md` de EJ-N2.12 (pasos 0 a 3.5), sus guiones y `sql/`; `PA` L228, L262 y L390; `ART:L718`, `L742-743`, `L1477`; DET §3.6; N §4.6; `TR` §1, §3, §4 y §9; `CDE` §3.1 y §5.2; U-N2.2; `VIS`; el Profile; `PL` §4, §5, §7 y §9. Abrí PostgreSQL 18 (doc. 18.7) *SQL Dump*, *pg_dump* y *pg_restore*: las 13 citas son literales.

**G1:** pasa. Apertura completa, ejemplo base con seis campos, siete partes y siete filas por tema, remisiones con marca de etapa 6. **G2:** sin P0. Ninguna fuente privada ni host; el Plan, según la carta 019 §5. Cada salida está en `SALIDA.md`; lo no corrido, SIN VERIFICAR; EJ-N2.I, ola 3. Quedan pendientes la revisión y el digest (H6). **G4** (lectura crítica, umbral PROPUESTA, PP-2; no aprueba ni rechaza): ninguna de las cinco preguntas contiene su término. Las más débiles:
- La tercera de T-N2.6.1, «¿Qué parte de lo que la base usa todo el tiempo no viaja…?». El novato puede contestar «los índices» o «las conexiones».
- La de T-N2.6.2, que es la de `ART`. «Cargar el volcado» casi nombra la restauración.

## Hallazgos

1. **P2 · «Las migraciones dan las tablas vacías» choca con T-N2.4.1.** Anclas: l.6, l.60 y l.226. Según `ART:L737` y N H-N2.1, la semilla viaja en la migración, y U-N2.4 va antes que este capítulo. Dirección: escribir «las tablas y la semilla del catálogo, pero no los tramos cargados ni los permisos», y agregar que en EJ-N2.7 `Inicial` las deja vacías (paso 0).
2. **P2 · Se generaliza el código 0.** Anclas: l.21, l.275 y l.439 («Sin las cuentas, `psql` termina con 0»), que contradice l.438. Lo medido: da 0 sin `ON_ERROR_STOP` (paso 2.3) y 3 con esa opción (paso 2.2); `pg_restore` va SIN VERIFICAR (l.411). Dirección: «sin las cuentas y sin `ON_ERROR_STOP`…».
3. **P2 · Falta el paso 0.** Anclas: l.10 («reproduciendo los guiones 1 a 3») y l.135-143. El guion 1 aplica `generado/esquema.sql` (`1-origen.sh`, paso 2), y ese archivo sólo lo crea el paso 0 del `README.md`. Dirección: copiar textual el `docker run` del paso 0 del `README.md` (desde la raíz), y decir que `generado/` no se versiona (M4).
4. **P2 · Las órdenes sueltas dependen del guion.** Anclas: l.145-150, l.357-362 y el anexo l.446-457. Las órdenes andan porque `comun.sh` arranca el servidor (`docker-entrypoint.sh postgres`) y exporta `PGUSER=postgres` para el socket. El capítulo no lo dice, y la plantilla parece autónoma. Dirección: una frase en T-N2.6.1, parte 4: «el guion arranca el servidor y administra como `postgres` por el socket; cada cuenta entra por TCP con su clave» (`comun.sh`), y un comentario igual en la plantilla.
5. **P2 · `template0`: la cita se rebaja y la plantilla no la cumple.** La l.283 cita «you must create it yourself from template0», la l.413 dice «recomienda», y la plantilla (l.450) usa `createdb` sin `-T template0`. Va contra `PL` §7, que pide conservar los calificativos de la fuente. Dirección: escribir «la documentación pide», y en la plantilla agregar el comentario «la documentación pide `-T template0`; EJ-N2.12 no lo usó». **Pendiente de corrida** (presidencia): el guion 3 con `createdb -T template0 --owner=tramos_duenio tramos`.
6. **P2 · Faltan el digest y la revisión.** La carta 019 §4 pide capturar el digest de `postgis/postgis:18-3.7` (prueba viva de T-N6.3.4), y no se leyó (l.24, notas de ejecución). La revisión espera el commit (l.24, l.262 y l.480). Dirección: **pendiente de corrida** (presidencia): `docker image inspect --format '{{index .RepoDigests 0}}' postgis/postgis:18-3.7`, que va a `SALIDA.md` y a «Dónde». La revisión se pone al hacer el commit.
7. **P3 · Ancla equivocada para B y C.** Anclas: l.92 y l.301 («`ART` §5.1.3, ficha de U-N2.6»). La ficha (`ART:L718`) no habla de B ni de C; lo dicen DET §3.6 (`DET:L237`) y N §4.6: «B y C no difieren». Dirección: cambiar el ancla.
8. **P3 · Cita del Plan cortada.** Ancla: l.116. La cita termina en «Consulta: lee todo» y quita «; no modifica ni lee cuentas de la app» (`PA:L262`). Dirección: completarla hasta «no modifica» o cerrarla con «…». Para la cohesión, porque U-N2.2 hace lo mismo: «anexos, L228» no le sirve al lector, porque es la línea de un índice y no del Plan. Para la parte 6, «respaldo probado una vez con cuentas y permisos» (`PA:L269`) es un ancla mejor.
9. **P3 · Rótulos que no coinciden con lo que muestran.** La l.152 dice que se omiten las líneas de `Rutas` y `Zonas`, pero también faltan las de `CREATE TABLE`, `OWNER TO` y los `GRANT` de `__EFMigrationsHistory` (paso 1.7, l.72, 78 y 241-243). La l.383 dice «las siete pruebas de cada cuenta», pero son siete en total, entre las tres cuentas (paso 3.4). Dirección: corregir los dos textos.
10. **P3 · Dos afirmaciones sin medir.**
    - l.211: «una clave al azar que cambia en cada corrida». `pg_dumpall` corrió una sola vez (paso 1.9). Dirección: SIN VERIFICAR, o una cita de la doc de `pg_dumpall`.
    - l.395: «tres celdas». En U-N2.2, l.394, «la aplicación cambia la superficie» también figura «sin medir», y el paso 3.4 la mide (`UPDATE 1`). Dirección: contar de nuevo contra esa tabla.
11. **P3 · V-NOV.**
    - `--network none`, `-w` y `:ro` no se explican (l.140-142 y l.314-317). Dirección: media frase, o remitir a T-N6.2.3.
    - Las letras `d D x t m` quedan SIN VERIFICAR (l.381). Dirección: que el aplicador abra PostgreSQL 18 *Privileges*, la tabla de abreviaturas de ACL (URL SIN VERIFICAR: `docs/18/ddl-priv.html`), y la cite.
12. **P3 · EJ-N2.I con dos alcances.** La l.267 dice «U-N2.2 a U-N2.6» (`TR` §3, fila 23) y la l.415 dice «U-N2.2 a U-N2.4» (`ART:L1477`, I5). Dirección: dejar los dos con su fuente, o mandar la errata a la cohesión.

## Lo que está bien

- Las cifras (18 errores, rc 3 y 0, 8.614 y 6.416 bytes, 4/4/14 y TOC 28) y los extractos de `\dp`, `pg_restore --list` y `pg_dumpall` coinciden con `SALIDA.md`.
- La falla provocada cambia una sola variable, y lo no corrido está declarado.
