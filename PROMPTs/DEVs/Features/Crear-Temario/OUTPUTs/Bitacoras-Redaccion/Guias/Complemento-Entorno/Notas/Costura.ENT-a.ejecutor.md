Método: ejecutor de corridas, grupo ENT-a (carta 039 §2.1; despacho 1328) · Fecha: 2026-12-09 · U-N6.1 a U-N6.5

# Costura ENT-a · ejecutor

Lista: `Pendientes-Presidencia-ENT.md`, sección de la 1148 (la de la 1150 es de U-N6.6, ENT-b), más lo «pendiente de corrida» de las `U-N6.{1..5}.aplicacion.md`. `EJ/` = `RG/Ejemplos/Complementos/Entorno/`.

| Pendiente | Estado |
| --- | --- |
| U-N6.4 H4 (opcional), el caché de capas | **Hecho.** Turno 1460: 9 min en cola, activo a las 20:42, terminado. Tres construcciones de la API sobre una copia `git archive` de `a9d26fc`, fuera de RG. B, sin cambios: todo `CACHED`. C, con una línea en `Program.cs`: `restore` `CACHED`; se rehacen el `COPY` del código y el `publish`. La salida confirma el texto. Nueva `EJ/EJ-N6.10/SALIDA.md` §7, y T-N6.4.1 pega el tramo de C y remite a la §7 (27.782 car.). |
| U-N6.4 H1 / U-N6.5 H8 (EJ-N6.9) | **Hecho, sin corrida:** la presidencia decidió a las 11:09 que es de lectura, y el texto ya lo dice («no se corrió… Se lee»: U-N6.4 L300, U-N6.5 L372). Sin cambios. |
| U-N6.5 H5, la salida de `\dp` en EJ-N6.12 | **Hecho, sin corrida nueva:** `EJ/EJ-N6.12/SALIDA.md` §5, paso 1, suma el archivo `permisos-antes.txt` de la corrida que se muestra (10:37:02, del scratchpad de la 1148: 40 líneas, volcado de 12.065 bytes, igual a `permisos-despues.txt`). U-N6.5 remite a él. |
| U-N6.5 H5: MIT de docker-postgis, `image.source`, `POSTGIS_VERSION` | **No hecho.** Va en el paso 5b de `ID-1/SALIDA.md`. `RG/Integracion/` lo toca sólo INT (carta 039 §1), su despacho no trae esta fila y la 1157 y la 1158 tienen ID-1 en obra (18 archivos modificados, I5 sin commit). En el texto sigue SIN VERIFICAR. A la presidencia. |
| U-N6.5 H6: las filas NuGet en `THIRD-PARTY-NOTICES.md` | **No hecho**, por el mismo motivo (archivo de ID-1). El texto ya dice que faltan y que las licencias quedan SIN VERIFICAR. |
| U-N6.5 H4: Compose con la base `unhealthy` | **No hecho:** se corre sobre ID-1 y su salida va en `ID-1/SALIDA.md`. Mismo motivo; sigue SIN VERIFICAR (L473). |
| U-N6.5 H7: el mensaje del puerto ocupado | **No hecho**, por el mismo motivo. El texto ya dice que sólo la fila 1 es literal. |
| Órdenes de H1 (§6) y H2 (paso 5) en `ID-1/SALIDA.md` | **No hecho**, por el mismo motivo. |
| RG: U-N6.5 H9 (`INSTALACION.md`) y H10 (comentario de `20-cuentas.sh`) | **No hecho**, por el mismo motivo. No se tocó la transcripción (L193-L194, L1022), para que siga igual a `RG/`. |
| U-N6.4 H5 (panel EJ-N4.x) | No es de este grupo: lo tomó ID-1 en la 1156. |
| Largo: T-N6.5.1 mide 35.747 | Para la cohesión. Ninguna sección pasa de 30.000 por esta fase. |
| U-N6.1 H1 y H9, U-N6.2 H2 y H3, U-N6.3 H6 | **Ya resueltos en la 1143** (`Cierre-1143.md` §1, §3, §4 y §6; `Verificacion-1143.md`, CONFORME). Sin corrida nueva. |

**Para el revisor (forma, sin tocar):**
- U-N6.3 L192 todavía dice que la regla para `.slnx` «queda pendiente de una corrida que la pruebe», y la 1143 decidió no sumarla.
- U-N6.5 L23 dice «A CONSTRUIR: la identidad (etapa I4)», que ya tiene el commit `987e043`.

**Archivos:** `EJ/EJ-N6.10/SALIDA.md` (índice y §7), `EJ/EJ-N6.12/SALIDA.md` (§5, paso 1), `U-N6.4.md` (T-N6.4.1, parte 4), `U-N6.5.md` (T-N6.5.3, parte 4, una remisión). El código copiado en los capítulos no cambió.

**Al terminar:** las imágenes `guias-ent-a-cache:1` a `:3` se borraron. `docker ps --filter name=guias-` muestra sólo `guias-ci-*`, del turno 1461 (de otro grupo). No queda nada encendido de este grupo.
