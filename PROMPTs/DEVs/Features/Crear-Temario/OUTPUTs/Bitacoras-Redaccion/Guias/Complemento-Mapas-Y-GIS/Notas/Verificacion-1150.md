Método: verificación final, sin cómputo (despacho 1150; carta 019)
Fecha-hora: 2026-12-09T14:4x-03:00
Quién: verificador final de la fase 1150

# Verificación de la 1150

**1 · Capítulos y largo: CONFORME.** Están U-N6.6 y U-N9.1 a U-N9.5, y cada uno tiene su `Notas/U-….aplicacion.md` (`ls`). Medí con `wc -m`, cortando en `### T-` y sin tomar los `###` que caen dentro de bloques de código de U-N9.3. Pasan de 30.000: T-N9.3.1 (30.586), T-N9.3.2 (33.521), T-N9.3.3 (35.198) y T-N9.5.1 (31.121). Las cuatro están señaladas: `U-N9.3.aplicacion.md`:L10 («pasan de 30.000 T-N9.3.1, T-N9.3.2 y T-N9.3.3») y `U-N9.5.aplicacion.md`:L8 («T-N9.5.1 pasa de 30.000: se señala»). La sección más larga de U-N9.4 mide 28.347.

**2 · Cierre de U-N9.4: CONFORME.** El bloque `u-n9-4-ej-n9-i` (L2250 a L2324) dice «corrido el 2026-12-09» y coincide con `ID-3-…/SALIDA.md`: `X-Tramos-Sin-Dibujo` en L88, la falla de la provincia en L131 a L138, el largo 5094.5/5095.5 y 5691.2/5692.3 en L219 y L220, `12 {"tile.openstreetmap.org":12}` en L254, la baja en 1 tramo en L303 y `rc final: 0` en L316. Las 4 capturas están en `capturas/`. Sólo cambia la forma: la cita de la falla no tiene la línea en blanco de L134.

**3 · Frontmatter: CONFORME.** Los dos `00-Frontmatter.md` tienen los 18 campos de PL §3, de `doc_id` a `escenarios`, con `guia: complemento-entorno` y `guia: complemento-mapas`. Cada id de `traces` aparece en los capítulos de su pieza: los U, T y H-2 como encabezado y los EJ en el texto. Nota menor: `related` de Mapas nombra `Guias/Complemento-Entorno-Contenedores-Git-CI/`, y el de Entorno usa el nombre de la carpeta; se ajusta en la etapa 6.

**4 · RG/ limpio: CONFORME.** Revisé con `grep` los 193 archivos que entrarían al commit (`git ls-files` con los no seguidos, sin los ignorados). No encontré fases, turnos, sesiones de bitácora, hosts, ids K-/P-/PN-, rutas locales ni claves. «sesión» sale una sola vez, en `EJ-N9.4/db/60-tramos.sql`:L3, y es la sesión del usuario del caso. Los `.env.example` tienen las claves vacías, no hay ningún `.env`, `*cookie*` ni clave privada, y los correos son de `example.com`.
OSM: ningún pedido salió. EJ-N9.6, EJ-N9.8 e ID-3 muestran 12 intentos a `tile.openstreetmap.org` en la falla provocada, cortados con `route(...).abort()` y una red `none` o `internal`, y con «0 llegaron» o «salieron: 0». Supuesto: tomo «pedido» como lo que sale del navegador, como dice la compuerta del despacho («la captura las corta y cuenta cero»). Si se lee al pie de la letra, esas tres quedan OBSERVADAS.

**5 · Contenedores: CONFORME.** `docker ps --filter name=guias-` muestra 0 contenedores, y `-a` también 0. No hay redes `guias-`. Queda el volumen `guias-ia-modelos` (proyecto compose `guias-ia`, creado a las 09:04), que no es de esta fase. No lo toqué.
