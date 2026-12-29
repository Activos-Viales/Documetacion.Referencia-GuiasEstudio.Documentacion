# RUA-3 · Teléfono (1713): g42 por USB, túnel cloudflared, UICascaron v0.2.0

Inicio vie 18/12 14:00; cierre 14:07. Despacho: RUA-1 §5 («1713, sí») y §7. Versión `v0.2.0` (`252f9ca`, clon propio; el del workspace intacto). Rama RG: `construccion/2.2`. **BLOQUEO** (14:05): el nombre del túnel no resolvió; sin APK ni teléfono.

## Antes de encender (14:03)
- i9dev, `docker ps -a`/`volume ls`/`network ls` por los tres nombres fijos y `guias-rua-1713`: vacío; si los creo, son míos.
- Imagen cloudflared 2026.10.5 presente.
- Turno 2318 (servicio, presidencia): activo hasta 16:00. No lo cierro.
- g42: `salud` = device, moto g42; sin concesión.
- Turno APK **2319** (4/8, 45 min). g42 concedido 14:02 (90 min).
- Teléfono antes: `stay_on_while_plugged_in`=7, `sysui_demo_allowed`=0; `pm list packages com.ejemplo`/`guiamovil`: vacío; `mDreamingLockscreen=false`. 1080×2400.
- Míos: volúmenes `guias-rua-1713-nuget`/`-home`, contenedores `guias-rua-1713-*`.

## Pasos
| Paso | Estado |
|---|---|
| Feed local v0.2.0 (`paquetes.sh`) | hecho, rc 0: cinco `.nupkg` 0.2.0 |
| App de la plantilla 0.2.0 (feed `local` en `nuget.config`) | hecho, rc 0. `FC_PAQUETE_APP` = `com.ejemplo.guiamovil`; `scripts/*.sh` con `rwx` |
| `claves`, `publicar v1`, `firmar`, `semilla`, `verificar`, `tls` | hecho, rc 0: «verificar: OK — dev/puente-2»; aviso P12 `camera.capture` |
| `cuenta-nueva encuestador` | hecho; clave y `cuentas.json` borrados |
| `FC_INGRESO=Api FC_PUERTO=18750 … servir` | hecho: HTTPS, `/salud` ok |
| Túnel `guias-rua-1713-tunel` | URL en 5 s; «Registered tunnel connection» (eze01, quic) |
| `curl` sin `-k` a `<url de trycloudflare>/` | **BLOQUEO**: `000`, «curl: (6) Could not resolve host», y tras 30 s, igual. DoH 1.1.1.1 y dns.google: NXDOMAIN (Status 3) a los 85 s |
| APK, instalar, modo demo, capturas, logcat, v1→v2 | NO VA (el teléfono, sólo lecturas) |
| SALIDA.md | NO VA: ningún ejemplo corrido en el teléfono |

## Versiones
v0.2.0 (`252f9ca`), puente 2.0.0, `fc-demo-build:f327f6144f9b`. Teléfono: moto g42, Android 13, arm64-v8a, WebView 158.0.8127.94.

## Capturas y archivos de RG
Ninguna captura. RG sin cambios míos (los `M` de la 1712 siguen como estaban).

## Para UICascaron
- El nombre de `trycloudflare.com` no existía en DNS público a los 40 s ni a los 85 s, con el túnel registrado. El SOA de `trycloudflare.com` tiene mínimo 60 s: una consulta temprana deja el NXDOMAIN en caché hasta 60 s (negativa, RFC 2308 [SIN VERIFICAR: no abrí la RFC]). `cmd_tunel` da la URL apenas aparece en el registro, sin esperar a que resuelva: propuesta, que espere a que resuelva (o avise que tarda) antes de que el lector compile el APK con ella.
- Reintento (lo decide la presidencia): primer `curl` a los ≥ 90 s.
- El g42 no se probó con la 0.2.0.

## Antes y después
- i9dev (nombres fijos y `guias-rua-1713`): antes vacío; después vacío; `diff` vacía. Receptor `stop` (`--rm`), túnel `stop`+`rm` (URL: `000`), volúmenes borrados; `fc-demo-tunel`/`-keystore` no creados. Turno 2319 cerrado «terminado»; el 2318 sigue (presidencia).
- hpdev: `/tmp/guias-rua-1713` no se creó (`ls`: no existe).
- Teléfono: `stay_on_while_plugged_in` 7 → 7, `sysui_demo_allowed` 0 → 0 (sin modo demo); `com.ejemplo`/`guiamovil`: vacío → vacío (la app no llegó a instalarse). g42 liberado 14:06.
- Clon del workspace intacto.

