Método: revisor de costura (carta 027 §2.2; despacho 1234), grupo G7 · 2026-12-09, sin cómputo

# Costura G7 · revisión (U-N4.1, U-N4.9)

**Veredicto: CONFORME.**

**Remisiones.** La lista no pide ninguna para U-N4.1 ni U-N4.9. Las anclas de los dos capítulos existen en la guía 1, salvo `u-n6-2`, `u-n6-5`, `t-n5-5-2`, `u-n13-1` y `t-n13-3-1`, que son de otras guías y llevan `<!-- etapa 6 -->`.

**Pendientes de la lista, contra la nota del ejecutor.**
- U-N4.1: el `<span>` de EJ-N4.4 sin «sigue acá», en `RG/` y en el capítulo; la `SALIDA.md` y la nota de ejecución ya no niegan el paso 5; EJ-N4.4 en Chromium. Hecho.
- U-N4.9 / EJ-N4.19: el menú no abre por foco y cierra con `focusout`; `HojaTests` con `*.razor.css`, colores con nombre y foco visible; la corrida en navegador con 7 capturas. Hecho. Quedan 9 SIN VERIFICAR (contados).
- El menú que el texto daba por incorrecto (L71, L702): ahora sigue al W3C y lo dice. Hecho.
- H5 y H12 de U-N4.9 están con motivo. H5 es SIN VERIFICAR declarado, no una corrida. H12 espera el commit. Las erratas a `ART` y `ENM-E`, las propuestas de G4 y el repositorio de `ART` a `VIS` son de la presidencia.

**Marcas de otra fase.** No hay «ola 3», «pendiente de corrida» ni `<!-- presidencia -->`. Las «revisión pendiente del commit» de U-N4.1 (EJ-N4.1, .2, .4) se completan al hacer el commit.

**Código copiado = `RG/`.** Comparé por script los bloques de 3 líneas o más. En U-N4.9 hay 17 iguales a su archivo, y los otros tres son dos plantillas del anexo y un extracto de `panel.css`. En U-N4.1 hay 6 iguales, y los extractos de `Program.cs`, `_Imports.razor` y `App.razor` están línea por línea. Las cuentas (35 del panel, 109 sin base) coinciden con `SALIDA.md`.

**Bitácora en `RG/`.** El `grep` no encontró notas, fases, turnos ni presidencia. Corregí la forma en tres lugares:
- `EJ-N4.4/SALIDA.md`: saqué «Esta salida reemplaza la de las 06:53…» y «La salida anterior decía…».
- En la misma `SALIDA.md`, «ya no promete» pasó a «no promete».
- U-N4.9 L805: saqué «que esta corrida no corrigió».

**Para la presidencia (no los toco: son código o registro de la corrida).**
1. `panel.css` de EJ-N4.19: el botón del cajón se ve con el menú anclado. L44 queda antes de `.icon-btn` (L49), con la misma especificidad. El texto lo declara como defecto en la apertura, en T-N4.9.2 y en sus puntos clave. Corregirlo cambia el código copiado: sólo si la presidencia lo pide.
2. EJ-N4.4: el contador se ve «en0segundos». Está declarado en la `SALIDA.md` y en U-N4.1.
3. El punto de montaje `/g7` (20 veces en `navegador.sh`, las dos `SALIDA.md` y `navegador.txt`) viene del nombre del grupo. No es contenido de la bitácora, pero no le dice nada al lector. Cambiarlo es otra corrida.
4. En el contenedor de Playwright se bajó `playwright-core@1.62.1` de npm. La versión es fija y está declarada en «Red». No se trajo ninguna imagen.

`docker ps --filter name=guias-`: no hay nada encendido.
