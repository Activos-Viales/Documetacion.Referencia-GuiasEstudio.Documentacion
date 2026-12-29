# U-N2.6 · Aplicación (fase 1145, cap. 23)

2026-12-09. Los 12 hallazgos aplicados; ninguno rechazado. Dos quedan **pendientes de corrida** para la presidencia.

| # | Decisión | Qué cambió |
| --- | --- | --- |
| 1 | Aplicado | Apertura, T-N2.6.1 partes 1 y 6: las migraciones dan las tablas y la semilla del catálogo (T-N2.4.1), no los tramos ni los permisos; `Inicial` de EJ-N2.7 las deja vacías (paso 0) |
| 2 | Aplicado | Apertura («Qué demuestra»), T-N2.6.2 partes 1 y 6: código 0 «sin `ON_ERROR_STOP`», 3 con él; `pg_restore` sin cuentas, SIN VERIFICAR |
| 3 | Aplicado | T-N2.6.1 parte 4: el `docker run` del paso 0, textual del `README.md`; `generado/` no se versiona. «Qué deja»: el paso 0 entra en la comprobación |
| 4 | Aplicado | T-N2.6.1 parte 4: el guion arranca el servidor; sin `-U`, `postgres` por el socket; cada cuenta por TCP con su clave (`comun.sh`). Remisión igual en T-N2.6.2 parte 4 y comentario en la plantilla; `comun.sh` en Fuentes |
| 5 | Aplicado | «recomienda» → «pide … from template0»; comentario en la plantilla. **Pendiente de corrida:** guion 3 con `createdb -T template0 --owner=tramos_duenio tramos` (comentario en el texto) |
| 6 | Aplicado como marca | **Pendiente de corrida:** `docker image inspect --format '{{index .RepoDigests 0}}' postgis/postgis:18-3.7`, a `SALIDA.md` y a «Dónde» (comentario en la apertura). La revisión, con el commit |
| 7 | Aplicado | Ancla de B y C: `DET` §3.6, «Metodología», en las dos partes 3 |
| 8 | Aplicado | Cita de L262 completada («no modifica ni lee cuentas de la app»); parte 6 de T-N2.6.1 con «respaldo probado una vez con cuentas y permisos» (anexos, L269). «anexos, L228» no se cambió: es de la cohesión, como en U-N2.2 |
| 9 | Aplicado | Rótulo del paso 1.7: también se omiten las de `__EFMigrationsHistory` salvo su `COPY`; «siete pruebas, repartidas entre las tres cuentas» |
| 10 | Aplicado | Clave de `\restrict`: cita de *pg_dumpall* (`--restrict-key`: «generate a random one as needed»); que cambie entre corridas, sin medir. Celdas: 3 de la app (sin medir o SIN VERIFICAR en U-N2.2) y 4 ILUSTRATIVAS (consulta y técnico) |
| 11 | Aplicado | `--network none` (remite a T-N6.2.2, que lo define), `:ro` (T-N6.2.3) y `-w`, en media frase. Letras `d D x t m`: abrí PostgreSQL 18 *Privileges* (doc. 18.7), tabla «ACL Privilege Abbreviations», y las cité; URL a Fuentes |
| 12 | Aplicado | Los dos alcances de EJ-N2.I con su fuente (`ART` §7 I5 y `TR-G1` §3 fila 23); comentario para la cohesión |

**Fuentes nuevas abiertas** (2026-12-09, doc. 18.7): `docs/18/app-pg-dumpall.html` y `docs/18/ddl-priv.html`, citas literales.

**G4** (PROPUESTA, PP-2): las dos preguntas débiles quedan como están; no son hallazgos.

**Para la cohesión:** «anexos, L228» y L262 son líneas de un índice del Plan (también en U-N2.2); alcance de EJ-N2.I.

**Caracteres finales (`wc -m`):** apertura 5.114; T-N2.6.1 19.061; T-N2.6.2 18.923. Total 43.098 (antes 38.588). 14 `####`.
