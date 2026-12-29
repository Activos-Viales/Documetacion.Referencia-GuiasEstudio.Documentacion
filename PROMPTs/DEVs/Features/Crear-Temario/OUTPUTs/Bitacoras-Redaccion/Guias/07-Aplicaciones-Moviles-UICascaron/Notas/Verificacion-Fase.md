Método: verificación final, sin cómputo (carta 019, despacho 1155) · 2026-12-09 ~15:45 · i9dev

# Verificación de la fase 1155 (G7-a)

**1. Capítulos y notas: CONFORME.** `ls`: U-N13.1 a U-N13.7 están, con `Notas/U-N13.k.{ejecucion,escritura,revision,aplicacion}.md` los siete. Secciones `###` medidas con un corte por encabezado (`len` en Python, igual que `wc -m`): 27, sin T-N13.4.4 (3+4+5+3+4+5+3). Sólo una pasa de 30.000: **T-N13.6.3, 39.796**, y está señalada en `U-N13.6.aplicacion.md` L28 («Alarma (regla 13): T-N13.6.3 pasa de 30.000 … Se señala a la presidencia»). La siguiente es T-N13.1.2, con 22.565.

**2. RG/ sin bitácora ni secretos: CONFORME.** `git status --porcelain -uall -- Ejemplos/07-Movil`: 89 archivos (`Directory.Packages.props`, EJ-N13.1, .3, .6, .10, .14 y las capturas 0.1.3 de EJ-N13.7). Con `grep`, ninguno nombra fases, turnos, sesiones, hosts ni ids K-/P-/PN-/AJ-/R- (los `k-1`… son claves de idempotencia y `desbloqueo` es texto de la app). No hay `BEGIN PRIVATE`, `ghp_`, JWT, IP ni contraseñas. Ningún `.env`, archivo de cookies ni `.pem`: `privada-demo.pem` no entró, y `appsettings*.json` sólo trae `dotnet-user-jwts` y SQLite local. Lo que sigue modificado en RG/ (EJ-N6.10, ID-1 con `.env.example`, 06-Capa-IA, 02/03) es de otras fases y no se juzga acá.

**3. Contenedores guias- en i9dev: CONFORME.** `docker ps --filter name=guias-` muestra sólo `guias-1154-ej20b` (sdk 10.0.403, «Up 7 minutes»), que es de la 1154 y no de esta fase. No se tocó. El volumen que queda, `guias-ia-modelos`, tampoco es de la 1155.

**4. hpdev y el turno kvm: CONFORME.** `ssh hpdev docker ps -a --filter name=guias-` no devuelve nada, y tampoco el filtro `1155`. `fc-android-emu-hpdev` (de UICascaron) está Exited desde hace 13 h y no se tocó. En infra-db, el turno 1294 (kvm, hpdev, «1155 G7-a emu») está `terminado` (14:31–15:14). Los turnos con «1155» en la nota: 14 terminados y 5 cancelados, ninguno abierto. Una observación: la nota del emulador dice que «queda su `.env` de noVNC en hpdev». No es un contenedor.

**5. T-N13.6.5 por la rama de la P-8: CONFORME.** Por la decisión 7, sigue la rama sin cuenta. `U-N13.6.md` L1108 trae «sólo la captura 5; el ingreso con cuenta, SIN CAPTURA». L1164 cita «Esta app no usa cuenta» y `EJ-N13.9-Red-Y-Cuenta/capturas/5-cuenta.png`, que existe. L1166 dice «El ingreso con cuenta queda SIN CAPTURA … Esta guía no levantó ese emisor». `docker ps | grep keycloak` en i9dev no devuelve nada.

**Para la presidencia (fuera de los cinco puntos):** EJ-N13.7 `SALIDA.md` no cambió (git status). La corrida con la 0.1.3 está sólo en `Notas/EJ-N13.7.emulador.md`, y `U-N13.5.aplicacion.md` L8 deja un P0 «pendiente de SALIDA».

Fase 1155: los 5 puntos están CONFORMES.
Sólo T-N13.6.3 pasa de 30.000 (39.796), y está señalada; queda pendiente de la presidencia el SALIDA.md de EJ-N13.7.
No queda nada de la 1155 encendido en i9dev ni en hpdev, y el turno kvm 1294 está cerrado.
