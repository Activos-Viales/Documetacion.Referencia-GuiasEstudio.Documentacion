Método: mesa de revisión (carta 019 §2.4; despacho 1151; carta 026 §3) · 2026-12-09 · voces V-AGI (especialidad, no escribió), V-EDL, V-NOV · G4 como lectura crítica (PP-2)

# Capítulo 8 (G3-Pruebas) · Revisión

**Contrastado con.** EJ-N7.7, EJ-N7.9 y EJ-N5.9 (documentos y `SALIDA.md`); EJ-N7.10; la guía 2 (T-N5.1.4, U-N5.6, T-N5.7.1, plantillas); `FPT`; `MR`; `CDE`; `VIS`; `TR`; `PL` §4, §5.1, §7, §9 y §11.3; `PRF`.

**P0: ninguno.** Busqué en el capítulo (`grep -i`) IDEA, SAER, Knowledge, nombres de host, SigmaVial, códigos 201/400/422: sólo «TC-201». Las tablas de 8.1 y 8.4 coinciden fila por fila con el informe y la lista de terminado de EJ-N5.9; las citas del Plan, con `FPT` (L757-L759, L765, L1555-L1567). Los cuatro AC citados tienen `SALIDA.md`.

**G1** pasa con la forma de §11.3 (ancla, resumen, aplicación, remisión). **G2** falla en LD sin revisión (H6) y en el ejemplo de 8.3 sin línea de estado (H7).

## Hallazgos

**H1 · P1 · 8.4, «Dos controles…» frente a «HC-2 queda aceptada».** El capítulo dice que una prueba en verde «no demuestra nada hasta que se la vio fallar», y la guía 2 lo pide como criterio («Cada prueba que cubre todo se vio fallar alguna vez», U-N5.6:L408). Pero HC-2.3 y HC-2.5 se dan por demostradas con TC-203, TC-206 y TC-207, que no se vieron en rojo. *Dirección:* en la tabla de 8.1, «pasó; sin vista en rojo» en esas filas. En 8.4, una frase: por ese criterio, HC-2.3 y HC-2.5 quedan aceptadas por el informe, pero sin la falla vista. El rojo de las pruebas de `N5.9-Aceptacion` queda «pendiente de corrida» en EJ-N5.9, el ejemplo de la guía 2. *Alcance de lo buscado:* `SALIDA.md` de EJ-N5.9, entera, más el resumen de EJ-N4.11. No busqué el rojo de TC-201, 202, 204, 205 y 208 en las salidas de la cadena: la frase dice «en las salidas leídas».

**H2 · P2 · 8.3, Resumen, «con la lista de historias del período».** Contradice el campo 1 («en el compromiso») y la tarea 8 («criterio de cierre del compromiso»). El período va de un Encuentro a otro (U-N7.6:L53), y el compromiso dura cuatro períodos. *Dirección:* «con las historias del compromiso».

**H3 · P2 · Apertura, «Qué deja… el plan de pruebas de la porción», y 8.3, «Casi todos los campos».** La tabla cubre los campos 1, 2, 4 y 5, y nombra el 3 y el 9. El 6 (entorno), el 7 (defectos) y el 8 (métricas) no aparecen, y el lector no escribe ningún plan. *Dirección:* una línea para el 6 (SDK y `postgis/postgis:18-3.7`, del informe de EJ-N5.9), el 7 (tarea 8: «registrar en el gestor de incidencias los defectos», `FPT:L761-L762`; EJ-N5.10) y el 8 (la tarea 4, por T-N5.7.1). «Qué deja» pasa a «de dónde sale cada campo del plan». El plan lleno de B es de `B-Tradicional/` (1158).

**H4 · P2 · 8.3, fila «Usabilidad».** Resuelve la tensión (b) de la escritura. El Plan pacta el traslado: si un contraste no se sostiene, pasa al Bloque 1 «la prueba de usabilidad, que se reemplaza por una revisión guiada de las pantallas con el tutor de la entidad» (`FPT:L1950-L1953`). Coincide con R-2 de EJ-N7.10. *Dirección:* una línea en la fila: la excepción no es una exclusión del equipo, sino el traslado que pactan los dos tutores.

