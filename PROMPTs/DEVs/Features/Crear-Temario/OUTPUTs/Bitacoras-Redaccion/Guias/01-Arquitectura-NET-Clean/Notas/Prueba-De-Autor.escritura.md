# Fase 1215 · pieza 3, la prueba de autor en U-N2.5 y U-N3.6 · escritura

**Qué se hizo.** Sin código nuevo: la prueba ya existe en EJ-N3.15 (rev. 73a6603; `SALIDA.md` paso 6, L256-L307, y falla del paso 7, L308-L498). Se reemplazaron sólo los bloques marcados, con Edit (despacho 1215, excepción a la carta 019 §1, regla 2):
- U-N2.5 L21 (línea de estado de EJ-N2.11): la prueba está en EJ-N3.15 y la cita T-N2.5.1, parte 4. 257 → 322.
- U-N2.5 L42 (cabecera de T-N2.5.1): EJ-N3.15 entra en «Ejemplos». 181 → 261.
- U-N2.5 L82 (parte 2, interceptor): «lo probará EJ-N2.11 (ola 3)» → «lo prueba EJ-N3.15». 119 → 99.
- U-N2.5 L459 (parte 4, «Lo que falta»): ahora «La prueba de autor con identidad, en EJ-N3.15»: qué suma EJ-N3.15, las dos pruebas por nombre y archivo, el tramo del paso 6 (pedido, 201, fila, `Passed`), la orden `dotnet test` de L257 (carta 026, línea 11) con remisión a T-N3.6.1 parte 4 para los `docker run` y la variable, la falla del paso 7 y la diferencia de cuenta (`postgres` en EJ-N3.15, `app_tramos` en EJ-N2.11). 442 → 2.735.
- U-N3.6 L680 («Lo que no mide este ejemplo»): la frase de la ola 3 se cambió por la vía de QGIS, que mide EJ-N2.11 y EJ-N3.15 no repite (`SALIDA.md` L54). 163 → ~300.

`grep -i "ola 3"` da 0 en los dos archivos (carta 026, línea 8).

**Caracteres por sección (wc -m, después):** T-N2.5.1 44.131 (antes ≈ 41.780, +5,6 %); T-N2.5.2 13.904 (sin cambio); apertura de U-N2.5 6.319; T-N3.6.1 51.255 (+≈ 140); T-N3.6.2 14.307 (sin cambio).

**Alarma (carta 026, línea 13):** T-N2.5.1 y T-N3.6.1 ya pasaban de 30.000 antes de esta fase; T-N2.5.1 está entre las tres que la carta 026 §2 manda a la errata 2.1.3. Lo que suma esta pieza es la cita y el tramo que M5 pide.

**Decisiones técnicas (se avisan).**
- La salida pegada es un recorte literal del paso 6 con `(…)`; las órdenes de contenedor no se repiten: van por remisión a T-N3.6.1 (versión y entorno una vez por capítulo, línea 6; la paráfrasis entre capítulos es de la cohesión).
- Se dice que EJ-N3.15 entra como `postgres`: la prueba muestra a la aplicación, no a la base con `app_tramos` (U-N3.6 L822 y `SALIDA.md` L53).

**V-NOV:** «¿dónde corro esto si EJ-N2.11 no lo tiene?» → la carpeta y la orden quedaron en el bloque. «¿Por qué otro ejemplo?» → la frase «en esta unidad nadie dice todavía qué persona escribe».

**Para la presidencia (fuera de los bloques; no se tocó).**
1. U-N2.5 L17 (apertura, «Lo que no cubre») termina «y al final la prueba de autor por vía (aquí)»: ya no es cierto; la prueba vive en U-N3.6.
2. U-N2.5, T-N2.5.1 parte 7 (L525): «Fuentes» no lista `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/` (`SALIDA.md`, pasos 6 y 7).
3. README de EJ-N3.15, L52: «La prueba de autor de EJ-N2.11 … se suma a ese ejemplo»; es de `RG/`, no de este rol.
4. U-N2.5 parte 5 no trae pistas (carta 026, línea 10): es de la fase de costuras (1234).
