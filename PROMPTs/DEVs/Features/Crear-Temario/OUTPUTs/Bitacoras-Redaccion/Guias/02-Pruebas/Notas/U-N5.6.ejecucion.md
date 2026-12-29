Método: ejecutor del capítulo (carta 019 §2.2; despacho 1149)
Fecha-hora: 2026-12-09T11:40-03:00
Quién: ejecutor de U-N5.6 (fase 1149)

# U-N5.6 · Ejecución

| Ejemplo | Estado | Dónde | SALIDA.md |
|---|---|---|---|
| EJ-N5.9 | AC, construido y corrido | `RG/Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/` | la misma carpeta (2026-12-09 14:27–14:29 UTC) |
| EJ-N5.6 | E, no se corre | `LD/…/60-Desarrollo/Test-Cases.md` y `Test-Plan.md`; última revisión que los toca `82b2fe1fdf1b`, HEAD `19fa5b9b4edd`, sin cambios locales; en origin/main | — |

**EJ-N5.9.** Parte de EJ-N4.11 (`aa7a889`, sin cambios) por ruta relativa: referencia su API y enlaza su `ApiConBase.cs`. No copia código. Trae `criterios.psv` (10 criterios de HC-2 y HC-5), `matriz.psv` (27 pruebas en 3 niveles), 4 casos nuevos (TC-203, TC-206, TC-207, TC-502) con `[Property]` Historia, Criterio y Caso, la herramienta que genera `Matriz-Criterio-Caso.md` e `Informe-De-Aceptacion.md` desde los `.trx`, `correr-aceptacion.sh`, `compose.yaml` con `.env.example` y `Definicion-De-Terminado.md`. Está en `Ejemplos.sln` y en `Ejemplos/README.md`.

**Resultado:** 52 + 17 + 28 + 4 en verde; HC-2 y HC-5 aceptadas. Fallas provocadas: A, sin los casos nuevos: todo verde y ninguna aceptada (HC-2.3, HC-2.5 y HC-5.2 parciales); B, sin las filas de HC-5.4: «sin caso»; C, sin la regla del rango: la API da 201 en el km 13 y HC-5.2 falla. Terminado: aceptadas y no terminadas. Faltan los puntos 1 (la demostración), 4 y 5 (fecha y autor: EJ-N4.11 no los tiene).

**Para la mesa de escritura.** La matriz encontró tres huecos reales en las pruebas de la cadena: el mensaje del formato, el «sin guardar nada» del 400 y las progresivas del rango. El formato del informe era A CONSTRUIR (TR §9) y queda construido. Lo usa T-N5.7.1. El filtro `--filter "Historia=HC-2"` no se corrió: SIN VERIFICAR.

**Turno.** 1230 (prioritario, i9dev, 2 CPU / 4 GB), activo al pedirlo (antes de las 11:25) y cerrado como terminado a las 11:29. Un solo compose, `guias-g2a-n59`, con `down -v`. Fueron cuatro `run`:
1. Falló el restore: NU1105, porque la variable de entorno `VERSION` del override es una propiedad de MSBuild. Se renombró a `VERSION_DEL_CODIGO`, y `BASE` a `IMAGEN_DE_LA_BASE`.
2. y 3. Dos diagnósticos del restore.
4. La corrida buena.

Digests: el SDK `sha256:212fe4cb…`; PostGIS `sha256:d15ce495…`.

**Falta propia.** Durante el diagnóstico corrí un `docker run --rm --entrypoint cat … sdk:10.0.403 /dev/null`. Lo lancé suelto, sin `correr-con-turno.sh` y sin etiquetas, aunque fue dentro de la ventana del turno 1230. No hacía nada y terminó en el acto, pero no debió lanzarse así.

**Al terminar:** ni contenedores ni volúmenes `guias-g2a-n59` (lo que queda con `guias-g2a-n58` es de U-N5.4). No quedó nada mío encendido.
