# Costura G2-b (U-N5.4, U-N5.5) · Revisión (fase 1328)

2026-12-09, carta 039 §2.2 y despacho 1328. Sin cómputo. Contra `Pendientes-Presidencia-G2.md` (lo marcado «Para la 1328»), las notas `*.aplicacion*.md` y `Costura.G2-b.ejecutor.md`.

**Veredicto: CONFORME.**

**1. Remisiones.** Todas las `](#…)` existen en la guía, salvo `mr-incrementos` y `mr-escenarios`, que llevan `<!-- etapa 6 -->` a propósito. La lista no pedía arreglos. Sin cambios.

**2. Pendientes.** Todos hechos o con su motivo:
- EJ-N5.8: el `finally`, la fila 7c y el paso 10, y el comentario de `compose.yaml`;
- EJ-N5.13: «siete»;
- EJ-N5.3 como Er (22/22; 2/22 en L59 y L166), con su fila en el README;
- EJ-N5.11: H-7, H-11 y H-10 (paso 7: `Microsoft.Playwright` 1.62.0).

La L60 de EJ-N5.13 se explica sin reescribir la orden registrada, y está bien así. La L838 queda en **BLOQUEO, turno 1472**. Las optativas no se hicieron, con su motivo.

**3. Marcas de otra fase.** No queda ninguna: ni «pendiente de corrida», ni «A CONSTRUIR», ni comentarios a la presidencia. Los SIN VERIFICAR de EJ-N5.3 y de H-10 se quitaron.

**4. Copias iguales a `RG/`.** El cotejo por guion da iguales todos los archivos copiados:
- en U-N5.4: los `.cs`, `compose.yaml`, `.env.example`, los `db/*.sh`, los `.sql`, el csproj y el slnx;
- en U-N5.5: el csproj, los dos `.cs`, `compose.yaml` y `sistema.sh`, y el bloque `cp` es igual al del README.

Las salidas son tramos de su `SALIDA.md`; la única diferencia es `[…]`.

**5. `RG/` sin rastros de la bitácora.** El `grep` de presidencia, fase, turno, carta, host y BLOQUEO en los archivos tocados no encuentra nada.

**Corregí (forma):**
- **U-N5.4, L1407.** «Se observó…» venía después de la frase sobre lo que pasaría *sin* el `finally`, y se podía leer como si se hubiera visto el `Dispose` de Npgsql. Ahora dice «Lo que se observó, con el `finally`, es la segunda corrida…».
- **`SALIDA.md` de EJ-N5.8, L34 (10c).** «Los cuatro intentos» pasa a «los tres intentos que dejarían rastro en los datos»: el `SET ROLE` no se ve en la consulta.
- **La cita de `pg_trigger.tgenabled`.** La abrí hoy en postgresql.org/docs/18 y coincide.

**Para la presidencia y la 1163:**
- **INFRA.** Queda el volumen `guias-g2b-n58_datos`, «in use» por un contenedor a medio crear. No hay contenedores ni red `guias-g2b*`. No lo toqué.
- **L838 de EJ-N5.13.** Queda en BLOQUEO hasta que haya otra corrida.
- **1163.** En U-N5.4, L120, L1399 y L1841 dicen «las mismas cuentas», pero la base suma dos roles. La L1721 dice «SIN CORRIDA» de la variante, que ya corrió en la 1221; es código de `RG/` y no estaba en la lista.
- **EJ-N5.11.** Sigue fuera de `Ejemplos/README.md` y de `Ejemplos.sln`.
