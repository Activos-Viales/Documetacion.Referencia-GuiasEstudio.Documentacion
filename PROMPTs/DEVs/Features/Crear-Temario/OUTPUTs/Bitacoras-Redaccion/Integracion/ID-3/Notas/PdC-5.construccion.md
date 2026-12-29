Método: constructor de PdC-5 (despacho 1159, rol 2; carta 019 §2.6 con §2.2), fase 1159
Fecha-hora: 2026-12-10T02:05-03:00
Quién: constructor de PdC-5

# PdC-5 · construcción

**Estado: construida y corrida desde cero, `rc final: 0`.** Está en `RG/Integracion/Pruebas-De-Concepto/PdC-5-Tramo-En-El-Mapa/`, con `README.md`, `SALIDA.md`, `compose.pdc5.yaml`, `pruebas/` (probar.sh, navegador.cjs, capa-a-mano.cjs y .geojson) y 4 capturas. Sin commit.

**Cómo corre.** Usa ID-3 por ruta: sus dos compose más un tercero propio, con `-p guias-pdc5` y los puertos 8092 y 8093, que fuerza aunque el archivo de variables traiga los de ID-3. Corrí sobre `git archive id1-i5` + `sistema/` de ID-3 + PdC-5, igual que ID-3. Las rutas del tercer compose parten de `sistema/` (Compose resuelve desde el primer -f). Verificado con `compose config`.

**La validación.** El tramo `RN99990050` nace en la prueba y no se siembra:
1. alta por la API;
2. dibujo del técnico con QGIS;
3. baja por la API.

En M1 (alta), M2 (dibujo) y M3 (baja) se miran el GeoJSON de `/api/capa` y las líneas de Leaflet. El navegador toca cada línea y lee el código del acuse. La capa de M2 trae el id que dio la base. Por SQL, tras la baja: `t`, `carga`, el dibujo intacto y una fecha posterior a la del dibujo. Resultado: 23 ✓ y 0 ✗.

**La falla provocada** es «una capa cargada a mano». Es el mismo panel de ID-3 (`panel-a-mano`), apuntado a un intermediario en Node sin paquetes. El intermediario deja pasar todo hacia la API salvo `GET /api/capa`, que contesta con un GeoJSON fijo. Da ROJO en M1 y en M3 y coincide en M2, y el rojo está en `SALIDA.md`.

**Hallazgo para el revisor y la presidencia: EJ-N5.13 contra `guias-pdc5` da 13 de 19.** Las 6 de `LaCuentaDeConsultaTests` fallan en su `OneTimeSetUp`, en `DarDeAltaAsync(…, "RN99980110", …)`, con «Ya existe un tramo con el código RN99980110». Ese código está en el conjunto de EJ-N4.20, que siembra ID-1; EJ-N5.13 lo supone libre (arma su base con EJ-N2.12). EJ-N5.13 no lo toqué. probar.sh cuenta esas seis aparte y comprueba que fallan por esa causa, con «6 6». Dirección propuesta: un código fuera del conjunto del caso en EJ-N5.13 (por ejemplo RN99980910), y después volver a correr (pendiente de corrida). Lo de I6 que miran (la capa sin la baja, la tabla con ella) PdC-5 lo comprueba aparte.

**Decisiones técnicas (se avisan):**
1. `probar.sh` levanta y baja todo, con un `trap` y `down -v --rmi local`, y se niega a empezar si `guias-pdc5` ya existe.
2. Hace `mkdir -p` de la carpeta de módulos del navegador: si la crea Docker queda de root, y el ensayo falló por eso.
3. Hubo un ensayo previo, en rojo por eso y por EJ-N5.13, y la corrida de `SALIDA.md` es la segunda.

**Cómputo.** Turno 1513, prioritario, 2/4, i9dev. Ensayo de 01:56 a 01:58 y corrida de 01:58 a 02:00. Cerrado como terminado.

**Apagado.** `docker ps --filter name=guias-id3 --filter name=guias-pdc5`: 0. Sin volúmenes, redes ni imágenes `guias-id3*` ni `guias-pdc5*`.
