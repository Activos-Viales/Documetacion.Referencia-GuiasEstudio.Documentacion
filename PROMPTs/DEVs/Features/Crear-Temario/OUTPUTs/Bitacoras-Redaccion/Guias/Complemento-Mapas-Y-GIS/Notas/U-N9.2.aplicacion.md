# U-N9.2 · aplicación (fase 1150, tanda 1)

Aplicador (carta 019 §2.5; despacho 1150; carta 026 §3). 2026-12-09. Verifiqué en `FPT` L357 (§2.4), L1341-L1347 y L1616-L1617; `IDEA` L76; `S:` 07 L137; `paso-dotnet.sh` L17-L22; `fallas.sql` L20-L22. Abrí hoy *KML Reference* y la hoja de ruta de QGIS (R3, cita literal). Sin corridas.

## Hallazgos

1. **Aplicado.** T-N9.2.5, parte 7: un párrafo con las tres citas del Plan, tres filas nuevas (validación con las reglas de la red, otros datos del archivo y mantenimiento, con «no se midió» donde corresponde) y un punto en la lista.
2. **Aplicado.** La ficha de `<LineString>` sí se abrió: «Two or more coordinate tuples… longitude, latitude, and altitude» y «The altitude component is optional». «in decimal degrees only» queda atribuida a `<LinearRing>`, la única ficha que lo dice.
3. **Aplicado.** Los tres `dotnet run`, cada uno con su `ConnectionStrings__Tramos` y su rc esperado, como en `paso-dotnet.sh`.
4. **Aplicado.** `ImportadorTests.cs` entero (78 líneas), con puntero a `SALIDA.md` §5. `LectorKmzTests.cs` queda remitido. Revierte la decisión de la escritura de no copiarlo.
5. **Aplicado: SIN VERIFICAR y pendiente de corrida.** F4 se corrió con grados; la variante con metros queda SIN VERIFICAR en el texto. Para la presidencia: sumar a `fallas.sql` un F5 con `6460000 6170000` sin SRID.
6. **Para la presidencia (no es mío).** `EJ-N9.2/SALIDA.md` §2, paso 5: «a 0,3 m del primero» → «a 0,3 m de la línea».
7. **Aplicado: SIN VERIFICAR y pendiente de corrida.** Una viñeta con la explicación probable (plano de los grados frente a geodésica). Corrida pendiente: `ST_Distance(punto, línea)` sobre `geometry`; se espera 0.
8. **Aplicado.** «[15]» → «[…]».
9. **Aplicado.** Cita de `FPT` L357, «abre sin programar los archivos KMZ que exporta Google Earth» (§2.4, también en «Fuentes»).
10. **Aplicado.** T-N9.2.1: el mismo tipo de hallazgo puede ser punto o línea (fisura de 300 m, ILUSTRATIVO), ejemplo propio sin nombrar `IDEA`. T-N9.2.2, parte 7: el contraste del sistema de referencia (coordenadas derivadas de la progresiva = regla a), sin nombre ni ruta.
11. **Aplicado.** «3.44.16 LTR» con la cita de la hoja de ruta (abierta hoy: «Currently available binaries: LTR 3.44.16 and Latest 4.4.0»), en «Fuentes» con fecha; la corrida la confirma.
12. **Para la presidencia.** Errata 2.1.3: T-N9.2.4, «sistema viejo» → «sistema vigente»; T-N9.2.3, 0,02 → 0,05. El texto no cambia.

## Caracteres finales (`wc -m`)

Apertura 3.520 · T-N9.2.1 20.805 · T-N9.2.2 15.870 · T-N9.2.3 16.074 · T-N9.2.4 23.815 · T-N9.2.5 29.711 · total 109.795 (antes 102.189, +7,4 %).

T-N9.2.5 creció +24,6 % (23.850 → 29.711), por M4 y por las líneas 1 y 11 de la 026: `ImportadorTests.cs` entero, las órdenes de las tres importaciones y las filas B del estudio. Queda fuera del rango de 11.000 a 26.000 por ese motivo, y debajo de 30.000, así que no se señala. Quité una salida de `dotnet test` que repetía «Las 10, en verde».
