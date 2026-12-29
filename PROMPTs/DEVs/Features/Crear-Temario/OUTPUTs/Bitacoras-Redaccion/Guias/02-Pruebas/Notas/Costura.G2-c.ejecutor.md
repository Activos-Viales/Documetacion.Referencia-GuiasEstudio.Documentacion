Método: ejecutor de corridas (carta 039 §2.1; despacho 1328, G2-c: U-N5.6, U-N5.7 y U-N5.8)
Fecha-hora: 2026-12-09T21:2x

# G2-c · Ejecutor

| Pendiente | Estado |
| --- | --- |
| EJ-N5.9, H1: TC-201 | **Hecho.** Fila de la API en «parte: no mira lo consultado»; caso nuevo `TC201_…` en `AltaDeTramoCriteriosTests.cs`, que compara la consulta con el alta. Turno 1446, rc 0: 52 + 17 + 28 + 5, 102 resultados, HC-2 y HC-5 aceptadas. Al día `SALIDA.md` y `README.md`. En U-N5.6, nueva copia de matriz, `.cs`, salida e informe, con cuatro criterios a medias y cinco casos. |
| EJ-N5.9, H2: `VERSION_DEL_CODIGO` | **Hecho.** La variable está en `compose.yaml` y en `.env.example`, y corrí el compose publicado tal cual (con `-p guias-g2c-n59` y un override fuera de `RG/` que sólo pone etiquetas y límites). El informe dice «a9d26fc, con los cambios de la fase 1328 sin commit». Quité los SIN VERIFICAR de la versión y de la terminal. **La corrida contradijo el texto:** las órdenes de A y B fallan con `DirectoryNotFoundException`, rc 134, porque la herramienta no crea la carpeta de `--salida`. Puse `mkdir -p` en `README.md`, `SALIDA.md` y U-N5.6. |
| EJ-N5.9: fallas A, B y C y filtro `Historia=HC-2` con la matriz nueva | **BLOQUEO, turno 1481:** 20 min en cola, cancelado. Antes, en el 1446, C no sirvió: «invalid database» tras un DROP cortado a los 30 s, con la base en 0,5 CPU y el host en 24 a 28 de 24. En el 1469, la base no pasó el *healthcheck* a los 60 s: no corrió nada, aunque el turno cerró «terminado». `SALIDA.md` conserva A, B y C de la corrida anterior, rotuladas. El capítulo dice que HC-2.1 «parcial» en A está SIN VERIFICAR. |
| `Definicion-De-Terminado.md` con el texto literal del Plan (U-N5.6, H9) | **Hecho, sin corrida.** Texto literal de `Final-Plan-Trabajo.md`:L1555-L1566 (`fbc6653`), una frase sobre Domain en la fila 2 y «4 de TC-201…» en la 3. En U-N5.6, nueva copia y el párrafo de «palabras propias» corregido. |
| EJ-N5.14, paso 5 (U-N5.7, H10) | **Hecho.** Turno 1441. Build rc 0, prueba rc 1: `Application_SinInfrastructure` falla por una `const string` que nombra Infrastructure (falso positivo). En `SALIDA.md`, la orden, la fila y la salida; en `README.md`, «tres fallas». En U-N5.7, la orden y la salida, sin el SIN VERIFICAR, con dos remisiones y la fila del anexo corregidas. |
| EJ-N5.10, sin corrida (U-N5.7) | **Hecho.** El §5 de `Guion-De-Usabilidad.md`, `sesiones.psv` y `defectos.psv` iguales a los tres bloques del capítulo (`diff` vacío). Las salidas generadas no cambian, porque `Archivos.cs` saltea `#`. |
| EJ-N5.12, «En una rama» | **Hecho.** Lo corregí en `README.md`:61 y en `SALIDA.md` §2. |

**Para el revisor y la presidencia (de otro grupo; no lo toqué).**
1. G2-a sacó `Un_tramo_sin_codigo_no_tiene_ruta` de EJ-N5.7. EJ-N5.12 corre esas unitarias, así que su `SALIDA.md` («3 unitarias») y U-N5.8 (L182-L185, L379-L382, L394, L410 y L452, que la usan como falso verde real) quedan desfasados de `RG/`. Falta: correr de nuevo EJ-N5.12 cuando G2-a cierre y decidir en qué se apoya T-N5.8.2 (¿en `8c097dc`?).
2. EJ-N5.10 lee `matriz.psv` de EJ-N5.9; no le afecta: ningún defecto traza HC-2.1 (`Registro.cs`:61-80).

**Fuera de la lista, siguen SIN VERIFICAR con su motivo:** U-N5.8 L218 (filtro E2E) y L396 (GitHub). **Optativo, no hecho:** una falla provocada de TC-201.

**Al terminar.** Nada `guias-g2c` encendido. Borré lo que dejaron mis corridas en `RG/`: `bin/` y `obj/` de EJ-N4.11 y EJ-N5.9, `resultados/` y dos `core.*`.
