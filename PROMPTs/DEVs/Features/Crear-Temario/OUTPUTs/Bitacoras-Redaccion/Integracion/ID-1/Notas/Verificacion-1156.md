# Verificación final de la fase 1156 (2026-12-09)

Sin cómputo (git, grep, `docker ps`, `docker volume ls`). No corrige.

**1. Etiquetas: CONFORME.** `git tag -l 'id1-*'` da `id1-i1` (300504a, padre e22d41d) e `id1-i2` (09991a8, padre 300504a), en `construccion/escritura`. `git diff-tree` de cada una: todas las rutas están bajo `Integracion/ID-1-Compromiso-Desde-Cero/` (7 y 13 archivos). Nota: el commit de `id1-i1` reescribió la `SALIDA.md` de EJ-N6.11 (de 95c5fdd) con la de I1. La copia de trabajo la repone y pasa I1 a `SALIDA-I1.md`, que no está versionada. El README lo declara (L17). Queda para el commit de cierre, junto con README, INSTALACION, SALIDA-I2 y Pruebas-De-Concepto/, sin versionar.

**2. SALIDA y terminado por incremento: CONFORME.** I1: `SALIDA-I1.md` (en la etiqueta, `SALIDA.md`) y README §I1 (L154–235), con tabla punto por punto: Anexo D.4, puntos 2, 4 y 5, regla de dependencia (PdC-4) y panel por HTTP. Este último dice «No está», y es la diferencia declarada según la decisión 1 de la presidencia. I2: `SALIDA-I2.md` y README §I2 (L237+), con HC-1 a HC-4 por criterio y los puntos 1 a 4. I0 no tiene etiqueta; tiene su terminado, con las entregas de T1 a T4 y el punto 6. Nota: en I2, la fila de dependencias cumple «para las capas». La prueba del panel de PdC-4 no se volvió a correr sobre el panel de I2, y PdC-4 §4 lo pide cuando el panel cambia.

**3. PdC-4 y PdC-2: CONFORME.** PdC-4/SALIDA.md: verde (7 de 7, pasos 1 y 5) y rojo en la copia de `/tmp` (pasos 2 a 4: tres referencias prohibidas, rc 1 esperado). PdC-2/SALIDA.md: 24 de 24 comprobaciones, verde con la API (2.1 y 2.3) y falla con la API detenida (2.2 y 3.8). El 403 por API (3.5) y las fallas provocadas en el panel (3.6, 403) y en la API (3.7, 201) muestran el rojo.

**4. Sin bitácora, secretos, .env ni host: CONFORME.** Revisé 27 archivos: el diff contra 95c5fdd de ID-1 y lo no versionado de `Integracion/`. Busqué fases (11xx/12xx), turno, sesión, mesa, presidencia, `workspace-dev`, `infra.`, K-, P-, PP-, D8, `PC:L`/`PA:L`, V-xxx, Claude, nombres de host, IP privadas, `/vm_ext`, tokens, `PASSWORD=` o `CLAVE=` con valor, y cadenas de 40 o más caracteres. Lo único que apareció: «1.1239 Seconds» (un tiempo de dotnet), `PASSWORD=<una…>` (un marcador) y `127.0.0.1`. No hay ningún `.env` salvo `.env.example`, que tiene las claves vacías, y `.gitignore` cubre `*.env`. Las claves de PdC-2 se generan en `probar.sh` y no salen impresas.

**5. Contenedores y volúmenes: CONFORME.** No hay ningún `guias-id1*` ni `guias-pdc*`, en contenedores ni en volúmenes. Siguen encendidos `guias-1154-n1223m`, `guias-sdd-1153-db`, `guias-ia-gateway` y `guias-ia-motor`, del proyecto `guias-ia`. Son de otras fases (nombre y proyecto): no se tocaron.

**Resultado:** CONFORME en los cinco puntos, con dos notas. Primera: el commit de cierre tiene que versionar `SALIDA-I1.md` y la `SALIDA.md` repuesta de EJ-N6.11. Segunda: falta volver a correr la prueba de PdC-4 sobre el panel de I2.
