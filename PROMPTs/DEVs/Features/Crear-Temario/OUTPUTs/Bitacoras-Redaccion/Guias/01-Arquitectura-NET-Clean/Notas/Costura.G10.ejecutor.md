# Costura G10 (U-N4.3) · Ejecutor (fase 1234)

2026-12-09, carta 027 §2.1 y despacho 1234. Turnos 1169 (PostGIS, 10:08-10:22) y 1184 (SDK, 10:19-10:22), prioritario en i9dev: unos 18 min de contenedor. Volumen `guias-1234-g10-pg` borrado. Sin commit.

| Pendiente | Estado |
| --- | --- |
| EJ-N4.5 (E\*), carpeta con README y SALIDA | **Hecho.** `RG/Ejemplos/01-Clean/EJ-N4.5-ABM-Localidades/`, sin copiar código (`LE@1f02f40`; archivos en `5d6c943`): `EditForm … OnSubmit` L49, `SaveAsync` L199, `Grid` L157, filtro L151-L169; build 0/0; 48 pruebas `~Localidad` en verde; `/localidades` 200 con el formulario dibujado. Fila nueva en `Ejemplos/README.md`. Capítulo: L42, L93, L565 sin la marca. |
| `NotifyValidationStateChanged` (EJ-N4.11) | **Hecho, con un resultado que corrige el texto.** `FormularioDeBacheo.razor`: aviso después de `Clear`. Prueba nueva (`El_mensaje_del_servidor_se_borra…`): pasa, pero también pasa sin la línea (A) y sin la línea ni `DataAnnotationsValidator` (B): no prueba el aviso (R2). El texto lo dice (L242, L480). La causa del redibujado queda SIN VERIFICAR. |
| Región viva fuera del `@if` | **Hecho.** EJ-N4.11: `<div role="alert">` en el formulario y `<div role="status">` en la lista. EJ-N4.20: `<div role="status">` del acuse en `AbmDeTramos.razor`, en las mismas 4 líneas: no se corre ninguna línea que cite U-N4.4 (L97-L112, L101, L242). Pruebas: selectores `[data-aviso]` y `[data-acuse]`, más la región vacía. Con los archivos de antes fallan 4 de 11 (EJ-N4.11) y 1 de 54 (EJ-N4.20). Capítulo: L481, L2799 y las tres copias, iguales a `RG/` (comprobado). |
| Digest de PostGIS | **Hecho, con el de G5** (`sha256:d15ce495…`): apertura L32 y SALIDA de EJ-N4.11 (paso 14) y EJ-N4.20 (paso 15). |
| Estado final | EJ-N4.11: 179 en verde sin `Api` (52, 17, 34, 30 y 46); capítulo L94 actualizado. EJ-N4.20: 191, sin cambios. Copias iguales al original. |

**No hecho y por qué:**
- Las pruebas de la categoría `Api` (3 de EJ-N4.11 y 5 de EJ-N4.20) no se volvieron a correr: piden la base sembrada y la siembra necesita `docker exec`, que no está autorizado. En EJ-N4.11 sólo cambió el selector del aviso; en EJ-N4.20, nada. Así lo dicen las SALIDA.
- Los avisos `role="alert"` de los modales y de `errorDeBaja` en EJ-N4.20 siguen dentro de un `@if`. El texto no los nombra; no se tocaron (esta fase corrige y no agrega).
- Los pasos 1 a 13 (o 14) de las SALIDA son de la primera corrida: sus diffs y líneas son los del código de antes, y así lo dice el texto agregado.

**Para la presidencia:** la decisión del 422 (`dato` frente a `errors`), la fila de baja del caso 0.3, la errata de HC-6 y `ART:L867`, y el largo (172.727) no son de esta fase. Sigue el comentario «pendiente de la presidencia» de L1634.

**Archivos:** `U-N4.3.md`; en `RG/`: `EJ-N4.5-ABM-Localidades/` (nuevo), `Ejemplos/README.md`, y en EJ-N4.11 y EJ-N4.20 los dos `.razor`, `AbmDeTramos.razor`, 4 archivos de prueba y las dos `SALIDA.md`.
