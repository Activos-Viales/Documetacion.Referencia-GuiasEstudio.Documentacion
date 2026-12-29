Método: mesa de revisión (carta 019 §2.4; despacho 1148; carta 026 §3), fase 1148 · Fecha: 2026-12-09 · Voces: revisor V-OPS que no escribió, V-EDL, V-NOV

# U-N6.5 (con H-2) · Revisión

**Contrastado con:** `TR` §1-§3, §8, §9; `ART:L1309-L1332`; `MR:L181` (PdC-1); `CDE:L155-L158` (HC-9); `PA:L133`, `L205`, `L228`, `L239`, `L392`, `L466`, `PC:L328`, `L345`, `FPT:L779-L801`; `SALIDA.md` de ID-1 y de EJ-N6.12, `restaurar.sh`, `README.md`; `TSD/compose.yaml@19fa5b9`; `VIS` (LD público). Los 9 archivos transcritos coinciden con `RG/` (`diff`). Abiertas hoy, citas coincidentes: *How Compose works*, *startup-order*, docker-library `postgres`, *Dockerfile reference*. `wc -m`: apertura 7.553 · .1 34.237 · .2 20.451 · .3 17.910 · .4 20.500 · H-2 2.633.

**Sin P0:** ninguna fuente privada; cada salida pegada está en un `SALIDA.md` (incluida la corrida A-D de T-N6.5.4); EJ-N6.9 se declara no corrido. El ensayo de E4 entre pares está como pregunta de la parte 5 (L1204).

## Hallazgos

**H1 · P2 · 026 l. 11 · L537-L544, L589, L10.** La tabla de horas y el «t=…s» salen de un bucle de `curl` cada 0,5 s y de `docker inspect` del historial del chequeo; ninguna de las dos órdenes está en el texto ni en `SALIDA.md` (`$ curl ...`, `$ docker inspect ...`). «Qué deja» pide reproducir el paso 3. **Dirección:** la presidencia recupera las dos órdenes del guion del ejecutor y las pone en `SALIDA.md` §6; el texto las copia. Si no están, pendiente de corrida.

**H2 · P2 · 026 l. 11; M5 · L655.** «La salida también prueba… borrar en `Tramos` da `permission denied`»: no es salida de `probar.sh`, y `SALIDA.md` paso 5 la muestra sin orden («-- la cuenta de la API no borra:»). **Dirección:** orden en `SALIDA.md` (con la clave por variable, nunca su valor) y en el texto; si no, quitar la frase.

**H3 · P2 · 026 l. 11 · L835-L840, L892-L899.** Pasos 4 y 8 de T-N6.5.3: el texto dice «después de esperar a que la API conteste», pero el bloque no trae la espera que `restaurar.sh` sí corre (`esperar_api`). Igual que U-N6.4, H3. **Dirección:** la línea `for i in $(seq 1 30); do curl -s -o /dev/null http://127.0.0.1:8080/capas && break; sleep 1; done` antes de cada consulta.

**H4 · P2 · 026 l. 10; G3 · L665-L666, L473.** La pregunta de los 90 s no se responde con lo que señala la pista: el texto no dice que los fallos durante `start_period` no cuentan («Probe failure during that period will not be counted towards the maximum number of retries», *Dockerfile reference*). Qué hace Compose con la API si la base queda `unhealthy` no se corrió. **Dirección:** sumar la cita al primer bloque; la segunda mitad, SIN VERIFICAR o pendiente de corrida.

**H5 · P2 · G2 · L357, L359, L364.** En `THIRD-PARTY-NOTICES.md`, la licencia MIT de docker-postgis «con la API de GitHub», la etiqueta `org.opencontainers.image.source` y `POSTGIS_VERSION=3.7.0+dfsg-2.pgdg13+1` no están en ninguna `SALIDA.md`, y L364 dice que «las licencias se leyeron… en el paso 5b». Tampoco está la salida de `\dp` que sostiene «`arw`… y `r`» (L797; sólo la tabla §2 de EJ-N6.12). **Dirección:** capturar las tres en el 5b (pendiente de corrida) y decir de dónde sale cada fila.

**H6 · P2 · L352-L361.** La tabla dice listar «los componentes de terceros que el sistema… usa al correr», pero la imagen de la API entrega los paquetes NuGet de EJ-N3.16 (EF Core 10.0.12, `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3 y sus transitivos; `Directory.Packages.props`), sin fila ni en ID-1 ni en EJ-N6.3. Licencias: SIN VERIFICAR. **Dirección:** filas con versión y licencia leídas del paquete (pendiente de corrida), o acotar la frase de alcance y decir dónde se listan.

**H7 · P2 · L1123, L1132, L1262.** «"Si algo falla" trae el texto que se ve, copiado de las corridas»: sólo la fila 1 es texto de una corrida. La fila del puerto ocupado describe un error que nunca se provocó. **Dirección:** decir que sólo la fila 1 es literal, o provocar el puerto ocupado y copiar su mensaje (pendiente de corrida).

**H8 · P2 · G2 · L46, L372-L383.** EJ-N6.9 (E\*) sigue sin `SALIDA.md`: la casilla G2 queda abierta. El texto no le atribuye salida. **Dirección:** lo decide la presidencia con U-N6.4, H1.

**H9 · P3 · L1022 frente a L994 y L1237.** `INSTALACION.md` dice «no es… el manual técnico», y la sección, «es una parte del manual técnico» (`FPT:L779`). **Dirección:** en `INSTALACION.md` (es de `RG/`: presidencia), «es la parte de instalación del manual técnico; el resto del manual explica cómo está hecho».

**H10 · P3 · L193-L194.** El comentario de `20-cuentas.sh` dice «del archivo .env», y la sección enseña que la copia no es un `.env` dentro del clon (L80). **Dirección:** «del archivo de variables que se pasa con `--env-file`» (en `RG/` y en el texto).

**H11 · P3 · G4 (lectura crítica, umbral PROPUESTA, PP-2; no aprueba ni rechaza) · L481, L487.** Con el concepto oculto, la 4.ª pregunta de T-N6.5.2 contiene el término («Cuando `up --wait` termina…»), y la 3.ª da la mitad de la respuesta (`-h 127.0.0.1`). **Dirección:** «¿Qué garantiza la orden de instalación cuando devuelve la terminal…?» y «¿Por qué el chequeo no pregunta por el camino que usan `psql` y `pg_isready` por omisión?».

**H12 · P3 · G2; `PL` §7 (calificativos) · L62, L74.** La equivalencia con Spring Boot es una afirmación de hecho, no un ejemplo ILUSTRATIVO; «montar la carpeta taparía `10_postgis.sh`» no tiene ni cita ni corrida; y a «in sorted name order» le falta «as defined by the current locale». **Dirección:** SIN VERIFICAR, o citar la documentación de Spring Boot; anclar el segundo a `SALIDA.md` §4 como criterio; completar la cita.

**Largo (026, l. 12 y 13):** H1 a H7 suman ≈ 1.800 caracteres, casi todos en T-N6.5.1 y T-N6.5.2. T-N6.5.1, en 34.237, pasa de 30.000 por M4 y por las líneas 1 y 3 (seis archivos enteros, cuatro definiciones): se señala a la presidencia, como pide la línea 13. La historia de las corridas (L567, L589, L846) va a notas por la línea 8, salvo las ventanas de 14, 5 y 3 s, que enseñan.
