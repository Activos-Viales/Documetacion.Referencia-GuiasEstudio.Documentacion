Método: ejecutor de corridas (carta 019 §2.2; carta 039 §2.1), fase 1390
Fecha-hora: 2026-12-10T01:58-03:00
Quién: ejecutor del retrabajo del motor

# Retrabajo del motor · ejecución

Todos los turnos son prioritarios 2/4 en i9dev y están cerrados. Sin commit.

| # | Corrida | Turno | Resultado |
| --- | --- | --- | --- |
| 1 | I5 desde cero (A: probar y después aceptación; B: base nueva y aceptación primero) | 1492, 1510 | **Hecho.** build rc 0; primer `up --wait` rc 1 (la base unhealthy: initdb tardó 4 min con el equipo cargado), segundo rc 0. `probar.sh` rc 0, «96 bien, 0 mal». Aceptación rc 1: HC-2 a HC-6 aceptadas. **P1:** `HC9_las_rutas_…` hace `JsonDocument.Parse` del cuerpo del 201, que viene vacío (`CreatedAtAction(…, null)`, el id va en `Location`); falla HC-9.2 y HC-1.1. **P2:** `probar.sh` y la aceptación no pueden compartir la base en ningún orden (A: `HC9_el_conjunto` rojo; B: probar «94 bien, 2 mal»). Corregí README «Cómo se comprueba» (`down -v`/`up` entre las dos), SALIDA-I5 e INSTALACION |
| 2 | PdC-1 y su falla R2 | 1512 | **Hecho.** `desde-cero.sh` rc 0: clon limpio, imágenes 01:48:28, volúmenes 01:48:31, 5 migraciones, «96 bien, 0 mal»; `DesdeCero` 3/5 (P1 y P2). **P2b:** `integracion.sh` sale con 0 con rojas (`\|\| true`). R2: volumen cargado por `up` sin pruebas → `DesdeCero` verde en lo de la base; `desde-cero.sh` → «ALTO: hay un volumen previo», rc 3. Override `start_period: 600s`, declarado. SALIDA.md nueva y README |
| 3 | PdC-4 sobre EJ-N4.20 (`id1-i2`) + control | 1493 | **Hecho.** rc 0, «Todos los pasos dieron lo esperado.» (6 pasos). Control B: el filtro anterior queda verde con `Utiles` (no ve el paso 5). SALIDA.md reescrita, README sin SIN VERIFICAR; ID-1 README (I1 e I2) al día |
| 4 | EJ-N4.12, ingreso con la API detenida | 1499 | **Hecho.** rc 0. Paso 16: `302 Location: /ingreso?estado=sin-api…` y el aviso; paso 17 (sin el catch): «HTTP/1.1 500». SALIDA (pasos 15-17) y README. U-N4.5 no copiaba el archivo: sumé, antes de EJ-N4.8, sólo el bloque del ingreso (L19-46) y su salida. PdC-2 README: una frase (no se volvió a correr) |
| 5 | `id1-i1` desde clon limpio | 1511 | **Hecho.** `fd95a76`, 0 cambios; build rc 0; `up` rc 1 por la misma espera, segundo `up` rc 0; `probar.sh` completo (capas 200, panel 200, PostGIS 3.7.0, «permission denied for schema public»). Mi guion salió por un `exit` dentro de `eval` tras `probar.sh`: bajé, borré imágenes y clon y cerré el turno a mano. Borré también `tramos-*:1328-i1` |
| 6 | Control positivo de `leyo-a-b.sh` | sin cómputo | **Hecho.** Sin plantar: 0, rc 0; plantada una lectura por ruta relativa: «en total: 1», rc 1; la misma por ruta absoluta tapada: 0; sin el archivo: 0. PdC-6 SALIDA §4 y README; Comparacion.md no decía «sin control positivo»: sumé la cita. Copia borrada |
| 7 | `dotnet test` de `git archive id2c-i2` | 1504 | **Hecho.** rc 0: 26 + 34 + 10 + 48 = **118 en verde**, contra PostGIS. SALIDA-I2 §7 «Corrida propia» y §4; README de C: medida |

**Para la presidencia**
- `id1-i5` no se mueve: la aceptación no pasa (P1). Arreglo propuesto: leer el id de `Location` y correr cada cosa sobre su base. Sin eso, HC-9 sigue roja.
- U-N4.5 (L26 y L99) cita `aa7a889`: actualizar al commit.
- El árbol tiene cambios de otras sesiones (EJ-N12, EJ-N14, ID-3, PdC-5): no son míos.
- Guiones y registros: `scratchpad/r1390/`.

**Encendido:** 01:58 `docker ps -a --filter name=guias-` → 0 contenedores; `docker volume ls --filter name=guias-` → 0.
