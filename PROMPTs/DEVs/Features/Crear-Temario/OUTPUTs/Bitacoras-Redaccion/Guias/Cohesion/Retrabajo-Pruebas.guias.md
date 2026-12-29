# Retrabajo de pruebas 1397 · EJ-N12.26 (G6-6, G6-5)

Carta 019 §1, §2.2, §5 a §8; carta 039 §2. Turno 1514, `prioritario`, i9dev, activo sin cola; cerrado `terminado`. Sin commit.

| # | Resultado | Cambios |
| --- | --- | --- |
| G6-6 | hecho. La aserción pasa de `cut.Markup` a `cut.Find("article").TextContent`: mira el texto del turno (y el borrador, si quedara), no los atributos; la hora visible es `HH:mm` y no puede dar «340». `sdk.sh` entero, rc 0: paso 3 `Passed La_redaccion_que_inventa_un_numero_no_queda_y_vuelve_la_respuesta_fija [110 ms]`, `[rc=0]`; paso 8 `Passed!  - Failed: 0, Passed: 18`; fallas 1 y 2, 1 de 18 cada una; paso 10 `[rc=0]` | `ReglasDeLaConsolaTests.cs` |
| G6-5 | hecho. Sección A reemplazada por la corrida de 07:51:14 a 07:52:18 UTC. Las citas «líneas 36 a 41» y «44 a 48» de `sdk.sh` coinciden con el archivo (`diff` vacío): quedan igual. Se ajustaron la fecha de A, la aclaración del «Dónde» (A ya tiene las cinco copias) y la fila A2 | `SALIDA.md` |
| Capítulo | hecho. U-N12.9: la línea de la prueba (L2600) y los bloques copiados de A3, A6 y A7 que cambiaron con la corrida (L604-606, L1405, L1425, L2699, L2721 y L2724: tiempos y `datetime`). Igual a `RG/` | `U-N12.9.md` |

Archivos cambiados en `RG/`: `Ejemplos/06-Capa-IA/EJ-N12.26-Consola-Panel/tests/EJ-N12.26.Consola.Tests/ReglasDeLaConsolaTests.cs` y `…/EJ-N12.26-Consola-Panel/SALIDA.md`. Capítulos: `06-Capa-IA/U-N12.9.md`.

**Lo que se descubrió (propuestas para la presidencia):**
- La compilación da ahora 2 avisos `NU1903`: `Microsoft.Extensions.Validation` 10.0.13, «known high severity vulnerability», GHSA-rqwp-67g9-2w53, en el proyecto de pruebas (dependencia transitiva: no está en `Directory.Packages.props`). A las 04:09 de hoy eran 0. U-N12.9 L32 dice «compilación sin avisos»: es prosa, no se tocó. Propuesta: fijar la versión corregida en la raíz, o aclararlo en L32.
- Aislamiento de la nueva aserción: no se corrió una falla provocada propia. Con el texto del turno, la prueba sólo encontraría «340» si la redacción quedara, cosa que la primera aserción ya ve.
- La fila G6-5 vieja (barrido 1328, L91) sigue «No hecha»: no se tocó.

`docker ps --filter name=guias-` al terminar (04:5x hora local): `guias-1397-bloques-pruebas-run-…` y `guias-1397-bloques-db-1`, de G2-5 (otro agente). El mío (`guias-1397-ej-n12-26`, con `--rm`) ya no está; no creé volúmenes, redes ni imágenes.
