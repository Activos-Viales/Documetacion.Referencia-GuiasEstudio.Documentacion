Método: verificador final, sin cómputo (despacho 1221) · 2026-12-09

# Verificación de la fase

## Fase 1221

**1. Capítulos y notas: OBSERVADA (leve).** Están U-N5.8.md, U-N5.4.md (bloque de EJ-N5.13 en L993) y U-N5.5.md (EJ-N5.11), con `U-N5.8.aplicacion.md`, `U-N5.4.aplicacion-1221.md` y `U-N5.5.aplicacion-1221.md`. `wc -m` por sección (`##`/`###`): U-N5.8 6.857 · 25.021 · 14.237 (ninguna > 30.000). U-N5.4: T-N5.4.1 32.400 · T-N5.4.2 56.263 · T-N5.4.3 37.605. U-N5.5: T-N5.5.1 41.914 (las demás < 30.000). La nota señala T-N5.4.2, T-N5.4.3 y T-N5.5.1. T-N5.4.1 (32.400) aparece medida pero no señalada. No cambió en esta fase.

**2. RG sin bitácora ni secretos: CONFORME.** Revisé los 31 archivos de `Ejemplos/02-Pruebas` que da `git status --porcelain -uall`, más `Ejemplos/README.md` y `Ejemplos.sln` (15:09). Busqué fase, turno, host, i9dev, hpdev, K-, P-, PN-, AJ-, 1221, 1149, 1150 y correr-con-turno: no aparece ninguno. «sesión» aparece sólo como la sesión del usuario de la app. Las claves van por variable (`Password=${…:?falta}`, `$POSTGRES_PASSWORD`). Sólo hay `.env.example`, con las claves vacías, y no hay ningún `.env` ni archivo de cookies. El resto de `status` (06-Capa-IA, 07-Movil, EJ-N6.10, ID-1) es de otras fases.

**3. Contenedores `guias-`: CONFORME.** No queda ningún `guias-g2b-*` ni `guias-ej-n5-11`. Sigue encendido `guias-id1-compilar` (creado a las 18:33Z, ID-1), que no es de esta fase y no se tocó.

**4. Testcontainers y volúmenes: CONFORME.** `docker ps -a --filter label=org.testcontainers` sale vacío. `docker volume ls --filter name=guias-` muestra sólo `guias-ia-modelos` (proyecto `guias-ia`, de las 09:04), que es ajeno. No queda ninguna red `guias-`.

**5. Sólo los bloques del hueco: OBSERVADA.**
- U-N5.5: comparé el 1149 con el actual (copias del scratchpad). Cambiaron la cabecera, la parte 4 y las «Fuentes» de T-N5.5.1, y la frase de T-N5.5.4, parte 2, que anunciaba EJ-N5.11. Todo está declarado en las notas y entra en la decisión 8.
- U-N5.4: de la aplicación, el diff coincide con su nota. Además del bloque, cambiaron la cabecera de T-N5.4.2, la parte 1 (L605, «ficha»), la pista de la parte 5 (L1318), varias partes de T-N5.4.3 (P-3, más que «su línea») y las «Fuentes».
- L605 y L1318 quedan fuera del hueco y de la P-3, aunque están declaradas (H-4).
- No hay copia de U-N5.4 previa a la escritura de la 1221: ese tramo se cotejó sólo contra `U-N5.4.escritura-1221.md`.