## Segundo intento (1922)

Vie 18/12, de 14:15 a 14:57. Despacho: RUA-1 §5 y §7. Camino D76/D79 (`adb reverse` + `ssh -R` en loopback, `https://localhost:18750`). `v0.2.0` (`252f9ca`, clon propio). Rama RG `construccion/2.2`. **BLOQUEO por recurso** (presidencia, 14:56): `fc-demo` está tomado hasta las 15:55 por la demo 1920 al PO, y el turno 2318 vence a las 16:00.

### Antes (14:15-14:18)
i9dev: `fc-demo-receptor`/`-tunel`/`-keystore` no existían. Turnos: 2318 (servicio, hasta las 16:00) y APK 2322 (4/8). hpdev: 18750 libre y sin `/tmp/guias-rua-1713`. g42: device, concedido a las 14:17; `stay_on_while_plugged_in` 7, `sysui_demo_allowed` 0, sin `com.ejemplo.guiamovil`, `reverse` vacío, sin pantalla de bloqueo. Moto g42, Android 13, arm64-v8a, WebView 158.0.8127.94, 1080×2400.

### Pasos
| Paso | Estado |
|---|---|
| Feed v0.2.0, app `GuiaMovil` (`FC_PAQUETE_APP` = `com.ejemplo.guiamovil`), `claves`…`verificar` («OK — dev/puente-2»), `tls` (SAN `localhost`, `127.0.0.1`), `cuenta-nueva` | hecho, rc 0 |
| `servir` (Api, 18750, tailnet + loopback), `ssh -R`, `curl` desde hpdev | hecho: `200` |
| `apk` arm64 (`https://localhost:18750`; crea `fc-demo-keystore`) | hecho: 53.143.732 B |
| `reverse tcp:18750` + modo demo | hecho, sin app (14:18) |
| Instalar, ingreso, capturas, v1→v2, logcat, SALIDA.md | **BLOQUEO** |

### Línea de tiempo
- 14:18: mi `apk` crea `fc-demo-keystore`. 14:18:56-14:20: la instancia original de la 1922 (siguió en el workflow cuando me retomaron como copia) copia mi APK a hpdev y lo instala.
- 14:20:09: suelto el g42 (el PO, demo 1920): `reverse --remove`, modo demo `exit`, `sysui_demo_allowed` 1→0.
- 14:20:31: el `servir` de la 1920 borra mi receptor; su `apk` usa `fc-demo-keystore`.
- 14:22: la presidencia para al original. 14:22:40: **falla mía**: el `servir` de `GuiasRua` (paquete alternativo, retirado) borra el receptor de la 1920; no lo miré antes. 14:23:32, paro el mío y aviso [URGENTE]. 14:24: la presidencia baja mi túnel.
- INFRA crea el recurso `fc-demo` (cupo 1). Cuatro `pedir fc-demo`: tres rc 4 y el cuarto cortado.

### Versiones, capturas y RG
v0.2.0, puente 2.0.0, `fc-demo-build:f327f6144f9b`. Ninguna captura. RG sin cambios míos (siguen los 6 `M` de la 1712).

### Para UICascaron
- `adb reverse` + ssh (P11): **no probado en el teléfono**. Sí anduvo `curl` hpdev→`localhost:18750`→i9dev.
- Choque de nombres fijos: `servir` borra con `rm -f` el `fc-demo-receptor` de otro, y `apk` comparte `fc-demo-keystore`. Propuesta: `FC_RECEPTOR`/`FC_KEYSTORE`, o que `servir` se niegue si el contenedor tiene otra etiqueta.
- La plantilla deriva el paquete de `-n` (`--prefijo` + nombre): para no chocar con otra app, cambiar el nombre.

### Antes y después
- i9dev: `guias-rua-1922-*` creados y borrados. `fc-demo-keystore` **entregado** a UICascaron; `fc-demo-receptor` es el suyo (turno-2323), sin tocar. Turno 2322 cerrado; el 2318 lo cierra la presidencia. Carpeta de trabajo: sólo los registros, sin clave.
- hpdev: `/tmp/guias-rua-1713` borrada; 18750 libre.
- Teléfono (último dato, 14:20): `reverse` vacío, `sysui_demo_allowed` 0, `stay_on` 7; `com.ejemplo.guiamovil` instalada a las 14:20 por el original, sin abrir: queda para el PO. g42 sin concesión mía.
