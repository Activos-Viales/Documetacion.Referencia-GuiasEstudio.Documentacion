# RUA-2 · Grupo lector (1712)

Vie 18/12/2026, 13:00 a 13:10. Despacho: `RUA-1-Lectura.md` §7. Versión `v0.2.0` (`252f9ca`), con `git archive` y un clon propio (el del workspace, intacto: `status` vacío). Rama de RG: `construccion/2.2`. **HECHO.**

## Turnos y nombres fijos (antes de correr)

- **Turno 2300** (prioritario, i9dev, 2 CPU / 4 GB, 120 min, «1712 lector: …»): todo `contenedor.sh` (directo, `guion.sh`, `paquetes.sh`, `ci-local.sh`). Cerrado «terminado».
- **Turno 2307** (`correr-con-turno.sh`, 2/4, 0,5 h): EJ-N13.14. Cerrado por el script.
- Sin `-d`: no usé el 2299.
- Volúmenes `guias-rua-lector-nuget` y `-home`; contenedores `guias-rua-lector-<paso>` (`--rm`). Sin redes ni imágenes propias. Carpeta `scratchpad/rua-lector/` (quedan sólo los registros en `reg/`).

## Puntos de §7

| Punto | Estado |
|---|---|
| Feed local `v0.2.0` | hecho, rc 0: cinco `.nupkg` 0.2.0 |
| EJ-N13.1 `@0.2.0`, `ls -l` sin `chmod` | hecho, rc 0: `-rwxr-xr-x` en los tres; `scripts/guion.sh claves` sin `bash`; APK 49.377.870 B. Rodeo quitado: `bash` en la primera llamada (§11.4) |
| EJ-N13.10 verde | hecho, rc 0: 267/267, 112/112, 100/100; 26 pares. `origin/main` = `252f9ca` = la etiqueta |
| EJ-N13.10 rojo | hecho, rc 1: «la versión del puente sigue en 2.0.0; corresponde subir el MAYOR (P3)», 99/100 |
| EJ-N13.6 sin `chmod` | hecho: OK rc 0, FirmaInvalida rc 1, HashDistinto rc 1. Rodeo quitado: el `chmod` (§7.4) |
| Cortes de la migración | hecho, en EJ-N13.1 §11: `FC_OIDC_EMISOR` rc 2 («ya no existe (ADR-0002)»); `-p:FcModoDeIngreso` rc 1 (`IngresoDelCascaron.targets(26,5): error`) |
| Canal con `puenteMayor` 2 | hecho por la salida: «verificar: OK — dev/puente-2». `Demo/semilla/indice.json` no se corrió (es de `apk`/`servir`) |
| EJ-N13.14 contra la 0.2.0 | hecho, rc 0, 10/10. Las versiones de UICascaron no cambian (diff vacío); quedan viejos los comentarios «v0.1.5» (props L5, L17, L24, L26; csproj L20): para la 1714 |
| EJ-N13.3 | **no corrido**: §7 lo pide a la 1712 y no a un grupo; este encargo no lo nombra y el grupo ingreso tampoco lo toma. Pendiente de la presidencia |
| Ingreso sencillo | NO VA: grupo ingreso |
| GitHub Packages | no probado (G7-1) |

## Versiones

SDK 10.0.400 en `fc-demo-build:f327f6144f9b` (id `46289915b34c`, huella de `v0.2.0` = `f327f6144f9b`, sólo usada); EJ-N13.14 en `mcr.microsoft.com/dotnet/sdk:10.0.403` (`212fe4cb7462`). Plantilla `UICascaron.Templates` 0.2.0; `VersionAspNetCore` 10.0.16.

## Archivos de RG que cambié (sección nueva al final, con su entrada en el índice)

- `Ejemplos/07-Movil/EJ-N13.1-Compilar/SALIDA.md` §11
- `Ejemplos/07-Movil/EJ-N13.10-Compuerta/SALIDA.md` §10
- `Ejemplos/07-Movil/EJ-N13.6-Firmar-Y-Romper/SALIDA.md` §7
- `Ejemplos/07-Movil/EJ-N13.14-Envio-A-La-API/SALIDA.md`, «Cuarta corrida» (sin índice en el archivo)

Grep de lo agregado (turno, host, scratchpad, usuario, IP): 0.

## Para UICascaron

Nada contrario al aviso ni al README. Nuevo, sin investigar: «aviso P12: optional «camera.capture» no está en el catálogo de este cascarón» en `publicar v1` de una app recién creada.

## Docker (prefijo `guias-rua-lector`)

Antes: vacío. Tras las corridas: los dos volúmenes. Después de `docker volume rm`: vacío. `diff antes después`: vacía.
