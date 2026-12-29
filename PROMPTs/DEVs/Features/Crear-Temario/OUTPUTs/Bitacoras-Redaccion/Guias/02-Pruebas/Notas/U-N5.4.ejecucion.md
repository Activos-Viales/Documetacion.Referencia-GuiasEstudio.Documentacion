Método: ejecutor del capítulo (carta 019 §2.2; despacho 1149)
Fecha-hora: 2026-12-09T11:5x-03:00
Quién: ejecutor de U-N5.4 (fase 1149)

# U-N5.4 · Ejecución

| Ejemplo | Estado | SALIDA.md | Turnos |
|---|---|---|---|
| EJ-N5.8 (AC) | **corrido**: 10 de 10 en verde; falla 1 rc 1 (5 rojas); falla 2 rc 1 (5 rojas) | `RG/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/SALIDA.md` | 1231 (esquema), 1237 (verde y falla 2), 1243 (falla 1); 1232, 1234 y 1240 fallidos |
| EJ-N5.13 (AC, compl.) | de la 1221: hueco en T-N5.4.2 | — | — |
| Testcontainers (T-N5.4.3) | compilada, `[Explicit]`, sin corrida (P-3) | sale `Skipped` | — |

Turnos `prioritario` 2/4, unos 23 min. Compose con `pedir_turno_perfil` y override fuera de `RG/`. Cancelados: 1231 (lo canceló una consulta mía al final; el esquema salió rc 0), 1232 (no compiló la variante), 1234 (error mío con `DateTime`). 1240 terminó sin llegar a las pruebas.

**Para la escritura:**
1. Verde (`tramos_app`, no superusuario, en `tramos_aplicacion`): alta con `ana.carga` y fecha en el reloj de la base; un `INSERT` con `2000-01-01` guarda la hora del servidor; un `UPDATE` no reescribe autor ni fecha del alta; bacheo «detectado»; `DELETE`, `DISABLE TRIGGER` y `SET ROLE tramos_duenio` dan 42501; límite: guarda `otra.persona`.
2. Falla 1 (`postgres`): 5 rojas (cuenta, 2 `DELETE`, disparador, `SET ROLE`); las 5 de fecha y autor **pasan igual**.
3. Falla 2 (los permisos sueltos de ID-1, sin el rol): autor `tramos_app` en cada alta, sin error; bacheo 42501.
4. `Bacheos` sin fecha ni autor: el 4.º criterio de HC-8 no se prueba.
5. Base: dos veces no llegó a `Healthy` con 0,5 CPU (el registro termina en `post-bootstrap initialization ... ok`); con 1 CPU tardó 107 s.

**Para la presidencia:**
1. Cuando ID-1 sume fecha y autor, `tramos_app` tiene que entrar en `tramos_aplicacion`; con sus permisos de hoy pasa la falla 2.
2. Los roles `tramos_aplicacion` y `tramos_qgis` se crean en `20-cuentas.sh`, con la cuenta de administración. Que la migración los cree bajo `SET ROLE tramos_duenio` (sin `CREATEROLE`): SIN VERIFICAR.
3. La salida muestra `guias-g2a-n58` (el `-p` del despacho); el `compose.yaml` dice `name: ej-n5-8`.

**Decisiones técnicas (se avisan):** pruebas en un proyecto que referencia Infrastructure de EJ-N3.15 por ruta; `--artifacts-path /tmp` con el repo en sólo lectura (ningún `bin/` ni `obj/` en `RG/`); esquema sin `--idempotent`; las pruebas escriben y confirman: base nueva por corrida (`down -v`), porque `tramos_app` no borra; servicio `pruebas` con perfil; `pruebas/cuentas-y-permisos.sql` y `sin-el-rol.sql`. Sumado a `Ejemplos.sln` y `Ejemplos/README.md`.

**Encendido:** `docker ps -a --filter name=guias-g2a-n58` da 0; sin volúmenes ni redes `guias-g2a-n58*`. `RG/` sin commit.
