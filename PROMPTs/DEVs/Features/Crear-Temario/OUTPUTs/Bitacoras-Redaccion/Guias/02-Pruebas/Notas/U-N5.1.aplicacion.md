Método: aplicador del capítulo (carta 019 §2.5; despacho 1149)
Fecha-hora: 2026-12-09T12:2x-03:00
Quién: aplicación de U-N5.1 (fase 1149)

# U-N5.1 · Aplicación

**Hallazgos de `Notas/U-N5.1.revision.md`: 12 aplicados, 0 rechazados, 0 pendientes de corrida.** Toda salida sumada sale de una `SALIDA.md` ya registrada.

| # | P | Qué se hizo |
|---|---|---|
| 1 | P1 | T-N5.1.2: `dotnet build …slnx` antes de `dotnet test … --no-build` (pasos 1 y 2). T-N5.1.1: paso 4 (`dotnet test …slnx` tras reponer el handler) con sus 4 líneas `Passed!` (EJ-N1.13 `SALIDA` L195-L212). Fuentes ajustadas. |
| 2 | P2 | Pista de la 4 del ejercicio: fila «Infraestructura y base» y la de la API para la identidad. |
| 3 | P2 | Tabla de la actividad: el destino, unitaria pura (`TramoTests.cs:L28`); ruta y código, con dobles; el código, además, contra la base. |
| 4 | P2 | Reproducción de EJ-N1.17: espera `until … pg_isready …` (`SALIDA`, «La secuencia de la guía») y paso 9 con `Passed: 8` (L637). |
| 5 | P2 | Apertura: párrafo «Palabras del marco que se usan aquí» (C2 a C5, compromiso = I2–I5, Bloques 1 y 2 = I6–I7, las vías API y QGIS), con remisión a MR §3 y §5. |
| 6 | P3 | «siete situaciones» en L465 y en EJ-N1.17, con las tres que se comportan distinto; la del rango (`22003`, paso 3) como regla que vive en la base. |
| 7 | P3 | Pista de la 3: los nombres en `tests/…/TramoTests.cs` y `AltaDeTramoHandlerTests.cs`. |
| 8 | P3 | U-N1.4 sumada a la apertura «sólo para T-N5.1.1». |
| 9 | P3 | «Dónde» de EJ-N1.13 y EJ-N1.17: `<!-- etapa 6: … (fase 1165) -->` y línea ILUSTRATIVO (rutas y códigos verificados en `tests/`). |
| 10 | P3 | `CS0234` con [T-N1.2.1]<!-- etapa 6 --> (U-N1.2:L171, dentro de T-N1.2.1). Cono de helado anclado a Fowler, cita «is slow, increasing build times» reabierta hoy (curl de *TestPyramid*), sin cifra. |
| 11 | P3 | «[…]» en las citas recortadas de HC-2 (anexo de T-N5.1.1 e ítem 1); también en la de T-N5.1.2, parte 4, que tenía el mismo corte (CDE:L103-L104). |
| 12 | P3 | «la segunda alta»; «Cuatro términos de apoyo»; *Act* glosado. |

**G4 (lectura crítica):** sin cambio. Los rótulos en negrita de T-N5.1.3 en lugar de pregunta van a la presidencia (`PL` §5.2 no los prevé).

**Caracteres finales (`wc -m`):** apertura 3.891 · T-N5.1.1 17.329 · T-N5.1.2 13.189 · T-N5.1.3 8.896 · T-N5.1.4 20.201 · total 63.506 (antes 59.891; +6,0 %, dentro de la carta 026, línea 12). T-N5.1.3 sigue bajo la alarma de 11.000, justificado en la nota de escritura; no se rellena (M13).

**Sin cómputo:** no se corrió nada ni se pidió turno.
