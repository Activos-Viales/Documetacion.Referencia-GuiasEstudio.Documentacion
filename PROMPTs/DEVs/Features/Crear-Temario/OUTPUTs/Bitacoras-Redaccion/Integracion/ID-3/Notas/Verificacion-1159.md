Método: verificador final de la fase 1159 (despacho 1159; carta 019), sin cómputo, no corrige
Fecha-hora: 2026-12-10 02:22
Quién: verificador

# 1159 · verificación final

1. **CONFORME.** `sistema/SALIDA.md` de ID-3 (corrida 01:44-01:47, `rc final: 0`) y `SALIDA.md` de PdC-5 (01:58-02:00) existen. La capa a mano hace fallar a PdC-5: «FALLA PROVOCADA · M3-baja · … dibuja «RN99990050», y se esperaba «-»: ROJO», y el recuento dice «ROJO en 2 de 3 momentos» (M1 y M3; M2 coincide, como está documentado). Aparte: EJ-N5.13 da 13 de 19, con `rc final: 0`. El aplicador lo dejó pendiente de corrida (hallazgo 2).
2. **CONFORME.** `sistema/compose.yaml`: `127.0.0.1:${ID3_PUERTO_API:-8090}` y `${ID3_PUERTO_PANEL:-8091}`. PdC-5 `probar.sh` L15: `ID3_PUERTO_API=${PDC5_PUERTO_API:-8092} ID3_PUERTO_PANEL=${PDC5_PUERTO_PANEL:-8093}`, y su SALIDA muestra 8092 y 8093. Nota: el compose de EJ-N9.I (1150, `372f648`) usa los mismos 8090 y 8091 por defecto, y su corrida pasó 18080 por variable. Si un lector levanta los dos sin variables, chocan.
3. **CONFORME, con evidencia indirecta.** U-N9.4 no está en git. No hay copia del inicio de la 1159. La más cercana es `scratchpad/c1328/U-N9.4.antes.md` (9/12 20:49). El diff contra esa copia tiene 8 cambios. Seis los asientan las notas de la 1328 (`Costura.MAP-c.ejecutor.md` filas 6 y 7; `Costura.MAP-c.revision.md` corrección 2): L15, L87, L1075, L1682, L2285 y L2331. Los dos de la 1159 están dentro del bloque de EJ-N9.I (L2259 al final): el comentario marcado (L2263) y la viñeta «El panel Blazor» (L2328), como declara `ID-3.aplicacion.md` punto 9.
4. **CONFORME.** Lo nuevo en `RG/Integracion/` es `ID-3…/sistema/`, `PdC-5…/` y el README de EJ-N9.I (2 líneas). Revisé con grep, sin distinguir mayúsculas:
   - bitácora (fase, turno, 11xx a 13xx, K-, P-, `PA:L`, `PC:L`, presidencia, despacho, workspace, infra-db): 0;
   - hosts, IP y rutas locales (i9dev, hpdev, i7infra, 192.168, /vm_ext, /home): 0;
   - claves literales: 0. Las únicas claves son `${…:?}`.

   El único `.env*` es `sistema/.env.example`, con todos los valores vacíos. Ninguna SALIDA nueva muestra pedidos a `tile.openstreetmap.org`: todas dicen «cortados antes de salir: 0 {}». Fuera de la fase: la `SALIDA.md` raíz de EJ-N9.I (1150, sin cambios en git) registra en L254 `{"tile.openstreetmap.org":12}`, 12 pedidos cortados y 0 llegados. Es su falla F2. Lo dejo a la presidencia, por `TR-MAP` §9.
5. **CONFORME.** A las 02:22: `docker ps -a --filter name=guias-` no muestra nada. `docker volume ls --filter name=guias-id3` (y `guias-pdc5`) no muestra nada, y tampoco hay redes ni imágenes `guias-id3` o `guias-pdc5`. No bajé nada.
