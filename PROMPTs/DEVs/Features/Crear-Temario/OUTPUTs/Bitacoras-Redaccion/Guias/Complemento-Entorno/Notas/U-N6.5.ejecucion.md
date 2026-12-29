Método: ejecutor del capítulo (carta 019 §2.2; despacho 1148), fase 1148
Fecha-hora: 2026-12-09T10:46-03:00
Quién: ejecutor de U-N6.5 (con H-2)

# U-N6.5 · ejecución

| Ejemplo | Tema | Estado | Salida | Turnos |
| --- | --- | --- | --- | --- |
| EJ-N6.11 (AC, integración; 1.ª parte) | T-N6.5.1, .2, .4 | **corrido, rc 0** | `RG/Integracion/ID-1-Compromiso-Desde-Cero/SALIDA.md` | 1153 y 1187 (esquema), 1168, 1193, 1200 (compose), 1209, 1212, 1215 (repeticiones) |
| EJ-N6.12 (AC) | T-N6.5.3 | **corrido, rc 0** | `RG/Ejemplos/Complementos/Entorno/EJ-N6.12/SALIDA.md` | dentro de 1193 y 1200 |
| EJ-N6.9 (E\*) | T-N6.5.1 | existente, no se corrió (pide `sdk:10.0.404`, fuera del despacho) | sin salida registrada | — |
| H-2 | ficha | A CONSTRUIR en I5 | — | — |

Turnos `prioritario` 2 CPU, 4 GB, todos «terminado»; unos 25 min de cómputo. Compose con `pedir_turno_perfil` (tarea 189) y un override fuera de `RG/` con etiquetas y límites.

**EJ-N6.9:** `LD@19fa5b9` (`main`); último commit de `TSD/Dockerfile` y `compose.yaml`: `95a96df` (2026-11-27). `TSD/compose.yaml:L10`, clave en claro.

**Para la escritura:**
1. Falla de T-N6.5.2: con `pruebas/sin-espera.yaml`, la API arranca 0,5 s después de la base y da 500 (`Connection refused`) de 3 a 14 s, hasta que el servidor definitivo escucha por TCP. Tabla con horas en `SALIDA` §3.
2. `pg_isready -h 127.0.0.1`: el temporal de la inicialización escucha sólo por socket (registro). Sin `-h` no se probó.
3. `up --wait` no espera a que la API atienda (sin healthcheck; Compose igual dice `Healthy`): una vez dio `curl: (56)`. Los guiones esperan `/capas`.
4. Restaurar sobre la base nueva falla (`schema "topology" already exists`); se recrea con `dropdb`/`createdb -O tramos_duenio`. Permisos iguales (`diff`); las cuentas las crea el servicio, que es lo que suma Compose a EJ-N2.12.
5. `down` deja el volumen y `up` dice `Skipping initialization` (§7). Que `up` recree la API con código nuevo: SIN VERIFICAR.
6. Avisos de terceros: fila de PostGIS en `THIRD-PARTY-NOTICES.md`, con licencias leídas en las imágenes y la de docker-postgis por la API de GitHub.

**Decisiones técnicas (se avisan):** `db/esquema.sql` versionado, generado sin editar (se generó dos veces, igual); zonas y rutas montando `EJ-N2.12/sql/datos.sql`; sólo `tramos_duenio` y `tramos_app`; `name: guias-id1`; el panel sin `depends_on`; claves con `--env-file ../../../viales.env`.

**Sin explicar:** 3.ª corrida, el paso 3 no llegó a 200 en 2 min y la API registró una «Exception» en el arranque; esos registros no se guardaron. La 4.ª y la 5.ª lo repitieron sin falla. Va en `SALIDA` §3 y §4.

**Encendido:** `docker ps --filter name=guias-id1` da 0 y no quedan volúmenes `guias-id1*`. Los otros `guias-*` vivos no son de esta fase y no se tocaron. `RG/` queda sin commit.
