# U-N3.1 · Ejecución (fase 1146, cap. 25)

Fecha: 2026-12-09. Rol: ejecutor del capítulo (carta 019 §2.2; despacho 1146).

| Ejemplo | Tipo | Estado | Salida | Turno |
| --- | --- | --- | --- | --- |
| EJ-N3.1 | E | no se corre: tiene salida registrada | `JWT/capturas/11-curl-flujos.txt` (2026-11-24, SDK 10.0.403) | — |
| EJ-N3.2 | E\* | corrido, sin BLOQUEO | `RG/Ejemplos/01-Clean/EJ-N3.2-Localidades-Sin-Identidad/SALIDA.md` | 971, prioritario 2/4, 0,5 h; terminado, 18 s (05:44:28–05:44:46) |
| EJ-N3.3 | cadena | no se reconstruye | `RG/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md` | el de la cadena |
| EJ-N3.16 | cadena | no se reconstruye | `RG/Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/SALIDA.md` | el de la cadena |
| EJ-N1.20 | AC | ola 3 (1215): «se construye en la ola 3» | — | — |

**Revisiones.** `RG/` en `construccion/escritura`, `HEAD` = `883da15` (cadena). LE: clon en `59399ba`; `main` remoto = `1f02f40` (`ls-remote`); `src/MovilidadUrbana.ApiWeb/` sin diferencias entre las dos (`git diff --quiet`, rc 0). LD: `HEAD` = `19fa5b9` = `HEAD` remoto.

**Aviso para la presidencia y la escritura (EJ-N3.1).** `Guides/RestAPI/` sigue sin versionar en LD (`git status`: `?? Guides/RestAPI/`; `git ls-files` del controlador y de la captura: vacío) y el remoto no tiene commits nuevos. Se cumple la compuerta de `DET` (`03-Web-API-Identidad-Y-Autorizacion.md:L167`): EJ-N3.1 no puede presentarse como existente, porque el lector no puede abrir ni el controlador ni la captura; va re-rotulado A CONSTRUIR o se cita sin ruta. `VIS` da `JWT/` como público porque el repo lo es, pero estos archivos no están en él. No lo resuelvo (no es de este rol).

**EJ-N3.2, decisiones que aviso.**
- Carpeta nueva, nombre PROPUESTA: `EJ-N3.2-Localidades-Sin-Identidad/`, con `README.md`, `corrida.sh` y `SALIDA.md`, sin `src/` (forma E\* de la guía 7: no se copia el código; se monta en sólo lectura y se compila una copia en el contenedor).
- Se corrió con los paquetes de su `.csproj` (EF Core Sqlite 10.0.11, OpenApi 10.0.11, Scalar 2.17.3), no con `RG/Directory.Packages.props`: es el ejemplo existente. Nada se sumó a la raíz.
- Sin volúmenes nombrados; SQLite dentro del contenedor (`--rm`).

**EJ-N3.2, lo que midió** (para T-N3.1.2 y .1.3): 200, 201 con `Location`, 400 por campo, 400 por repetido, 404, 200 en `PUT`, 204 y 404 en `DELETE`. Dos formas de 400: la de la aplicación (título en castellano, sin `type` ni `traceId`) y la del cuerpo no JSON (RFC 9110, inglés, `traceId`; ninguna consulta a la base en el registro). La provincia fuera del catálogo pasa: la regla sólo pide que no esté vacía. Sin autenticación (`grep` vacío); `X-Sesion-Id` separa datos pero no es identidad.

**`RG/`:** la carpeta nueva queda sin commit, para la presidencia. El `M .gitattributes` de `RG/` ya estaba y no es mío.
