# Corridas con modelo · EJ-N12.26 y EJ-N12.23 (fase 1154, 2026-12-09)

Rama (a): no se miró el archivo de claves; Gemini y Claude, teóricos. Servidor: compose de la 1219, `qwen3.5:4b` (digest `d8b0f5e9…`), 4 CPU / 8 GB.

| Ejemplo | Estado | Salida | Turnos |
| --- | --- | --- | --- |
| EJ-N12.26 con modelo | CORRIDO: build 0/0, 18/18; navegador ×2, 4 de 4 redactadas por vuelta, 0 FALLA | `SALIDA.md` «Con modelo» (D, E, F); `capturas/n12.26-m1…m4-*` y `navegador-modelo.txt` | 1375 (SDK), 1380 y 1383 (navegador) |
| EJ-N12.23 con modelo | CORRIDO: 17, 16 y 17 de 26; herramienta 26/26; **NO ACEPTADA** (rc 1); 1.386 s | `SALIDA.md` «… la salida (2026-12-09)» | 1384 |
| compose | up 19:40:56, down sin `-v` 20:08:56 UTC | — | 1378 (4/8, cerrado) |

Ninguna corrida pasó la hora: sin BLOQUEO. `--juez-modelo` no se corrió: SIN VERIFICAR.

**Lo que construí (se avisa):** en EJ-N12.26, `Consola:Redaccion=modelo` en `Program.cs`: `new Redactor(RaizDeIA.CrearCliente(<sección IA>))`, y la referencia a `EJ-N12.25.Proveedores` en el csproj del panel. Más `corrida/sdk-modelo.sh` y `capturas/navegador-modelo.{sh,mjs}`. Las secciones A, B y C no se tocaron.

**Para la escritura:**
- U-N12.9: las 8 redacciones pasaron `EsValida` (no traen cifras). En la vuelta 1, «bacheo» **dice lo contrario** de la fija («debe ser reparado mediante una obra») y igual se muestra con «Redactado con IA: verificá». La verificación por números no ve el sentido. Primer pedido, 37,7 s; luego, de 6 a 15 s.
- U-N12.6: el oráculo por subcadenas da un falso positivo (B-04: «esta asfaltado» dentro de «no está asfaltado»; es el único dato inventado y por él cae C2) y un falso negativo (B-05: «un único bacheo»). Variación entre corridas; castellano roto («todízia», «chaval»). Por llamada, de 6,8 a 30,9 s (mediana 17,2 s).
- Ninguna salida predicha: todo sale de `SALIDA.md`.

**Defectos fuera de mi rol (no los toqué):**
- `README.md` de EJ-N12.23 y la nota de U-N12.6 dicen `guias-ia_publica`; la red real es `guias-ia-publica` (`name:` del compose).
- El `README.md` de EJ-N12.26 no nombra el valor `modelo` ni la referencia nueva.

**Desvío sin daño:** en la vuelta 1 del navegador, la espera tomaba la marca «Borrador, sin verificar» como primera parte (0,0 s): capturas vacías. Corregí la espera y repetí (1383). De la vuelta 1 quedan sólo los textos y los tiempos totales (F).

Quedan `guias-ia-modelos` (lo borra la presidencia) y los contenedores de otras fases (1153).
`docker ps --filter name=guias-`: guias-sdd-1153-mutantes guias-sdd-1153-db (ninguno mío; nada de `guias-ia` ni `guias-1154`)
