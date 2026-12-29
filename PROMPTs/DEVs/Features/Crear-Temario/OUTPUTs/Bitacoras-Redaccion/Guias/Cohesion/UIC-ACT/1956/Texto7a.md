# Texto7a · guía 7 a UICascaron 0.5.3 (1956)

Sáb 19/12, 18:20-19:1x. RG: rama `construccion/2.3`, HEAD `62f9f15`, status limpio al empezar. Respaldo: `scratchpad/g7e-respaldo/1956/texto7a/` (G7, RG y las dos capturas borradas). Fuente: D97; citas comprobadas en `v0.5.3` (48fd43b).

## Capítulos (G7; % = renglones cambiados)
- **U-N13.1** (9 de 636, 1,4 %): L26 «Versiones» según D97 (0.5.3, qué corrió con cada una, SIN VERIFICAR, qué trae de 0.3.0 a 0.5.3, lámina y desbloqueo); L32 `git checkout v0.5.3`; L193; L264 clon `v0.5.3` y §14; L268-L275 órdenes con `@0.5.3`; L299 `::`→`@` y el estilo por defecto (paso 2); L308.
- **U-N13.2** (9 de 709, 1,3 %): L23 versión; L224, L297 (cinco permisos, dos `dangerous` en el uso; manifiesto L16-L20, catálogo L68), L299 (ILUSTRATIVO falso→L19), L305 (cámara vista en el teléfono, capturas 7-10), L337; L454 y L456 (sin barra nativa, «Diagnóstico» en el menú ⋮, 2.4.0, splash e ícono); L458 (Diagnóstico del teléfono, capturas 3 y 4; la 3-v2-en-staging queda, con su versión).
- **U-N13.3** (10 de 912, 1,1 %): L24; L269 y párrafo nuevo del estilo (`UICascaronEstilo`, `tokens.json` parcial, UIC0001/UIC0002, python3, versionar `estilo.css`; Guía de estilo §7 L363-L413; compuerta EJ-N13.10 §14.2 y §14.6); L581-L610 (219, `v0.5.3`); L635-L640 tabla de capturas (puente 2.3.0, «Por enviar» como cifra en la cabecera y banda, incompatible 3.0.0); L690.
- **U-N13.4** (10 de 575, 1,7 %): L20; L248, L265, L306-L314 (texto nuevo y «Detalle técnico», `Formulario.razor` L169-L173, `.mjs` como en §11); L267 declaración igual en `v0.5.3`; L285 puente 2.3.0 dentro del rango; L328 P12 ya no sale; L369.

## RG
- README de los siete ejemplos según G7E-2*, G7E-3* y D97 (EJ-N13.10 con órdenes en `v0.5.2`; EJ-N13.6 y .14 «siguen valiendo»; EJ-N13.7 y .9 con la serie `0.5.3-telefono-*`, abiertas una por una las que se enlazan; EJ-N13.3 con 219 y la 41 con el menú).
- `Directory.Packages.props`: «v0.5.2»→«v0.5.3» (4 líneas).
- `CHANGELOG.md` L5: `cl-sin-publicar-2-3`, «Sin publicar · temario 2.2», sólo guía 7.
- Borradas con rm (sin referencias en capítulos ni README): `22-sesion-activa-ofrece-desbloqueo` y `28-login-tradicional-bloqueada`, con su `.txt`.

## SIN VERIFICAR (dicho en la guía)
Foto, envío con foto y PUT; «Cancelar» del desbloqueo; ícono en el lanzador; `guion.sh instalar`; -32003; «sin red» en el teléfono; GitHub Packages; Oidc; la compuerta con la 0.5.3.

## Para la presidencia
- D97 manda «v0.5.3» en el comentario del `.csproj` de EJ-N13.14 (L20): no está en mi lista de archivos y no lo toqué.
- `EJ-N13.3/SALIDA.md` L752 dice que «siguen» las 22 y 28: es registro de la corrida 0.5.0; ya no existen.
- UIC0001 y UIC0002 son errores (UIC0002 baja a advertencia con `UICascaronEstiloSoloAviso`), no avisos.
- CHANGELOG: «temario 2.2» hasta que el armado fije la versión; cita las tres filas del temario (D96).
- Wiki no citada.

## Para el aplicador B
- Los capítulos remiten a «Versiones, al comienzo de la guía» (U-N13.1 L26).
- U-N13.5 (20 líneas) y U-N13.6 (7) nombran «Diagnóstico»: menú ⋮ desde la 0.5.1. T-N13.6.5: desbloqueo sólo con `Sistema`, verificado en el teléfono (EJ-N13.9 §9.7).
