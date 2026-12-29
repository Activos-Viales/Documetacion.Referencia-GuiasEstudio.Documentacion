# Pendientes de la presidencia · las integraciones (ID-1, ID-2, ID-3 y las PdC)

Cada punto dice quién lo toma: la **1328** (costuras: el grupo «Integración» toca `RG/Integracion/`), la **1163** (cohesión) o la fase que sigue.

## 1156 (ID-1 de I0 a I2, PdC-4 y PdC-2), cerrada a las 16:47 del 9/12

Fueron 13 agentes: 466,5 contra 885, 0,53×. I1 e I2 corrieron desde cero: `probar.sh`, 34 de 34 en HC-1 a HC-4. PdC-4 y PdC-2 también corrieron. El verificador da CONFORME en los cinco puntos. Commits: `300504a` (I1), `09991a8` (`id1-i2`) y `73400dc` (EJ-N6.10, los arreglos de ID-1 y las PdC).

### Decisiones de la presidencia (16:5x)

1. **El ingreso llega en I4, no en I2.** Rige sobre la decisión 1 del despacho de la 1156. V-COO mostró que ningún paso de la cadena tiene a la vez el ingreso y el `PUT` que pide HC-4. Por eso I2 es EJ-N4.20, y la identidad entra en I4, que en la 1157 ya es el incremento de los niveles y del autor (`ID-1.D8.md`).
2. **El `.dockerignore` de EJ-N6.10 queda ratificado:** la línea del esqueleto excede la decisión 2, pero sin ella `id1-i1` no construye.
3. **`id1-i1` se movió a un commit lateral, `fd95a76`** (su padre es `300504a`, más los cuatro archivos de EJ-N6.10), para que el incremento construya desde su etiqueta. Antes apuntaba a `300504a`: si hiciera falta volver, `git tag -f id1-i1 300504a`. La rama no se reescribió. En `id1-i1`, `SALIDA.md` es la de I1, coherente con su README; en la punta de la rama, la salida de I1 es `SALIDA-I1.md` y `SALIDA.md` es la de EJ-N6.11 (el P0 de la revisión).
4. **El turno 1330 fue `prioritario` y no `liviano`,** en una sonda. Tuvo turno, así que no es falta.

### Para la 1328 (grupo «Integración»)

- **Pendiente de corrida:** construir `id1-i1` desde un clon limpio (`git clone` local, `git switch --detach id1-i1`, compose con un turno). Confirma la decisión 3.
- **PdC-4 sobre el panel de I2:** la prueba filtra `Tramos.*` (L20 y L77), y la biblioteca de I2 es `Componentes` (hallazgo 10). Se ajusta el filtro y se vuelve a correr sobre `id1-i2`.
- **El aviso de U-N4.5** (guía 1): el punto de ingreso del panel no atrapa la `HttpRequestException`. Con la API detenida, el ingreso por el panel de EJ-N4.12 da 500 (PdC-2, `SALIDA.md` 3.8). Se corrige en EJ-N4.12, con su corrida, y el capítulo copia el cambio. Lo hace el grupo «Integración», porque la 1234 y la 1324 ya cerraron.

### Para la 1163 (cohesión)

- **`MR` §5** todavía dice que D8 está abierta: está resuelta (`ID-1.D8.md`).

## 1157 (ID-1 de I3 a I5, PdC-3 y PdC-1), cerrada a las 21:39 del 9/12

Fueron 10 agentes, en un run con la pausa de la regla 12 en medio: 673,1 contra 1100, 0,61×. Las etiquetas son `id1-i3` (`f8b1f82`), `id1-i4` (`987e043`) e `id1-i5` (`1ccaf82`). El caso, PdC-3 y PdC-1 quedaron en `06c36c0`.
- **I3** corrió completo: 65 de 65 comprobaciones del sistema, 67 pruebas de integración contra PostGIS y 176 sin base.
- **I4 y PdC-3** corrieron completos: `probar.sh` 92 de 92. PdC-3 vio fallar las 4 pruebas del autor contra el modelo malo.
- **I5 está construido y compila, pero no corrió desde cero, ni corrió PdC-1:** el motor de contenedores de i9dev dejó de crear contenedores a las 20:53 (BLOQUEO).

### Decisiones de la presidencia (21:4x)

1. **El mensaje de `1ccaf82` (`id1-i5`) dice «se levanta desde cero», y esa corrida no se hizo.** El historial no se reescribe, porque encima hay commits de otras fases. El README y `SALIDA-I5.md` lo declaran pendiente de corrida. Cuando pase la corrida desde cero, su commit lo confirma y **la etiqueta `id1-i5` se mueve a ese commit**. Si hiciera falta volver, `git tag -f id1-i5 1ccaf82`.
2. **El catálogo de EJ-N2.9 entra en I5,** no en I3: su semilla repite los datos de `sembrar.sql`.

