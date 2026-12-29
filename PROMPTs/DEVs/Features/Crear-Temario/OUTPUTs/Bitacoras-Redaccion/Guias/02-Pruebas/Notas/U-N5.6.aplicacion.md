Método: aplicador del capítulo (carta 019 §2.5; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T13:2x-03:00
Quién: aplicación de U-N5.6 (fase 1149)

# U-N5.6 · Aplicación

**Caracteres (`wc -m`).** Antes: 3.639 / 37.594 / 10.742 / 15.074 / 29.721 (96.770). Después: apertura 3.772 · T-N5.6.1 40.336 · T-N5.6.2 10.748 · T-N5.6.3 16.377 · T-N5.6.4 30.632 · total 101.865 (+5,3 %). Nada quitado. Alarma (026, 13): T-N5.6.1 y T-N5.6.4 pasan de 30.000 (señaladas); T-N5.6.2 sigue bajo 11.000 (complementaria, sin código).

**Hallazgos.**
- H1, en parte: párrafo tras la matriz con la lectura de «puedo consultarlo» y la estricta. **Pendiente de corrida**: la fila TC-201 de la API a «parte: no mira lo consultado» y un caso nuevo en `AltaDeTramoCriteriosTests` que compare lo consultado con el alta. Cambian `matriz.psv`, el `.cs`, el informe y `SALIDA.md`, y el texto vuelve a copiarlos.
- H2, en parte: el texto dice que el compose no pasa `VERSION_DEL_CODIGO` (sale «sin dato») y da `docker compose run --rm -e VERSION_DEL_CODIGO=$(git rev-parse --short HEAD) pruebas` como SIN VERIFICAR. **Pendiente de corrida**: sumar la variable a `compose.yaml` y a `.env.example` (o la orden) y correr el compose publicado tal cual.
- H3: aplicado. Criterio de esta guía en el tercer bloque de la parte 2 de T-N5.6.1, remitido a T-N5.1.4.
- H4: no toca este capítulo (L43 ya separa caso y prueba). **Para la presidencia y la cohesión:** U-N5.1 tiene que llamar «prueba» al método.
- H5: aplicado. «Primero la corrida de T-N5.6.4» en el «Dónde»; A y B sin base; C dentro de `pruebas`, con la base; la terminal `run … bash` queda SIN VERIFICAR.
- H6: aplicado, con la pregunta sugerida.
- H7: aplicado (C1 sobre todo; C3 y C4 glosados).
- H8: aplicado. Traducción propia, con el original al lado. Las citas, verificadas otra vez con `curl` en scrumguides.org.
- H9, en parte: un párrafo tras la lista (el texto que manda es el del Plan; la lectura de la fila 2, como U-N5.2). **Para la presidencia, en `RG/`, sin corrida:** `Definicion-De-Terminado.md` con el texto literal del Plan; después, el texto vuelve a copiarlo.
- H10: aplicado. Tabla de las secciones y de «Notas», con su procedencia. Corrección al hallazgo: «Notas» no es propio, sale de `TCS` §7 (L500), y lo propio es lo que se le suma. Se dice por qué falta «casos manuales».
- H11: aplicado. Cita literal de `TCS` §4.4 (L170-L171, `82b2fe1`) en la parte 1 de T-N5.6.4.
- H12: aplicado en L23. Las fechas de NuGet quedan «consultadas el 2026-12-09»: salen de `Sonda-Versiones.md` y de U-N5.5, consultadas ese día.

**Rechazados:** ninguno.

**Investigación propia.** 0 búsquedas; 1 página (Scrum Guide, para volver a verificar). Leí `TCS` §4.4 y §7 en el clon (`82b2fe1`, sin cambios). Sin cómputo.
