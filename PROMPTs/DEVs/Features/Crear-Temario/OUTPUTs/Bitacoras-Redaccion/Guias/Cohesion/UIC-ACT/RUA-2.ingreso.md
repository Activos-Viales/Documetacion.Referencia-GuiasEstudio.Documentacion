# RUA-2 · ingreso (1712): ingreso sencillo Api, sin Keycloak (N34)

Inicio vie 18/12 13:10. Despacho: RUA-1 §7 («el ingreso sencillo: `cuenta-nueva`, `FC_INGRESO=Api … servir`, ingreso por `curl`»). Ejemplo: EJ-N13.9-Red-Y-Cuenta (existe). Versión v0.2.0 (`252f9ca`). Rama RG: construccion/2.2. HECHO (13:04).

## Turnos y nombres fijos
- Turno de compilación (contenedor.sh), 2 CPU, 4 GB, nota «1712 ingreso …»: **2301** (activo 13:01, 75 min).
- Servicio (-d): turno 2299 de la presidencia (no lo cierro).
- Volúmenes: `guias-rua-ingreso-nuget`, `guias-rua-ingreso-home`. Contenedores: `guias-rua-ingreso-paquetes`, `-plantilla`, `-app`, `-cuenta`, `-receptor` (-d, puerto 18725). Carpeta: scratchpad `rua-ingreso/`.
- Imagen: `fc-demo-build:f327f6144f9b` (existe; sólo se usa).

## Puntos
| Punto | Estado |
|---|---|
| Feed local v0.2.0 (`paquetes.sh` por `contenedor.sh`) | hecho, rc 0: `UICascaron.Receptor.0.2.0.nupkg` y los otros 4 |
| App de la plantilla 0.2.0 | hecho, rc 0: «La plantilla … se creó correctamente»; `scripts/*.sh` con `rwx` |
| `guion.sh cuenta-nueva encuestador` | hecho, rc 0: `cuenta «encuestador» (id u-…) guardada en /work/salida/cuentas.json` |
| Receptor `--ingreso-api` (-d, turno 2299) | hecho, rc 0: `/salud` `{"estado":"ok",…}` |
| Ingreso por `curl` | hecho: `HTTP/1.1 200 OK`, accessToken (300 s) y usuario |
| Rojo: clave equivocada | hecho: `401 {"error":"credenciales"}`; con `-f`, rc 22 |
| Rojo: sin sesión, `GET /respuestas` | hecho: `401`; con `-f`, rc 22. Con el token, 200 |
| Keycloak / `Oidc` | NO VA (N34: teoría) |
| Teléfono | NO VA (1713) |

El token no aparece en el registro del receptor (grep, 0).

## Versiones
UICascaron v0.2.0 (`252f9ca`), paquetes y plantilla 0.2.0, puente 2.0.0. Imagen `fc-demo-build:f327f6144f9b` (huella del Dockerfile de v0.2.0 = f327f6144f9b; sólo se usó). SDK 10.0.400 (`global.json`, `latestPatch`). GitHub Packages: no probado (G7-1).

## Archivos de RG cambiados
- `Ejemplos/07-Movil/EJ-N13.9-Red-Y-Cuenta/SALIDA.md`: entrada 8 en el índice y §8 nueva (8.1 órdenes, 8.2 diferencias, 8.3 salida). README sin tocar: lo alinea la 1714 (dice «sin emisor OIDC», v0.1.2).

## Para la 1714
- Lo que §4 de la SALIDA dejó «SIN CAPTURA» queda corrido por `curl` en §8. La captura del teléfono la hace la 1713.
- `servir` no se corrió: borra y recrea `fc-demo-receptor`. Se corrió lo que arma, con otro nombre (8.2).

## Para UICascaron
Nada distinto de lo que dicen el aviso, el README ni el ejercicio 10: las órdenes, los rc y las líneas coinciden. El README de la plantilla (L18-L30) no nombra `FC_INGRESO=Api` ni `cuenta-nueva`, que sí están en `guion.sh` (L32, L64) y en el ejercicio 10: propuesta de documentación, no es una falla.

## Docker
Antes y después, filtrado por `guias-rua-ingreso`: sin contenedores, volúmenes, redes ni imágenes. `diff` vacía. Creados y borrados: los volúmenes `-nuget` y `-home` (`docker volume rm`) y `-receptor` (`docker stop`; `--rm` lo quitó). Los contenedores cortos `-paquetes`, `-plantilla` y `-cuenta` se borraron solos (`--rm`). Turno 2301 cerrado como terminado. El 2299 sigue abierto (es de la presidencia). En el scratchpad quedan sólo los registros, sin clave ni token.
