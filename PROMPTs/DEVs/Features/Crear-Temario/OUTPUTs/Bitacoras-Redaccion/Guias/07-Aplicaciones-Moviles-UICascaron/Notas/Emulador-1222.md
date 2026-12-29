Método: corrida en contenedores con turno (carta 023 §1)
Fecha-hora: 2026-12-09T02:14-03:00 a 02:31-03:00
Quién: constructor y ejecutor de la fase 1222 (G7-a-emu)

# Emulador 1222: EJ-N13.7 y EJ-N13.9

**Hecho.** App `GuiaMovil` (`com.ejemplo.guiamovil`) con la plantilla **0.1.2** (`v0.1.2`, `fc9615f`, exportada con `git archive`, sin tocar el clon de UICascaron), feed local de `paquetes.sh`, sin token. Copias propias de `keystore` y `nuget`, receptor propio (puerto 8121), emulador propio `guias-emu-1222` (puertos 5052/6102). `fc-android-emu-hpdev` no se tocó. Capturas y `SALIDA.md` en `RG/Ejemplos/07-Movil/EJ-N13.7-V1-A-V2/` (4) y `EJ-N13.9-Red-Y-Cuenta/` (5).

**Turnos.** Build i9dev: 935, 937, 938 (cancelados: HOME del contenedor y plantilla ya instalada), 939 (terminado, APK). Receptor: 940 y 943; v2: 941. kvm hpdev: 936, cerrado. emu-slot concedido y liberado con `recurso.sh emu bajar`. Nada encendido al cerrar: 0 contenedores `guias-*` en i9dev y en hpdev; el contenedor detenido `guias-emu-1222` y su volumen `-home` quedan, como los demás emuladores del host.

**Versiones.** `fc-demo-build:f327f6144f9b` (SDK 10.0.400, maui-android 10.0.20); `android-emu:local`, API 33 x86_64, WebView 109; cascarón 1.0.0, puente 1.4.0.

**Para la 1155 (U-N13.5 y U-N13.6).**
- La 0.1.2 **sí** pasó por el emulador: Listo y En línea. Ya no hace falta la 0.1.1.
- T-N13.5.1: la captura 2 y el Diagnóstico (captura 3, «En staging: 1.1.0+local») muestran que bajar no es aplicar; se activa en el arranque en frío siguiente. Tras v2: «current / previous: 1.1.0 / 1.0.0», la base de T-N13.5.3.
- La plantilla no trae una v2: el ejemplo la arma con una línea en `Inicio.razor` y `publicar v2` (el menor siguiente, 1.1.0).
- U-N13.6: la app de plantilla guarda **notas locales** (`documentos.guardar`, SoloLocal); no tiene formulario ni outbox con envíos: «Por enviar» queda en 0. T-N13.6.2 y T-N13.6.3 siguen con EJ-N13.8 y EJ-N13.14. Las tres bandas (Sin conexión, Sin acceso al servidor, En línea) están capturadas, con vuelta sola a En línea.
- T-N13.6.5: sin emisor OIDC, «Esta app no usa cuenta». El ingreso con Keycloak (DG ej. 10) queda **SIN CAPTURA**: la imagen de Keycloak no estaba en la autorización.
- El lector necesita el repo del framework para el receptor: la app no trae `tools/` (H3).
- Los pasos del lector con token quedan SIN VERIFICAR: la corrida usó el feed local.
- El `global.json` de la app es 10.0.400, no el 10.0.403 de `RG/`.

**Hallazgos para UICascaron** (en los dos `SALIDA.md`):
- **H1:** con `-n guia-movil`, `guion.sh` apunta a `src/guia_movil.*` y `publicar v1` falla con MSB1009 (`build-1-guion.log` en el borrador).
- **H2:** la barra del cascarón dice «UICascaron», no el nombre de la app.
- **H3:** `guion.sh servir` compila un `tools/` que la app no tiene (sólo se leyó, no se corrió).
- Además, el DNS vacío del emulador al arrancar, ya conocido: se resolvió con el modo avión.

**Borrador** (guiones y salidas crudas, con el nombre del host): `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/g7emu/`.
