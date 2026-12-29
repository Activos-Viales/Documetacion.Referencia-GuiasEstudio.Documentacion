Método: aplicador del capítulo (carta 019 §2.5; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T13:0x-03:00
Quién: aplicación de U-N5.2 (fase 1149)

# U-N5.2 · Aplicación

**Caracteres (`wc -m`).** Antes 2.758 / 21.775 / 18.293 / 11.598 (54.424). Después: apertura 3.042 · T-N5.2.1 22.668 · T-N5.2.2 19.641 · T-N5.2.3 12.443 · total 57.794 (+6,2 %). Las tres secciones, dentro de 11.000 a 26.000. Nada quitado.

**Hallazgos.**
- H1 aplicado: cada prueba ve una rotura distinta (la de EJ-N3.12 quita `return Forbid();`, `SALIDA.md` §6); pista de la pregunta 3 unida a ese párrafo.
- H2 aplicado en parte: el texto ya no dice que la tercera «mira la ruta»; la presenta como la prueba que pasa siempre (`?.` da nulo, nunca vista en rojo). **Pendiente de corrida** (presidencia): sacarla o reescribirla para «sin ruta o código → incompleto» con su falla provocada; cambian `TramoIncompletoTests.cs`, `README.md` y `SALIDA.md` de EJ-N5.7, y el texto vuelve a copiar el archivo.
- H3 aplicado: precisión en «Cómo se elige» con Fowler, «Regular Tests», cita literal abierta el 2026-12-09 («…the state of the SUT and its collaborators…»); diagrama: «estado que quedó» frente a «cómo se llamó»; la tabla de EJ-N1.13 ya no dice «Fowler lo admite».
- H4 aplicado: cuatro entradas con el administrador (`MismaZona.cs`; paso 5), pregunta sin «tres», criterio de calidad con la cuarta.
- H5: **aviso a la presidencia** (carta 026, línea 13): T-N5.2.2 tiene cinco definiciones (doble, stub, fake, spy, mock). No se parte: el id es del temario.
- H6 aplicado: fechas de nuget.org verificadas por la API de registro el 2026-12-09 (NUnit 4.3.2 2024-12-28, NUnit3TestAdapter 5.0.0 2025-02-07, Test.Sdk 17.14.0 2025-05-20; 5.0.0 2026-09-27 de `Sonda-Versiones.md`); no hizo falta SIN VERIFICAR. Fuentes con los tres enlaces.
- H7 aplicado: `PAN` §7.4 citado literal en el «qué no es» del mock; pista corregida; §7.4 en Fuentes.
- H8 aplicado: «según el registro del laboratorio», con el mensaje de `946d023` («49+13+18 unitarias/API/VM», leído en el clon) y SIN VERIFICAR en `59399ba`, en EJ-N5.1 y EJ-N5.5.
- H9 aplicado: fila E2 con EJ-N4.11, `AltaDeBacheoHandlerTests.cs` (fakes de tramos y bacheos, `SALIDA.md`), remitida a T-N4.3.1.
- H10 aplicado: una frase en «Qué deja».
- H11 aplicado: SDD y CTX-EXISTENTE glosados en su primer uso (marco, L98 y L100); Compose explicado en la fila E4.
- H12 aplicado: una sola revisión de Lab-Documentos, `82b2fe1`; la ausencia de T-N5.2.3 repetida por mí con `git grep` (`autoriz`/`authoriz` en `82b2fe1` y `authoriz` en `LE@59399ba` `tests/`: 0 y 0). Fila E5 de T-N5.2.2: «No aplica en el compromiso», con guía 7 (U-N13.7, `TR` §1) y T-N5.5.3.

**Rechazados:** ninguno.

**Investigación propia.** 0 búsquedas; 1 página (Fowler) y la API de nuget.org. Sin cómputo.
