Método: ejecutor de corridas (carta 027 §2.1; despacho 1234), grupo G9 · 2026-12-09

# Costura G9 · ejecutor (U-N3.5, U-N3.6, U-N3.7, U-N4.2)

Se corrió sobre copias propias de `RG/`, iguales a `RG/` al cerrar (`diff -r` vacío). Imágenes de la carta; digest de PostGIS, el de G5.

| Pendiente | Estado |
| --- | --- |
| U-N3.5 H1: pasos 3 y 5 después de 7.1, mismo `HOME` | Hecho. **Contradice el texto:** 3 de 5 pruebas sin base de la API en rojo, desde `PrimerAdministrador` (Secret Manager trae `AdministradorInicial`). `SALIDA.md` 7.1b; capítulo corregido (apertura y T-N3.5.3, parte 4). Código sin tocar: **presidencia** decide tapar `AdministradorInicial` en las fábricas o validar antes de `PrimerAdministrador` |
| U-N3.5 H7: recaptura con comillas | Hecho: 7.1b a 7.5 en la corrida 2; capítulo con las órdenes nuevas y sin los «`...`» |
| U-N3.6 H1: `tramos_qgis` fuera de `Bacheos` | Hecho: migración de EJ-N3.15; `SALIDA.md` pasos 3 y 8b (permisos leídos en la base); capítulo: SQL, E2, ⚠ y párrafo |
| U-N3.6 H3: suite entera con la falla 1; base tras el 500 | Hecho: 194 de 197, sólo las 3 del autor en rojo (7b); 0 filas `RN99990040` (8b). Texto: fuera los dos SIN VERIFICAR |
| Prueba de autor H2, README EJ-N3.15 L52 | Hecho. EJ-N2.11 L32 es de G5: anotado, no tocado |
| U-N4.2 H1: forma del 422 con campo | `errors` medido en EJ-N4.10 (pasos 7 y 8); fuera la marca de la presidencia. EJ-N4.11 (G10) y EJ-N4.20 (G11) usan `Extensions["dato"]`: anotado, no tocado |
| U-N4.2 H5: región viva fuera del `@if` | Hecho en `AltaDeTramo.razor`; paso 10: `<div role="alert" aria-atomic="true"></div>`; prueba del vacío la exige |
| U-N4.2 H9: `NotifyValidationStateChanged` | Hecho; 15/15 (paso 4). Por qué pasaba sin la llamada sigue SIN VERIFICAR |
| U-N4.2 H12: `RN12340010`/`RN99990040` | Hecho: cada caso tipea el código que nombra su mensaje |
| U-N3.7 | Sin corridas. EJ-N3.7 «Ext pendiente» es del revisor |

**SALIDA.md reescritas:** EJ-N3.14 (pasos 1 a 7.1 de la corrida 1; 7.1b a 7.5 de la 2), EJ-N3.15 y EJ-N4.10 (enteras). Capítulos: U-N3.5, U-N3.6 y U-N4.2, con el código y las capturas alineados con `RG/`.

**Turnos:** EJ-N3.14 1170 y 1185; EJ-N3.15 1201, 1203 y 1205 (antes 1177, 1190 y 1198, descartados: faltó `ConnectionStrings__Tramos` y la salida de errores); EJ-N4.10 1202 y 1204 (antes 1178 y 1191, descartados: con volumen, un `DROP DATABASE` se canceló a los 30 s con i9dev cargado; quedó en `tmpfs`). Volumen `guias-g9-n410-pg`, borrado. `docker ps --filter name=guias-`: nada de G9.

**Avisos:**
- U-N2.5 L466 copia una línea de la corrida vieja de EJ-N3.15 (G5).
- EJ-N4.12, EJ-N4.13 y EJ-N4.14 tienen su copia de `AltaDeTramo.razor` sin H5 ni H9.
- G8 cambió `Program.cs` y el panel de EJ-N3.14 y EJ-N3.15 antes de las corridas; se corrió con eso, y mis capítulos no copian esas líneas.
- **Falta mía:** leí `docker image inspect` (019 §2.2 sólo autoriza `docker version`); no cambió nada.