### Pendientes de corrida, cuando el motor vuelva (es decir, cuando INFRA lo confirme)

- **I5 desde cero y PdC-1.** Las órdenes están en `ID-1.I5.ejecucion.md` y `PdC-1.ejecucion.md`. Después se mueve `id1-i5` (decisión 1).
- **El panel con el nivel 1** recibe la negativa al escribir. Hoy está SIN VERIFICAR en el navegador.
- **Una falla provocada de PdC-1** que separe un volumen cargado (R2 de la revisión).

## 1328, grupo INT (cerrada a las 21:39)

Los tres pendientes quedaron sin corrida, por el BLOQUEO del motor:
- **`id1-i1` construye desde el clon limpio** con `build --no-cache` (rc 0): la decisión 3 de la 1156 se confirma en lo que se pudo correr. Faltan `up` y `probar.sh`.
- **PdC-4 sobre el panel de EJ-N4.20** y **EJ-N4.12 corregido** (el ingreso con la API detenida) están en el árbol **sin commit**, a la espera de su corrida (el commit de la 1328 se rehízo sin ellos: `fa24733`). PdC-4 suma un paso 5 y un filtro por categoría, más de lo que pedía la lista: se aceptan, porque el filtro es lo que pedía el hallazgo 10 y el paso 5 lo prueba.
- Los guiones para reintentar están en `scratchpad/int1328/`. Quedan el volumen `guias-1328-i1_datos` y las imágenes `tramos-*:1328-i1` hasta que el motor responda.

## 1158 (ID-2: B, C por incremento, PdC-6 y la comparación), cerrada a las 23:11 del 9/12 · commit `d8f1763`

Son 17 agentes: 424,8 contra 1970, 0,22×. El motor estuvo trabado de 20:54 a 21:46, y la fase retomó desde su caché. Las notas están en `BR/Integracion/ID-2/Notas/`: `ID-2.revision.md` tiene 11 hallazgos y ningún P0, y `Verificacion-1158.md` da cuatro CONFORME y una OBSERVADA, la de las etiquetas.

### Decisiones de la presidencia (23:1x)

1. **Etiquetas.** `id2c-i3` se movió a `025baa0`, porque las sesiones de la spec 002 son del incremento 3, y `id2c-i5` se borró, porque i5 (HC-9) quedó A CONSTRUIR, igual que i4. El README de C lleva `025baa0` en la fila de `id2c-i3`. **El mensaje de `025baa0` dice «incremento 5»:** se corrige en la revisión de los mensajes antes de publicar, junto con los que nombran la fase. Ahora no se reescribe la historia, porque encima está `6be7e27`.
2. **D1 queda abierto a propósito.** Es lo que pasó y muestra que «Converged» no cierra lo que encontró analyze (como la decisión 1 de la 1153). Lo dicen `SALIDA-I3` §3 y el README de C.
3. **La regla de la copia de las sesiones:** las copias quedan iguales y `SALIDA-I3` §1 dice la regla exacta. El marcador «<archivo temporal del agente>» tapa también la ruta del repo de trabajo, así que buscar en las copias no detecta una lectura de B por ruta absoluta.
4. **El enlace de B con `id1-i3` a `id1-i5`** está puesto, con `1ccaf82` en la fila de `id1-i5`. **Cuando la 1390 mueva `id1-i5`, se actualiza esa fila** del README de B.
5. **La sonda con `liviano`** (carta 019 §8) se enmendó: ahora va con `prioritario 1 1`, por la falla de la 1350.

### Para la 1390

- **El control positivo de `leyo-a-b.sh`** y **`dotnet test` sobre `git archive id2c-i2`**: puntos 6 y 7 del ejecutor de Integración.

### Para la 1163 y después

- **La constitución de C, L2** («borrador para revisión; se quita antes del commit»): viene de EJ-N8.5 y es salida del agente. Queda como la dejó la corrida. La cohesión no cambia `RG/Ejemplos/` (carta 037 §1), y corregirla en la copia rompería la «copia declarada». Si hace falta, el README de EJ-N8.5 la señala en otra fase con corridas.
- **i4 e i5 de C (HC-7 a HC-9):** A CONSTRUIR, con su fila en `ERR` §2.
- **El scratchpad de la 1158** (`id2c-1158-aux`, de 12 MB, con los registros crudos, `id2c-1158-consignas`, `id2c-i2-scripts` y `pdc6`) se borra al cerrar la 1390.

