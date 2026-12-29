# ID-1 · I2, escritor del caso (V-COO, V-NOV; 1156, 9/12)

**Qué escribí.** `### I2 · La porción A: el tramo con su superficie`, al final del README de ID-1: estado y etiqueta `id1-i2`, qué demuestra, el orden (modelo y base, API, pantalla: D8 b), cinco diferencias, qué junta (12 piezas por id) y el terminado contra `SALIDA-I2.md`. Sólo agregué: `git diff --stat`, 102 inserciones.

**Medida.** 18.678 caracteres (`wc -m`), dentro de 11.000–26.000. Las órdenes salen de `SALIDA-I2` §5. Los 26 enlaces del README (12 de la sección) existen (`test -d`). `grep` de fases, turnos, K-, P-, D8, `PC:`, `PA:`, `NI` y hosts en la sección: 0.

**Terminado.** `NI` §4.2: puntos 1 a 4 (`FPT:L1557-L1563`), criterio por criterio de `CDE` §3.2. HC-2, HC-3 y HC-4: 11 de 11 cumplen. HC-1: el dato está en la base, pero la consulta no está en la API (en parte), y el alta de una zona da 404 (cumple; cambiar y borrar no se probaron). Los puntos 2, 3 y 4 cumplen; la revisión es un acto del equipo. Además: panel por HTTP, cuenta sin `DELETE`, claves fuera y carga inicial (cumplen), y reglas de capas (cumple, sin la prueba del panel).

**Decisiones (se avisan).**
1. **404 frente a 405 no es una discrepancia.** `CDE` §6 (L274) dice que 405 vale «si la dirección existe para leer» y 404 «si ni la dirección existe». En I2 no hay ninguna dirección de zonas ni de rutas, así que 404 es lo que da esa regla. Lo deduje leyendo `CDE`, sin corrida aparte.
2. **El ingreso, en I4** (`MR` §5; el despacho, en PdC-2). Esto choca con la decisión 1 de la presidencia («llega en I2»), que D8 dejó señalada. Si rige el literal, cambian dos líneas.
3. La pantalla de zonas del panel («datos de ejemplo») no cuenta para HC-1, porque no pasa por la API. Es lo que haría pasar HC-1 un modelo malo.
4. EJ-N3.6 (U-N3.2) va en el texto y no en la tabla, porque no está en el cotejo del despacho. Lo nombro porque EJ-N4.20 no publica OpenAPI (`grep` en `src/`: 0).
5. PdC-2 entra con enlace: su paso 2 corre el panel de EJ-N4.20.

**Para la presidencia.**
- **PdC-4 no corrió sobre `id1-i2`.** El panel suma `Componentes`, y la sección lo declara. Queda como corrida pendiente si se quiere el verde del panel en I2.
- La sección I1 del README todavía dice que PdC-4 y PdC-2 están «A CONSTRUIR» y sin enlace, pero ya tienen carpeta y `SALIDA.md`. No la toqué: es de I1 (revisor y aplicador).
- La parte de arriba (EJ-N6.11) sigue igual. Declaré tres diferencias con I2: el código, las imágenes y los datos.

**Para las notas de `CDE`.**
- HC-4, «Estado del código: A CONSTRUIR», está atrasado: EJ-N4.20 trae el `PUT`, y lo corrió I2.
- Propuesta para la celda de §6: «No existe (405; 404 mientras no haya consulta)».

**Encendido:** ningún contenedor ni turno.
