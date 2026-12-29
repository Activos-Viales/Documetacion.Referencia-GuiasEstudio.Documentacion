Método: ejecutor del capítulo (carta 019 §2.2), fase 1143
Fecha-hora: 2026-12-09T00:12-03:00
Quién: ejecutor de U-N6.2

# U-N6.2 · ejecución

| Ejemplo | Tema | Estado | Salida | Turno |
| --- | --- | --- | --- | --- |
| EJ-N6.6 (AC) | T-N6.2.2, T-N6.2.3 | **corrido, rc 0** | `RG/Ejemplos/Complementos/Entorno/EJ-N6.6/SALIDA.md` | 889, 890, 891, 893 (prioritario, 2 CPU, 4 GB, 0,25 h c/u; «terminado»; 83 s en total) |
| EJ-N6.4 (E) | T-N6.2.1 | existente, no se corrió | `LD/…/N5-entornos-en-contenedores/e1-que-fija-el-contenedor/` y `salidas/E5-1-que-fija-el-contenedor.txt` | — |
| EJ-N6.5 (E) | T-N6.2.3 | existente, no se corrió | `…/e4-uid-en-bind-mount/` y `salidas/E5-4-uid-en-bind-mount.txt` | — |

**Revisión de los existentes:** `LD` en `main`, `git rev-parse HEAD` = `19fa5b9b4edd788e3c94485f5fa160e2df16af5d`, sin cambios locales en `N5X/`; último commit que toca las dos salidas: `68902e4` (2026-10-11). `VIS` dice si `LD` se enlaza.

**EJ-N6.6.** Archivos: `correr.sh`, `paso.sh`, `crear.sql`, `leer.sql` y `SALIDA.md`. Volumen `guias-ej-n6-6`: A guarda `RN-0001-A` (ILUSTRATIVO) y termina (`--rm`); B, nuevo, con el mismo volumen, lo lee igual. La falla provocada: C y D sin volumen nombrado, y D da `relation "tramo" does not exist` (rc de psql 3). El volumen se borró; quedan 0 contenedores y 0 volúmenes `guias-ej-n6-6*`.
- **Digest** de `postgis/postgis:18-3.7`: `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, creada el 2026-12-07; PostgreSQL 18.7 y PostGIS 3.7.0. Es la prueba viva para T-N6.3.4 (carta §4).
- **Engine 29.10.1 y Compose v5.8.1**, leídos con `docker version` y `docker compose version`: cierran ese SIN VERIFICAR de `TR` §9. La imagen de PostGIS corrió.

**Para la mesa de escritura:**
1. Con PG 18, la imagen declara `VOLUME /var/lib/postgresql` y `PGDATA=/var/lib/postgresql/18/docker`: el `-v` va a `/var/lib/postgresql`. Montar en `…/data` no se probó.
2. **Ojo con `ART` T-N6.2.3** («no es la capa escribible»): con esta imagen, sin `-v` los datos van a un volumen anónimo, que `--rm` borra. No van a la capa escribible. Lo medido es que no pasan de C a D. Sin `--rm`, no se midió.
3. Las órdenes a mano (`docker run -d`, `docker exec`, `docker rm -f`) no se corrieron: el turno cierra cuando termina `docker run`, y un `-d` quedaría sin turno. Sus salidas van SIN VERIFICAR. Las de psql sí salieron.
4. `--user` no se usó: la imagen baja a `postgres` (uid 999) sola. No se probó con otro usuario.
5. La contraseña sale del entorno (`-e POSTGRES_PASSWORD` sin valor); al recrear no hace falta (etapa 4). Esto empalma con T-N6.1.3.

**Lo público:** en `SALIDA.md` se quitaron el nombre del host y la carga de las líneas del lanzador (regla 5). El lanzador con turno quedó fuera de `RG/`: `correr.sh` acepta `LANZAR`, y se corrió con un envoltorio de `correr-con-turno.sh` en el scratchpad. `RG/Ejemplos/Complementos/Entorno/` queda sin commit, para la presidencia.