## 1390 (retrabajo de las corridas que trabó el motor), cerrada a las 02:04 del 10/12 · commit `dbde341`

Hechas, con turno `prioritario`: PdC-4 con su control, EJ-N4.12 con el ingreso con la API detenida, `id1-i1` desde un clon limpio, el control positivo de `leyo-a-b.sh` (PdC-6 §4) y la corrida propia de `id2c-i2` (118 en verde, SALIDA-I2 §7). La nota es `Retrabajo-Motor.ejecucion.md`, y sus guiones y registros están en `scratchpad/r1390/`.

### Lo que quedó en rojo

- **P1:** I5 levanta desde cero y `probar.sh` da 96 de 96, pero la aceptación no pasa. `HC9_las_rutas_…` hace `JsonDocument.Parse` del cuerpo del 201, que viene vacío, porque el id va en `Location`. Fallan HC-9.2 y HC-1.1.
- **P2:** `probar.sh` y la aceptación no pueden compartir la base. Los README ya dicen que entre las dos se baja con `down -v` y se vuelve a levantar.
- **P2b:** `integracion.sh` sale con 0 aunque haya pruebas en rojo, porque termina en `|| true`.
- PdC-1 da `DesdeCero` 3 de 5, por P1 y P2. La falla R2 sí separa el volumen cargado.

### Decisiones de la presidencia (02:1x)

1. **`id1-i5` no se mueve** y queda en `1ccaf82`. La fila de `id1-i5` del README de B sigue como está.
2. **P1, P2b y la nueva corrida de I5 y de PdC-1 van a la 1397**, de 05:45 a 07:30, después de la cohesión. Cuando la aceptación dé verde, la presidencia mueve `id1-i5` al commit de la 1397 y actualiza la fila de B.
3. **ID-3 (1159) no hereda el problema.** `sistema/` no tiene la prueba HC-9, y la única lectura de JSON (`ClienteDeLaCapa.cs`) es de la capa. ID-3 parte del código de `id1-i5`, y la 1397 no cambia ese código, sólo las pruebas y el guion de integración.
4. **U-N4.5 L26** ahora cita `dbde341` y la corrida de los pasos 15 a 17 del 10/12.
5. **Del scratchpad:** `int1328/` y `r1390/` quedan para la 1397. Los demás directorios de la 1158 se borran ahora.

## 1159 (ID-3, el tramo en el mapa, y PdC-5), cerrada a las 02:22 del 10/12 · commit `adce941`

La 1159 usó 6 agentes, con 340,4 contra 520. ID-3 está en `ID-3-Tramo-En-El-Mapa/sistema/` y corrió desde cero sobre `id1-i5`. PdC-5 corrió desde cero, y una capa cargada a mano da rojo en M1 y M3. El caso de estudio pasa a la 0.2.1, con la fila I6 y HC-10 a HC-14 como ILUSTRATIVAS. La revisión dejó 10 hallazgos y el aplicador los aplicó todos; la verificación dio CONFORME en los cinco puntos. Las notas están en `Integracion/ID-3/Notas/`.

### Decisiones de la presidencia (02:3x)

1. **Los hallazgos 1, 2, 3, 4 y 8**, todos pendientes de corrida, van a la 1397 con un tercer constructor:
   - la escritura de `tramos_consulta`;
   - el verde de PdC-5 con EJ-N5.13 en rojo;
   - ID-3 sobre el árbol de HEAD, que trae el EJ-N4.12 de `dbde341`;
   - la geometría publicada en M2;
   - los digest.
2. **El hallazgo 5 (QGIS puede redibujar un tramo dado de baja)** queda declarado SIN VERIFICAR en «Lo que ID-3 no muestra» y pasa a `CDE` 0.3. No se suma una regla a `80-id3.sh`, para que ID-3 siga lo que dice el caso en su versión actual.
3. **Lo que el rol 3 tocó fuera del encargo literal** se asienta así: la línea de estado y «Qué no es» del README de EJ-N9.I, y una frase de `CDE` §2. Las dos cosas siguen la decisión 4 y no cambian nada que se haya corrido.
4. **Los 12 pedidos a `tile.openstreetmap.org` de la `SALIDA.md` de EJ-N9.I** son su falla provocada F2: se cortaron antes de salir, y no llegó ninguno. Quedan como están, porque muestran el corte.
5. **Los puertos 8090 y 8091**, que EJ-N9.I y ID-3 usan por defecto: el README de ID-3 va a decir cómo levantar los dos a la vez (lo hace la 1397).
