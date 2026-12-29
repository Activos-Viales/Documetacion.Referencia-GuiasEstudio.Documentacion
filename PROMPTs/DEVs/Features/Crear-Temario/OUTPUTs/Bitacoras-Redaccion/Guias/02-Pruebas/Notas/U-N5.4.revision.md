Método: mesa de revisión del capítulo (carta 019 §2.4; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T13:xx-03:00
Quién: revisión de U-N5.4 (fase 1149). Voces: revisor de pruebas y PostgreSQL que no escribió, V-EDL, V-NOV

# U-N5.4 · Revisión

**Qué se contrastó.** Los 33 bloques de código y salida, cotejados por script línea a línea contra `RG/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/` (archivos y `SALIDA.md`): ninguna línea sin respaldo; `.env.example` y `.gitignore`, idénticos. Sólo el árbol de carpetas (L40) no sale de un archivo. Las citas del Plan (`PC:L236-L237`, `PA:L131`, `L239`, `L262`, `FPT:L616`, `L752-L756`) y de `PAN` (§5.1, §5.3, en `82b2fe1`), abiertas y textuales. Las tablas de las fallas, contra los pasos 5, 7c y 8. Las fechas de NuGet, por su API (las 5 de «Fuentes» coinciden, y 4.17.0 es la última). Las páginas de Testcontainers, abiertas: `postgres:15.1`, sin «postgis», y `testcontainers/ryuk:0.14.0` con la cita de Ryuk. `VIS`: `PAN` es público. Sin secretos ni hosts. **Ningún P0.**

**G1:** conforme. Apertura con «De qué va», temas enlazados, cabeceras, siete partes, «sin pregunta propia» bien remitida, un «qué no es» por bloque y siete filas. Los mermaid no se renderizaron: válidos a la lectura. **G2:** conforme salvo los hallazgos 1, 5 y 8.

**G4, lectura crítica (umbral PROPUESTA, PP-2; ni aprueba ni rechaza):** la pregunta 1 de T-N5.4.1 y la 2 de T-N5.4.2 y de T-N5.4.3 llevan al concepto. La 2 de T-N5.4.1 lleva a la respuesta contraria (hallazgo 2).

**Largo (026 §3, 13):** la alarma se justifica con M4 y con 026 §3, 1 y 3, y no se propone ningún recorte. T-N5.4.1 tiene 2 bloques y 3 términos de apoyo: se señala por las cinco definiciones.

## Hallazgos

1. **P1 · L484-L503, L1096 · «(se deshace)» lo escribe la prueba, no la base.** El texto es fijo en `La_base_rechaza_con_42501` (L413) y se imprime antes del intento de `RollbackAsync`. Pegado en la salida, el lector lo toma como observado, mientras L1096 dice que el descarte está SIN VERIFICAR. Dirección: una frase después del extracto de la falla 1 que lo diga. En L1096, citar la API de Npgsql: «Disposes the transaction, rolling it back if it is still pending.» (https://www.npgsql.org/doc/api/Npgsql.NpgsqlTransaction.html, sin versión en la página), y conservar «no se observó en la corrida». La frase del `try`/`finally` va a las notas (026 §3, 8). **Para la presidencia:** cambiar el código es pendiente de corrida, y `SALIDA.md` (paso 7c, «todo se deshace») afirma lo mismo.
2. **P2 · L105 · G4: «identidad» nombra a la persona en el resto del capítulo.** Está en el nombre de la prueba de L648 y en «el autor que queda es el de la identidad» (L617). V-NOV responde «la de la sesión», que es justo el «qué no es». Dirección: «¿Con qué usuario de PostgreSQL tiene que conectarse esa prueba para que lo que mide sea lo que vive la API?».
3. **P2 · L648, L650 · la tabla criterio → prueba.** (a) La fila HC-8, 1 dice «el autor de la cuenta», y en el capítulo «cuenta» es la de la base. HC-8 dice «su nombre de cuenta» (`Caso-De-Estudio.md` L148): conviene «el nombre de usuario de la persona (`ana.carga`)». (b) La prueba del límite figura como evidencia de HC-8, 2, pero afirma lo contrario: la base acepta cualquier autor. Si U-N5.6 o U-N5.8 copian la tabla, la cuentan como cobertura. Dirección: en «Qué afirma», «documenta el límite; no verifica el criterio, que cubre EJ-N3.15».
4. **P2 · L1323-L1373 · una base que no llega a estar lista, sin la orden para seguir (026 §3, 11).** La espera de `start_period: 60s` más `retries: 5` cada 10 s da una ventana de unos 110 s (cuenta propia, SIN VERIFICAR contra la documentación de Compose). Con una CPU la base tardó 107 s, y con media CPU falló dos veces. Un lector con una computadora lenta va a ver ese error. Dirección: las órdenes de `SALIDA.md` (`logs db`, `down -v`, `up -d --wait db`) y una línea que remita a T-N6.5.2 para ampliar `start_period`.
5. **P3 · L1462 · la orden `--filter "Category=Testcontainers"` no se corrió.** Que una prueba `[Explicit]` corra con ese filtro depende del adaptador. Además, el servicio `pruebas` no tiene acceso a Docker. Dirección: SIN VERIFICAR, con una cláusula que diga que ahí no corre.
6. **P3 · L1111 · «En C1 no hay diferencia.»** Sale, por 026 §3, 7.
7. **P3 · L117, L631, L1104 · E1.** Las cabeceras siguen a `ART` (E2, E4; E3), pero la fila E1 de cada tabla dice que el tema aplica. HC-8 es «E1, E2» (`Caso-De-Estudio.md` L147). Dirección: decide la presidencia, que puede sumar E1 como errata de `ART` o dejar la fila como «soporte de HC-8, no escenario propio».
8. **P3 · L24, L1550 · EF Core 10.0.12 no tiene fuente ni fecha.** Hay que sumar [`Microsoft.EntityFrameworkCore` 10.0.12](https://www.nuget.org/packages/Microsoft.EntityFrameworkCore/10.0.12), publicada el 2026-09-08 (API de NuGet, consultada el 2026-12-09).
9. **P3 · L70 · lo de la bitácora en el texto.** «(con `-p`)» sobra, y alcanza con decir que las salidas llevan el nombre del proyecto de la corrida (despacho: nada de la bitácora en `RG/`). En L1323, el archivo con el límite de CPU sí se queda, porque explica la salida.
10. **P3 · para la presidencia, `RG/` · el comentario de `compose.yaml`** dice «mismas cuentas … que ID-1», pero `20-cuentas.sh` suma los roles y la membresía (L1231-L1234 lo dice bien). El capítulo copia ese comentario: se corrige junto con el archivo, en la corrida pendiente.

**Para la presidencia:** los hallazgos 1 y 10 (código y `SALIDA.md` de EJ-N5.8) y el 7 (errata de `ART`).
