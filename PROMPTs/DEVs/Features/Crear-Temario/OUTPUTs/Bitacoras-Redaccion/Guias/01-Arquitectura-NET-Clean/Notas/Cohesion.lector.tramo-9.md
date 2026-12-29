Lector 1163, guía 1, tramo 9 de 12 (U-N3.5, U-N3.6, U-N3.7, U-N4.2) · 2026-12-10

| # | Tipo | `archivo:L` | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | PEND vigente | U-N3.7:L4, L10, L72-L86, L94; U-N3.5:L32, L114, L587, L770 | «EJ-N3.7 es Ext pendiente»; EJ-N3.13 «la misma solución `RestApiJwt`» | Decisión 1214 (P-7): si no se publica, sale. Lab-Documentos público (`main`, 10/12, 2.491 rutas): 0 con `RestApiJwt` o `RestAPI`. EJ-N3.13 no figura en la lista, pero tiene la misma fuente. A LA PRESIDENCIA: sacarlos y rehacer «Dónde cae EJ-N3.7», «Qué deja» y la 3.ª pregunta guía de U-N3.7 |
| 2 | VOC · PEND 1147 H1 | U-N4.2:L856; U-N4.3:L1677-L1678 | «la excepción del dominio lleva el campo… en `errors`» frente a `Extensions["dato"]` de EJ-N4.11 y EJ-N4.20 | `Costura.G9.revision.md:L33`: «unificarlo antes de la cohesión»; no se hizo. La dueña es T-N4.2.3. Unificar es una corrida (`Corridas-Pendientes`). Mientras tanto, una línea en T-N4.2.3 que nombre la otra forma |
| 3 | NE (hilo) | U-N4.2:L402, L786 | «La API todavía no pide identidad» | Se lee después de U-N3.3 a U-N3.6. Los capítulos nunca nombran las dos cadenas: «subcadena de identidad» aparece sólo en U-N3.6:L10, L86 y L680. Línea en L22: EJ-N4.19 sigue la cadena sin identidad, la identidad vive en EJ-N3.9 → EJ-N3.15 y llega al panel en U-N4.5 |
| 4 | NE (hilo) | U-N4.2:L487; U-N3.3:L668 | `@rendermode InteractiveServer` llama a la API desde un evento. U-N3.3: con la cookie, sólo «desde páginas sin `@rendermode`» | Decir qué cambia cuando entra la identidad. Medirlo va a `Corridas-Pendientes` |
| 5 | VOC | U-N4.2:L22 | «EJ-N4.19 (que es EJ-N3.16, …)» | Son dos: EJ-N4.19 copia Panel y Contracts de EJ-N3.16 (U-N4.1:L100). «copia de EJ-N4.19, el cascarón, que parte de EJ-N3.16» |
| 6 | PEND vigente (1236, G9) | U-N3.5:L240 y L243 | «la `CLAVE_BASE` es la misma de arriba», y L243 vuelve a correr `CLAVE_BASE=$(openssl rand …)` | Primero el bloque de los contenedores. Quitar L243 o anotar que repetirla cambia la clave |
| 7 | NE (hilo) | U-N3.6:L182, L468-L477 | «en desarrollo, de la variable de entorno ConnectionStrings__Tramos»; `Password=guias` | Tras U-N3.5 (Secret Manager). EJ-N3.15 copia EJ-N3.11, no EJ-N3.14: decirlo en L21 |
| 8 | REM | U-N3.6:L88 | `[T-N13.8.3](#t-n13-8-3)` | `grep -rn 'id="t-n13-8-3"'` en `BR/Guias/` y en el marco da 0: la parte 2 de la guía 7 no está escrita (despacho §1). Sin enlace y «A CONSTRUIR», o esperar su pasada |
| 9 | PAR | U-N3.6 T-N3.6.1; U-N4.2 T-N4.2.2; U-N3.5 T-N3.5.2 | 51.231, 35.396 y 31.278 caracteres (más de 30.000) | Primero T-N3.6.1: las salidas de las fallas 1 y 2 (L553-L676) pueden recortarse y remitir a `SALIDA.md` pasos 7 y 8. En U-N4.2, el CSS (L691-L719) puede remitir a su ruta en `RG/` |
| 10 | V1 (falso positivo) | U-N3.6:L203 | «(el cuerpo JSON del POST)» | «del PO» sin mayúsculas coincide con «del POST» (3 capítulos de `BR/Guias/`). Verificador: `\bdel PO\b` |
| 11 | NE | U-N3.7:L91; U-N4.2:L687, L823 | Pista que remite a U-N3.7 misma; «Display validation messages» falta en las fuentes | Quitar; sumarla |

**PEND hechos** (texto y `Costura.G9.revision.md:L17-L23`): U-N3.5 H1 (L712, 7.1b) y H7 (L258); U-N3.6 H1 (L795) y H3 (L633, L678); U-N4.2 H5, H9 y H12; la marca de T-N3.5.3 (L579); el digest de PostGIS (U-N3.5:L21, U-N4.2:L22); EJ-N3.7 «Ext pendiente» en U-N3.7; el reenvío de la cookie (U-N3.3:L668, medido en EJ-N3.9 paso 8). I5 e ID-1: 0 menciones.

**REP:** ninguno. T-N3.6.2 remite a su dueña, T-N2.2.2 (L754). T-N3.5.2 remite a T-N1.10.6 y a T-N6.1.3. U-N3.7 remite MAUI a T-N13.6.5. **REM:** las demás `](#…)` de los cuatro capítulos resuelven (script sobre `BR/Guias/` y el marco). **V1/V2:** fuera de los comentarios, nada (regex de V2 sobre los 4 capítulos: 0 por clase).

**Los tres más graves:** 1 (ejemplos no publicados que sostienen una sección de U-N3.7), 2 (dos formas del 422 con campo, sin unificar) y 3 y 4 (el hilo de la identidad: el pasante no sabe por qué el alta del panel no la usa).
