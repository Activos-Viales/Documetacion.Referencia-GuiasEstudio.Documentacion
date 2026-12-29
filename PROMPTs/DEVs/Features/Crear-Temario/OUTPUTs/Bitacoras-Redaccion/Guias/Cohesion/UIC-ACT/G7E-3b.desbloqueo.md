# G7E-3b · Desbloqueo con Sistema en el g42 (1955, complemento)

Sáb 19/12, 17:54-18:20. Rama RG `construccion/2.3` (comprobada). Turno 2435 activo (hasta 19:36), no cerrado. fc-demo 17:56-18:16; g42 17:57-18:16, liberados. **HECHO**, con el paso 2 SIN VERIFICAR.

## Pasos
| Paso | Estado |
|---|---|
| APK de la 1955 | no estaban: rearmados (v0.5.3, feed local, `FC_PREFIJO=av-1955`); firma = la instalada (70c66a93) |
| 1 Sistema encima, abrir | hecho: `BiometricPrompt` con el campo del PIN; «al arrancar Bloqueada» |
| 2 Cancelar | SIN VERIFICAR: diálogo a pantalla entera, sin botón «Cancelar»; tocar fuera no cierra; Atrás prohibido |
| 3 PIN, Inicio | hecho al primer intento: `DesbloqueoExitoso --> Activa`; Inicio por dump; captura vacía (0 B) |
| 4 force-stop, abrir | hecho: vuelve a pedirlo («Desbloquear»); cerrada con force-stop, sin PIN |
| 5 Ninguno encima, cerrada | hecho |

La pantalla no estaba bloqueada al empezar. Inicio no necesitó el receptor (banda «Sin acceso al servidor»).

## Versiones
v0.5.3 48fd43b; app 2.4.0 (6); Android 13. APK: 53.285.288 B (Sistema), 53.285.211 B (Ninguno).

## Capturas
Ninguna: FLAG_SECURE deja vacía (0 B) la captura de Inicio y la del diálogo; no se guardan PNG vacíos.

## Archivos de RG cambiados
`Ejemplos/07-Movil/EJ-N13.9-Red-Y-Cuenta/SALIDA.md`: §9.7 nueva.

## Lo que cambiaría en el README de EJ-N13.9
En §9: el desbloqueo con Sistema en el teléfono (PIN del teléfono, instalar encima, el cofre y el arranque en frío que vuelve a pedirlo). Para UICascaron: en Android 13 con PIN, cancelar sólo con Atrás.

## Antes y después
- Teléfono: guiamovil 2.4.0, firma 70c66a93 → igual (Ninguno, 18:16, sin proceso); isKeyguardShowing false → false.
- hpdev: sin `/tmp/av-1955b` → sin.
- i9dev: `av-1955-keystore` → `av-1955-keystore` (volúmenes de caché borrados).
