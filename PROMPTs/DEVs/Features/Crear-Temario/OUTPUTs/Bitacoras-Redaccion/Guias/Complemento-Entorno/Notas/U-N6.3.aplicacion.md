Método: aplicador del capítulo (carta 019 §2.5), fase 1143 · Fecha: 2026-12-09

# U-N6.3 · Aplicación

Aplicados los 12 hallazgos; ninguno rechazado. Anclas verificadas antes de aplicar: `RG/.gitattributes:L2-L3` (H1), `EJ-N6.6/SALIDA.md:L19, L130, L250` (H3), `PI/EJ-N1.1-SALIDA.md:L30` y `RG/Ejemplos/Ejemplos.sln` (H6). H4 y la fecha de Docker Hub de H2 y H3 se toman de la revisión, que las contrastó.

- **H1 (P1):** T-N6.3.2 §2 explica los dos niveles (`eol` fija; `* text=auto` guarda LF y entrega según cada máquina) con la cita de git-scm; comentario del bloque restituido según `RG/.gitattributes`; punto clave y fila «Bueno» acotados.
- **H2:** respuesta de §2: «la versión más específica que el publicador ofrece; nunca `latest`», con el grano de PostGIS (`18-3.7`, sin etiquetas más finas) y `SALIDA.md:L19`; lista de verificación ajustada. Por coherencia, T-N6.3.3: «Etiqueta sin parche» pasa a «Etiqueta flotante» y la fila «Bueno» a «versión completa (`sdk:10.0.403`)».
- **H3:** T-N6.3.4 cita el digest completo y la fecha de creación con sus líneas, y el `last_updated` de Docker Hub; SIN VERIFICAR queda sólo si la etiqueta apuntaba antes a otro digest.
- **H4:** «siete» → «nueve».
- **H5:** respuesta de T-N6.3.3 §2, lectura de EJ-N6.8 y punto clave con la regla de tres casos (digest, etiqueta con versión, flotante).
- **H6:** frase tras el `.gitattributes`: `*.sln` vale para `Ejemplos/Ejemplos.sln`; el `.slnx` del SDK 10 queda en `* text=auto`. **Pendiente de corrida** (presidencia, si la quiere): una regla propia para `.slnx`.
- **H7:** «criterio de esta guía» en C1 de T-N6.3.2 y T-N6.3.3 y en la fila de privilegios; «temario, pregunta P-10» quitado.
- **H8:** definición en el primer uso de runtime, glibc, DLL, CRLF (fila de T-N6.3.1, con enlace a T-N6.3.2), `sha256`/hash y `buildx`. El glosario no es archivo de este rol: los seis términos quedan para el glosario de la pieza (etapa 6).
- **H9:** «Fuentes del capítulo» pasa a comentario HTML para la etapa 6 (ya no es `####`; quedan 28 `####` = 4 × 7). Los enlaces a la guía 1 (`#t-n1-7-3` ×2, `#t-n1-1-2`) nombran ahora «la guía 1», como hace U-N6.2; resuelven al ensamblar el documento (etapa 6).
- **H10:** el anexo de T-N6.3.2 remite al `global.json` de la parte 4 y deja sólo la tabla de preguntas.
- **H11:** nueva pregunta identificadora de T-N6.3.3 (la de la dirección).
- **H12:** la frase de 10.0.400/10.0.500 queda anclada en la fila `latestPatch` y dicha como documentación, no corrida.

**Largo.** H1, H2, H3, H5, H6 y H8 suman texto; H10 resta. Total 39.956 (antes 37.545; trazado 25.500): lo marco para la presidencia, sin recortes fuera de los hallazgos.

## Caracteres finales (`wc -m`)

| Sección | Caracteres |
| --- | --- |
| Apertura U-N6.3 | 1.801 |
| T-N6.3.1 | 7.255 |
| T-N6.3.2 | 14.563 |
| T-N6.3.3 | 7.374 |
| T-N6.3.4 | 8.237 |
| Fuentes (comentario) | 726 |
| Total | 39.956 |
