Método: revisor de la fase 1159 (despacho 1159, rol 4; voces V-GIS, V-QA y V-NOV; G4 lectura crítica, umbral PROPUESTA), sin cómputo
Fecha-hora: 2026-12-10
Quién: revisor de ID-3 y PdC-5

# ID-3 y PdC-5 · revisión

**Lo que está bien (verificado).** Puertos por variable, 8090–8093, en 127.0.0.1; volumen en `/var/lib/postgresql`; `pg_isready`; QGIS plan A por digest (decisión 7); sin teselas: 0 pedidos cortados en las dos `SALIDA.md`. El largo 7.332,7 m coincide con mi cálculo a mano (haversine ≈ 7.337 m). Ni fuentes privadas, ni hosts, ni rastros de la bitácora en `RG/` (grep). La cita del hito de 92 h es textual (`FPT:L877`). `docker ps` y `docker volume ls` sobre `guias-id3`/`guias-pdc5` dan 0. **Que una capa cargada a mano hace fallar a PdC-5: CONFIRMADO.** Lo muestran el código (`momento()` compara los dos paneles con el mismo esperado, y `RC` pide `MAL=0` y `ROJO=2`) y la `SALIDA.md` (ROJO en M1 y M3). El panel del sistema apuntado a la capa fija no lo corrí, porque este rol no tiene cómputo.

## Hallazgos

1. **P1 · La cuenta de consulta de la base no tiene prueba de escritura en el sistema integrado.** Ancla: el README de ID-3, HC-13, «En parte», y el terminado de I6, «cuenta de consulta con su prueba de acceso» (`FPT:L877`; `NI` §4.2). En PdC-5, las seis de `LaCuentaDeConsultaTests` no corren. Remitir a EJ-N9.5 no alcanza (R4): `80-id3.sh` cambia los permisos de la base integrada. Un `GRANT UPDATE` a `tramos_consulta` pasaría ID-3 y PdC-5 con `rc 0`. Dirección: en PdC-5 §5, sumar `como tramos_consulta 'UPDATE "Tramos" SET "DadoDeBaja"=false WHERE "Codigo"=…'` y esperar `permission denied`. Pendiente de corrida.
2. **P1 · PdC-5 da verde con EJ-N5.13 en rojo.** Ancla: `PdC-5/pruebas/probar.sh` L149-150, y en la `SALIDA.md`, «rc de dotnet test: 1» seguido de «✓ 6 6». La compuerta queda invertida: si se arregla EJ-N5.13, PdC-5 da ✗. Dirección: lo esperado es 19 y 0. Las seis van como ✗, o como PENDIENTE, que no deja `rc 0`. El README pasa a decir «pasa todo salvo EJ-N5.13 (6/19)». El código RN99980110 de EJ-N5.13 (de la 1221) es de la presidencia. Pendiente de corrida.
3. **P2 · Las corridas no son las del árbol que se publica.** Corrieron sobre `git archive id1-i5` (`1ccaf82`). En HEAD `dbde341`, EJ-N4.12 cambió `Ingreso.razor` y `EndpointsDeSesion.cs`, y el panel de ID-3 los compila (`ID-3.Tramos.Panel.csproj` L17). Fuera de eso, las diferencias de Mapas y EJ-N5.13 tocan `SALIDA`, README, pruebas y comentarios, no lo que se monta (lo verifiqué con `git diff`). Dirección: cada `SALIDA.md` declara el árbol (etiqueta + `sistema/` sin commit). Hay que volver a correr cuando la presidencia fije `id1-i5` (decisión 9). Pendiente de corrida.
4. **P2 · V-GIS: no se compara la geometría publicada.** PdC-5 compara códigos en la capa y en el mapa, y la línea sólo en la base. Una capa con el código bueno y la línea vieja o escrita a mano pasa los tres momentos. Dirección: en M2, comparar las coordenadas del GeoJSON con `ST_AsGeoJSON("Geometria")`. Pendiente de corrida.
5. **P2 · V-GIS: QGIS puede redibujar un tramo dado de baja.** Inferencia de los permisos, SIN VERIFICAR. `tramos_qgis` tiene UPDATE de «Geometria», «Codigo» y «RutaCodigo» sin filtro de baja (`geometria-y-permisos.sql` L13). QGIS lee la tabla entera («24 elementos»). Un dibujo posterior pisaría `AutorDeLaModificacion`, y se perdería «quién lo retiró» (HC-14). Dirección: declararlo en «Lo que ID-3 no muestra» y llevarlo a `CDE` 0.3. Una regla en `80-id3.sh` queda a criterio de la presidencia.
6. **P3 · `X-Tramos-Sin-Dibujo` no tiene tope** (`CapaController.cs`; viene de EJ-N9.I). Con 23 códigos ya desborda la página. Un proxy corta los encabezados grandes. Dirección: una línea en «Lo que ID-3 no muestra», o el recuento con los primeros N.
7. **P3 · Las horas de la `SALIDA.md` de ID-3.** El encabezado dice 01:45; su salida, 01:44:23. Además, las imágenes salen de la caché de la corrida anterior. Dirección: corregir la hora y decir «desde cero en volúmenes».
8. **P3 · La fijación de las imágenes es desigual.** En el `compose.yaml` y los Dockerfile de ID-3, PostGIS, el SDK, ASP.NET y Playwright van por etiqueta; QGIS y Node, por digest. El digest de todas queda en la `SALIDA.md`, así que G2 se cumple. Dirección: poner los digest del despacho, como hace PdC-5.
9. **P3 · Lo que se tocó fuera del encargo literal.** El rol 3 editó el README de EJ-N9.I (la línea de estado y «Qué no es») y una frase de `CDE` §2. Dirección: que la presidencia lo asiente; el aplicador apunta U-N9.4 a `sistema/` (decisión 4).
10. **P3 · G4, PROPUESTA.** La idea oculta es que el mapa es una vista de la base, no un dato propio. La tabla de los tres momentos de PdC-5 la deja ver; el README de ID-3, no. Dirección: en «Qué demuestra», una pregunta guía: «¿por qué no alcanza mirar el mapa una sola vez?», que remita a PdC-5.

## Para el aplicador

- Los hallazgos 1, 2, 3 y 4 piden corrida: van «pendiente de corrida».
- Los hallazgos 5 a 10 son de texto.
- El 2 y el 3 tocan el veredicto: no dejarlo «rc 0 / pasa todo» hasta correr de nuevo.

**Ausencias, con su búsqueda.** Que la escritura de `tramos_consulta` no se prueba: busqué con grep `tramos_consulta` en los dos `probar.sh`, y sólo aparece en SELECT. Que el resto del árbol no cambió: `git diff --name-only id1-i5 HEAD`, sin los `.md`.
