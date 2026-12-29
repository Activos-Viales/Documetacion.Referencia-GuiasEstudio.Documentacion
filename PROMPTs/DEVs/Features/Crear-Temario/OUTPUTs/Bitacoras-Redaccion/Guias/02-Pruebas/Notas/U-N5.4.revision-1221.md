Método: mesa de revisión (carta 019 §2.4; despacho 1221, unidad 2 y P-3; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: revisión de EJ-N5.13 en T-N5.4.2 y de la variante corrida de T-N5.4.3 (fase 1221). Voces: revisor de pruebas/PostgreSQL que no escribió, V-EDL, V-NOV

# U-N5.4 · Revisión del bloque de EJ-N5.13 (fase 1221)

**Cotejado.** `QgisYLaAplicacionConvivenTests.cs` y `sin-las-reglas.sql` del texto contra `RG/` (diff: idénticos); `IntentarAsync` igual a `BaseDeLaPrueba.cs`; los extractos en rojo y en verde, iguales a `SALIDA.md` (L460-L484, L587-L593, L619-L620, L729-L732, L799-L834); «más estricto» lo sostiene el marco (`Caso-De-Estudio.md`:L310); el caso de uso frena el código repetido (`AltaDeTramoHandler.cs`:31-33 de EJ-N3.15); los permisos por columna (`geometria-y-permisos.sql`:12-19 de EJ-N9.4); la tarea 8 (`FPT:L749-L756`). `VIS`: sólo `RG/` y el Plan; ningún host. **Sin P0.** G1 y G2 pasan, salvo H-1 y H-9. G4 (PROPUESTA, PP-2: no aprueba ni rechaza): la pregunta (la de T-N5.4.1) no cambió; el bloque, de 17.802 caracteres, es el 35 % de una sección de 50.281 (carta 026, línea 13: ya señalada por la escritura).

**H-1 · P1 · L1007, columna «Sin las reglas (paso 3)».** Dice «la aplicación cambia la línea». `SALIDA.md`:L580 muestra la orden aceptada («1 filas (se deshace)») y la línea igual a la del técnico, `LINESTRING(-58.45 -34.5,-58.42 -34.55)`. *Dirección:* «la base acepta la orden (se deshace)».

**H-2 · P2 · L1091-L1097, L1207.** La segunda aserción no puede fallar: `IntentarAsync` deshace siempre (L1043), y en el rojo pasa. Además, la cuenta de la aplicación no tiene `UPDATE` sobre `Geometria` en ningún caso (EJ-N9.4), y el alta de EJ-N3.15 no manda geometría: la prueba demuestra «la cuenta de la aplicación no escribe la geometría», no «no pisa una corrección» (`FPT:L751`). *Dirección:* decirlo en L1207, y presentar esa aserción como lo que sí muestra: un intento aceptado no deja rastro. Eso es lo que T-N5.4.3 (L1308) da por «no observado»: presidencia. Optativo, **pendiente de corrida**: la aplicación cambia otra columna (`Superficie`) después de la corrección, y la línea sigue siendo la del técnico.

**H-3 · P2 · L1013-L1043; carta 026, líneas 1 y 3.** Las salidas pegadas (`→ 0`, `→ True`, «la base lo aceptó») salen de `LeerAsync`, `IntentarAsync` y `Linea`, todos de `BaseDeLaPrueba.cs`, que es un ayudante. Las dos líneas lo piden entero; va un extracto de 1.036 caracteres. *Dirección:* el archivo entero (5.369; +≈4.300), compensado con H-7 (≈−450). T-N5.4.2 pasaría de 50.281 a ≈54.100 (+7,6 %). Choca con «respeta el largo» del despacho, como avisó la escritura: decide la presidencia.

**H-4 · P2 · parte 5 (L1211-L1226); partes 1, 6 y 7 (L605, L1235, L1278).** Ninguna pregunta trabaja con EJ-N5.13 (Profile: «formativo»; carta 026, línea 10), y esas partes lo siguen llamando «la ficha». *Dirección:* una pregunta, por ejemplo: «Sin las reglas, la corrección del técnico quedó a nombre de `ana.carga`. ¿Qué cambió en la base, y qué prueba lo vio?». *Pista:* el último «Se lee así» de la parte 4. Y cambiar «ficha» por «EJ-N5.13». Excede el bloque: el aplicador, con la excepción, o la presidencia.

**H-5 · P3 · G4 · L1005; `sin-las-reglas.sql`:L1126.** La capa marca `Incompleto` con `Codigo IS NULL OR RutaCodigo IS NULL` (`capa-y-reglas.sql`:54 de EJ-N9.5). La prueba usa un tramo sin los dos datos, así que una capa con `AND` también pasaría. La falla, además, fija `false` a mano. *Dirección:* sumarlo a «Lo que este ejemplo no prueba». Optativo, **pendiente de corrida**: un tramo con código y sin ruta.

**H-6 · P3 · L1150.** «Nueve pasos de inicio»: `SALIDA.md`:L62-L68 muestra siete (`10_postgis` y del 20 al 70). *Dirección:* «siete». El comentario de `compose.yaml` dice lo mismo: presidencia.

**H-7 · P3 · L1176.** La primera corrida en rojo es historia del ejemplo (carta 026, línea 8), y no está registrada: `SALIDA.md`:L31 sólo la cuenta. *Dirección:* dejar la lección («un rojo por otro motivo no cuenta») sin el episodio, o decir «la salida lo cuenta, sin su registro».

**H-8 · P3 · V-NOV.** L1209: «que la cuenta no pueda leer las cuentas de la aplicación» es ambiguo (¿las contraseñas? ¿los roles?). L997: falta «de su `SALIDA.md`» después de «paso 6». En el bloque, `LINESTRING`, `ST_GeomFromText` y EPSG:4326 no tienen glosa ni remisión. *Dirección:* aclarar la frase de L1209, completar L997, y una línea con la remisión por id a la sección de Mapas que define esos términos, marcada para la etapa 6.

**H-9 · P3 · L597.** «EJ-N5.13 (AC, complementario, con `SALIDA.md`)», mientras EJ-N5.8 dice «AC, construido» (L24) y EJ-N3.15 también (L597). *Dirección:* «AC, construido, complementario, con `SALIDA.md`».

**H-10 · P3 · T-N5.4.3, L1690-L1698.** El texto le enseña al novato a montar `/var/run/docker.sock` sin decirle lo que eso le da al contenedor. docs.docker.com/engine/security/ (abierta hoy) dice: «only trusted users should be allowed to control your Docker daemon» y «This daemon requires `root` privileges unless you opt-in to Rootless mode». *Dirección:* una línea: quien recibe el socket manda sobre el Docker de la computadora; sólo con imágenes de confianza. La cita de Ryuk (L1725) se reconfirmó hoy en .../api/resource_reaper/.

**H-11 · P3 · `RG/…/EJ-N5.13…/SALIDA.md` (presidencia).** Dos órdenes no van como las correría el lector. L60 usa `docker logs guias-g2b-bloques-db-1`, con el nombre de proyecto de la corrida: va `docker compose --env-file … logs db`. L838 trae la consulta elidida (`'SELECT … FROM "Tramos" …'`): va entera.

**Fuera del bloque (presidencia).** H-2 (la parte de T-N5.4.3), H-3, H-4, y la parte de `RG/` de H-6 y H-11. Ninguna corrida nueva es obligatoria: H-2 y H-5 son optativas.
