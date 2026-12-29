# La receta del emulador, según UICascaron (consulta 45, 9/12 02:2x)

Es la respuesta de la sesión UICascaron a la consulta 45, punto 3. La usa la fase 1222.

**Corrección previa.** La app de la plantilla se capturó con los paquetes **0.1.1** en la fase 1185, con la app «Ensayo». La **0.1.2** se verificó sólo en CI: «3d-relevamiento-vial» compila a `com.uicascaron.app3drelevamientovial`, pero no pasó por el emulador. La receta sirve para las dos.

## Build (i9dev, turno prioritario, imagen `fc-demo-build:f327f6144f9b`)

Es lo que corrió la 1185. El guion está en `UICascaron-Framework/UICascaron/UICascaron/Demo/salida/t1185-app.sh`; no está versionado y se lee ahí. Dentro del contenedor:
1. `scripts/paquetes.sh` arma el feed local desde el repo del framework. Para la 0.1.2 se corre con la etiqueta `v0.1.2`.
2. `dotnet new install UICascaron.Templates.*.nupkg` y después `dotnet new uicascaron-app -n <App>`.
3. En el `nuget.config` de la app se habilita `feed-local` y se quita GitHub Packages. Así no hace falta el token.
4. El guion de la app: `claves`, `publicar v1`, `firmar`, `semilla`, `verificar` y `tls --forzar`.
5. `dotnet build src/<App>.Shell -c Debug -p:RuntimeIdentifier=android-x64 -p:AndroidPackageFormat=apk -p:FcCanal=dev -p:FcCanalUrl=https://i9dev.<tailnet>.ts.net:<puerto>`.

- Variables: `FC_TLS_DNS="i9dev,i9dev.<tailnet>.ts.net"`. En el emulador va el nombre completo del tailnet.
- Volúmenes: los de `UICascaron.Media/keystore` y `UICascaron.Media/nuget`. **La 1222 usa copias propias,** para no tocar las de UICascaron.
- El APK queda en `src/<App>.Shell/bin/Debug/net10.0-android/android-x64/com.uicascaron.<app>-Signed.apk`.

## El canal (i9dev)

Es el receptor del framework sirviendo la carpeta de la app, con turno. El guion de referencia está en el scratchpad de la sesión UICascaron: `…/0936b47a-e692-47ee-af1c-2f7fc0d5a74b/scratchpad/t1185/receptor-ensayo.sh`.
- Escucha en la IP del tailnet de i9dev; es la excepción de escucha de la regla 10.
- Es la misma imagen, con `--canal salida/canal --datos salida/receptor`.
- Si se regenera el TLS, hay que reiniciar el receptor.
- **La 1222 usa un puerto propio libre, no el 8099 de UICascaron.**

## El emulador (hpdev, turno kvm)

- **Imagen:** `android-emu:local`, levantada con `/vm/contenedores/emuladores-hpdev/crear-emu-hpdev.sh <nombre> <puerto-adb> <puerto-novnc> 33`: API 33 x86_64, 4 GB, `--device /dev/kvm` y el SDK compartido `emu-hpdev-sdk`.
- **El turno:** lo toma `/home/fernando/workspaces/workspace-dev/tools/medios/recursos/recurso.sh emu levantar <nombre> <sesión> "<nota>" <minutos> -- <el crear de arriba>`. Al terminar va `recurso.sh emu bajar <nombre> <sesión>`.
- **Nombre y puertos propios.** El emulador de UICascaron es `fc-android-emu-hpdev`, con los puertos 5042 y 6092, y no se toca.
- **El arranque:** se espera con `adb shell getprop sys.boot_completed` hasta que dé 1.

## adb, instalación y captura

- **adb:** el del propio contenedor, por `ssh hpdev docker exec <nombre> adb …`. El guion de referencia está en `…/0936b47a-e692-47ee-af1c-2f7fc0d5a74b/scratchpad/t13/adb534.sh`: se copia y se cambia `C=`.
- **Instalar:** `scp` del APK a hpdev, `docker cp` al contenedor, `pm uninstall <paquete>` y `adb install -r`.
- **Abrir:**
  1. `input keyevent KEYCODE_WAKEUP`;
  2. `act=$(adb shell cmd package resolve-activity --brief <paquete> | tail -1)`;
  3. `am start -W -n "$act"`.
- **Esperar:** en `logcat -d -v time -T <desde>`, a `puente Listo(` y después a `red: EnLinea`.
- **Capturar:** `adb exec-out screencap -p > captura.png`. Si se usó `wm density 240`, al final va `wm density reset`.
- **Si no hay DNS** (`getprop net.dns1` vacío): `cmd connectivity airplane-mode enable` y después `disable`.
- **Lo que no se muestra:** la captura no lleva la IP, y en los logs que se muestren se tapa el tailnet.

La evidencia de referencia es `UICascaron.Documentacion/Bitacoras/L-0004-app-externa.md`, con su captura.