**H5 · P2 · 8.2, «cada criterio se demostró en la capa más adentro que podía responderlo».** Afirma más de lo que muestra la matriz. En HC-2.3, la unitaria de Domain es «parte: no mira el mensaje», y sólo la API cubre «todo». *Dirección:* decir lo que muestra la tabla: ningún criterio necesitó la pantalla. El caso «todo» más adentro estuvo en Domain (HC-2.4), en Application (HC-2.2 y HC-2.6) o en la API con la base (HC-2.1, HC-2.3 y HC-2.5).

**H6 · P2 · 8.1, Fuentes, «*Test Cases* de Lab-Documentos».** Va sin ruta, sin revisión y sin fecha (despacho; 026 §3, línea 5). *Medido:* `git log` en el clon de `LD/` da HEAD `19fa5b9` y `82b2fe1` como último commit sobre `Test-Cases.md` y `Test-Plan.md`; la guía 2 cita `82b2fe1`, consultadas el 2026-12-09. *Dirección:* la ruta `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/`, en `82b2fe1`, con la fecha. En 8.3, sumar *Test Plan* (EJ-N5.6, `TPL`; `TR` §3, fila 8).

**H7 · P3 · 8.3, línea de cabecera, «Ejemplos: ninguno propio».** El texto usa EJ-N7.8 y EJ-N7.10 como evidencia. *Dirección* (`PL` §5.1): «EJ-N7.8 (AC, ver T-N7.5.1) · EJ-N7.10 (AC, ver T-N7.7.2) · EJ-N5.6 (E, guía 2: ver T-N5.7.1)».

**H8 · P3 · 8.1, tabla, y 8.4, «casos nuevos de EJ-N5.9».** El mismo capítulo define el caso como un id que no cambia. TC-203, TC-206 y TC-207 ya tenían pruebas «parte» de la cadena: lo nuevo es la prueba que cubre todo. *Dirección:* «prueba nueva de EJ-N5.9».

**H9 · P3 · V-NOV · 8.2, fila t4, «Integración en proceso».** En 8.1, la misma prueba es «integración: API y PostGIS», y en EJ-N7.9, «contra la base». El novato lee dos cosas distintas. *Dirección:* «en proceso, contra la base en contenedor».

**H10 · P3 · V-NOV · 8.4, «la plantilla del caso de prueba… (U-N5.2)».** La pista manda a T-N5.6.1. *Dirección:* «la plantilla del caso de prueba ([T-N5.6.1], anexo) lo pide en «Vista en rojo», que enseña [U-N5.2]».

**H11 · P3 · G4, V-AGI (lectura, no veredicto) · 8.3 y 8.4, «demostración».** Es un par vecino: el punto 1 del terminado, por historia y ante un compañero (t6), frente al Encuentro 3, «compromiso demostrado y validado» ante los tutores (EJ-N7.10 §4; T-N7.6.5). El novato puede tomar uno por el otro. *Dirección:* una línea en 8.4 que los distinga, con enlace a [T-N7.6.5].

**H12 · P3 · Apertura, «Con C».** Remite a la tabla B ↔ C (T-N8.1.1, en U-N8.1; `TR-G5`:L153). La contraparte de pruebas en la guía 5 es el bloque de la guía 2 dentro de U-N8.4 (`ART` §5.2.1, columna C; `TR-G5`:L147). *Dirección:* sumar [U-N8.4] por id, `<!-- etapa 6 -->`, como contraste y sin puente (decisión 5).

## Largo (026 §3, líneas 12 y 13)

Antes: 16.559 caracteres (`wc -m`). Si se aplican H1, H3, H4, H6, H7, H11 y H12, se suman unos 1.100 (≈ 7 %). No se quita nada: H2, H5, H8 y H10 reemplazan frases. Con la decisión 8, las secciones quedan debajo de 11.000 por diseño.
