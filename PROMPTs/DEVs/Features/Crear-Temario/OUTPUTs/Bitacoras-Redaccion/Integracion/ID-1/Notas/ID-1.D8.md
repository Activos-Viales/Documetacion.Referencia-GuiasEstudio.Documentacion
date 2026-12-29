# ID-1 · Deuda D8 y código de cada etiqueta (V-COO, 1156, 9/12)

Leí `ART` §7, `NI` §4.2, `CDE` §2-3, `PA:L239`, `PC:L275-L277`, `L340-L342`, `L385-L387` y el código de EJ-N1.11, 3.9, 3.16, 4.20 y EJ-N6.10, sin correr nada.

**(a) Terminado de I1.** Los seis puntos rigen por caso de uso («Cada caso de uso en todas las capas», `PC:L342`). El de I1 es el hito «36 h: primera integración aprobada; […] esqueleto completo» (`PC:L385`), más K-I.2. Los puntos 2 y 5 salen del terminado de I1: EJ-N1.11 no tiene regla ni escritura, y los pasaría vacíos. El 5 y el «primer registro de fecha y autor» (`PC:L277`) van a I4 (U-N2.5, U-N3.6). Del 4 queda «levanta desde cero» (`down -v` y `up`); en otra computadora, I5 (`PA:L205`).

**(b) Pantalla de I2.** «Sin pantalla» (`PC:L386`) es el hito de 39 h dentro del incremento de 37 a 49 h, no su final, y la tarea 6 pide la «API probada antes que la pantalla» (`PC:L342`; `PA:L239` 3). I2 conserva U-N4.1 a U-N4.3, en este orden: modelo y base, API contra PostGIS, pantalla.

**Código de cada etiqueta.**
- `id1-i1` = EJ-N1.11 (decisión 1) + `db`. Tiene cinco capas, `/capas` y Panel → Contracts. No tiene entidad, base que use la API, ingreso ni panel que llame a la API: no hay `HttpClient`. El README de I1 declara esas cuatro diferencias.
- `id1-i2` = EJ-N4.20 (EJ-N3.16 + panel 4.19 + ABM). Es el único paso con `PUT` (HC-4) y con un panel que lee la API (`ClienteDeTramos`). Sus migraciones son las de 3.16, así que `db/esquema.sql` sirve. HC-1: el panel muestra zonas como «datos de ejemplo» y el endpoint está A CONSTRUIR (`CDE`). Se declara.
- **Choque con la decisión 1** («el ingreso […] llega en I2»): EJ-N3.9 tiene ingreso y no tiene `PUT`; EJ-N4.20 tiene `PUT` y no tiene ingreso. Elegí 4.20 porque I2 cierra HC-1 a HC-4 (`CDE` §2; paso 5) y la 1157 porta EJ-N3.9 en I4 («la identidad de ID-1 llega en la 1157, I4»). El ingreso queda declarado de I1 a I3. Si rige el literal: I2 = EJ-N3.9, y HC-4 queda abierta.
- **PdC-2, tramo I1:** sobre I1 no prueba nada, porque el panel no llama a la API. Corre sobre `id1-i2`.
- **Panel de I2:** EJ-N4.20.Panel referencia `EJ-N4.20.Componentes`, que `EJ-N6.10/panel/Dockerfile` no copia (L13-18). Con sólo `ARG PREFIJO`, la restauración fallaría (lo deduje leyendo, sin corrida). No amplío la excepción: el Dockerfile del panel de I2 va en la carpeta de ID-1 (`PLAN` §5.5).

**Errata 2.1.3, `ART` §7:**
1. «Queda abierto, sin decidir» pasa a «Resuelto (deuda D8, fase 1156)», con (a) y (b) tal como están arriba.
2. «Dueño de los dos puntos» pasa a: «Resuelta por V-COO en la 1156 (`BR/Integracion/ID-1/Notas/ID-1.D8.md`)».
3. En la tabla, I1 suma «terminado: hito del esqueleto (`PC:L385`) y K-I.2» e I2 suma «39 h sin pantalla: hito intermedio».
4. Una fila 2.1.3 en el control de cambios. `NI` §4.2 (I1, «puntos 2, 4 y 5») queda atrasado: rige `ART`.
