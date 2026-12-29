# Retrabajo del motor · corridas en BLOQUEO (2026-12-10, 01:04 a 01:26)

Carta 019 §2.2, §7 y §8; carta 039 §2. Todo con turno `prioritario` en i9dev; ningún turno quedó en cola. El motor tardó 60-90 s en crear cada contenedor (E/S alta), pero no se trabó. Sin commit.

| # | Turno | Resultado | Cambios |
| --- | --- | --- | --- |
| G2-2 | 1495 | Paso 1: 52/17/28/5, HC-2 y HC-5 aceptadas, informe con `d8f1763`. A: 28→23, **se suma HC-2.1 parcial** (confirma lo deducido). B y C, igual que antes. `--filter "Historia=HC-2"`: 4 de 4 (sin TC-502) | `Informe-De-Aceptacion.md`, `SALIDA.md` (sin SIN VERIFICAR); U-N5.6 L778, informe, falla A y L1217 |
| G2-3 | 1500 | La consulta entera: 19/19 en verde y la misma tabla | EJ-N5.13 `SALIDA.md` L838 y «Qué se corrió» |
| G2-4 | 1503 | `up` en `Healthy` (rc 0); 5/10 en rojo, las de 7c; base 1/1/`O` | EJ-N5.8 `SALIDA.md`, paso 11 |
| G6-1 | 1505 | La orden del capítulo y los 4 `curl` desde el host: las 4 respuestas, iguales | EJ-N12.20 `SALIDA.md` paso 2; U-N12.1 L147 (sale «así no se corrió» y el comentario) |
| G6-3 | 1508 | o1 sin tramo: se rechazan las dos llamadas («no escribe» y «No hay un tramo…»); o2 con tramo: pedido de escritura, aprobado y guardado | EJ-N12.22 `SALIDA.md` paso 5; U-N12.5 L1924 (lo de «No pude armar» queda SIN VERIFICAR con modelo) |
| G6-4 | 1498 y 1501 | Arreglo `foco.patch` aplicado. `sdk.sh` sin cambios: compila, 18/18 en el paso 8. En el navegador, a 1280, 768 y 390: después de «Detener» y de una sugerencia, el campo; si la conversación vence, el título; 0 fallas. Variante por `@ref`: `body` y `JSException` → **el `@ref` no se anula** | `ConsolaConversacional.razor` en `RG/` y la copia del capítulo; U-N12.9: bloque 2, medición, tres filas, pregunta 4 y punto clave; `SALIDA.md`, README y `capturas/navegador-foco*` |
| MAP-1 | 1494 | Los dos `CHECK` entran; RN99990050/RH0001 y el código de 7 dígitos, `23514`; el incompleto y el alta de la app, 00000; ROLLBACK, 0 reglas | EJ-N9.5 `SALIDA.md` paso 3b; U-N9.3 L1636 y L1932 |
| MAP-2 | 1496 y 1497 | .NET: la capa invertida. Node, `--network none`: 6/7 («longitud fuera de la provincia»), `cmp` rc 0 | EJ-N9.6 `SALIDA.md` apartado 5; U-N9.4 L1084 |

Ninguna fila pedía algo fuera de las imágenes de la carta 039. Las ocho quedaron marcadas en `Corridas-Pendientes.md`.

**Lo que se descubrió (propuestas para la presidencia):**
- EJ-N12.26: en el paso 3 de `sdk.sh` falló `La_redaccion_que_inventa_un_numero…` porque `Does.Not.Contain("340")` encontró «340» en la hora de la tarjeta (`…46.9340972`). En el paso 8 pasó. La prueba depende del reloj: conviene mirar sólo el texto. Está en `SALIDA.md`.
- G6-5 no estaba en el encargo: `sdk.sh` corrió tal como quedó, con rc 0. Sirve para reemplazar la sección A, pero no se tocó.
- El turno 1505 figura `cancelado`: el guion cortó el `docker run` con una señal después del `docker stop`. La corrida terminó completa.

`docker ps --filter name=guias-` al terminar (01:3x): `guias-id1-i5b-db-1`, de ID-1, que otra sesión levantó al cierre. No queda ninguno de los míos (`guias-rm-*`, `guias-ej-n9-5-pg`), ni volúmenes `guias-rm*`, y el puerto 127.0.0.1:8080 está libre.
