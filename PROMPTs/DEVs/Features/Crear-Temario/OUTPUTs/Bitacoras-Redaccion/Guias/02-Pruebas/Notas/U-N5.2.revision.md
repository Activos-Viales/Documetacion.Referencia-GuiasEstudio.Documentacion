Método: mesa de revisión (carta 019 §2.4; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T12:4x-03:00
Quién: revisión de U-N5.2 (fase 1149). Voces: V-QA (no escribió), V-EDL, V-NOV

# U-N5.2 · Revisión

**Contraste.** Código de EJ-N5.7 en el texto = archivos (`diff`, 3/3), salidas = `SALIDA.md`. EJ-N1.13 y EJ-N3.12 contra su `SALIDA.md`. Citas de `TUA` y `PAN` en el clon, y de `LE` en `59399ba`. Microsoft (*Best practices*, `AuthorizationHandlerContext`) y Fowler abiertos el 2026-12-09: las citas son literales. `VIS`: `LD/` y `LE/` públicos. Profile y `PL` §9. Sin P0: nada privado nombrado, ninguna salida predicha, ningún AC dado por corrido sin `SALIDA.md`. T-N5.2.3 A CONSTRUIR lo fija `TR` §9.

**Antes:** 2.758 / 21.775 / 18.293 / 11.598 (54.424).

## Hallazgos

**H1 · P1 · L540 (y L528).** EJ-N3.12 rompe la acción, no el manejador: quita `if (!permiso.Succeeded) return Forbid();` de `TramosController.cs` (su `SALIDA.md` §6). Una unitaria de `MismaZonaHandler` queda en verde ante esa falla. «Las dos tienen que ver en rojo la misma regla rota» es falso. *Dirección:* decir que cada prueba ve una rotura distinta: la unitaria, la condición del manejador; la prueba por HTTP, la acción que no hace caso. Unirlo a la pregunta de L546.

**H2 · P1 · L154-160, L241, L281.** `Un_tramo_sin_codigo_no_tiene_ruta` nunca se vio en rojo, y la sección dice que esa prueba «no demostró nada» (L50, L281). Además, con `Codigo` nulo, `Codigo?.Ruta` da nulo por el operador. *Dirección:* sacarla, o darle su falla provocada, o reescribirla para la regla del Plan «sin ruta o código → incompleto». Las dos últimas, **pendiente de corrida**; el `README.md` y la `SALIDA.md` también cambian.

**H3 · P2 · L365-376 frente a L402-404.** Por la regla de `TUA` §5.2 y el diagrama («si se afirma sobre el doble, es un spy o un mock»), `FakeTramoRepository` sale spy: las pruebas afirman `_repository.Guardados, Is.Empty` (`AltaDeTramoHandlerTests.cs`:52, 62, 72 y 84). L404 lo salva con «Fowler lo admite», sin ancla. *Dirección:* en «Cómo se elige» y en el diagrama, separar el estado que guarda el doble de cómo lo llamaron. Fowler, «Regular Tests»: la verificación de estado mira el sistema bajo prueba «and its collaborators» (a citar literal).

**H4 · P2 · L511, L545.** A los casos de `MismaZonaHandler` les falta la rama del administrador (`MismaZona.cs`: `IsInRole(Administrador) || zona`). «Sin zona» pasa siendo nivel 4 y falla siendo nivel 2: EJ-N3.12, paso 5. *Dirección:* cuatro entradas; en L545, «¿qué cuentas?» en lugar de «tres».

**H5 · P2 · L333-363.** T-N5.2.2 tiene cinco bloques de definición (doble, stub, fake, spy y mock). La carta 026, línea 13, pide señalarlo a la presidencia, y la nota de escritura no lo hace. *Dirección:* avisarlo en la aplicación. No se parte: el id es del temario.

**H6 · P2 · L73.** NUnit 4.3.2, «la vigente es la 5.0.0», NUnit3TestAdapter 5.0.0 y Test.Sdk 17.14.0 van sin fuente ni fecha (G2). *Dirección:* `Sonda-Versiones.md`:19 da nuget.org con 4.3.2 (2024-12-28) y 5.0.0 (2026-09-27). Los otros dos van «versión oficial: SIN VERIFICAR» (`TR` §9), con la versión que imprimió la corrida.

**H7 · P2 · L363, L433.** La pista de la pregunta 3 remite a «la tabla de `TUA` §5.1 que cita la parte 2 del mock», pero el capítulo cita §5.1 sólo por los nombres de las bibliotecas. La respuesta literal está en `PAN` §7.4: «Un `Mock<T>` sobre el que no se hace `Verify` es un stub con otro nombre». *Dirección:* citar `PAN` §7.4 en el «qué no es» del mock y llevar allí la pista.

**H8 · P3 · L255, L422.** «49 casos en 25 ms» y «18 casos» salen del registro del laboratorio del 2026-09-12, y `TR` §9 dice que esos recuentos no entran como hecho sin corrida. *Dirección:* «según el registro del laboratorio», SIN VERIFICAR en `59399ba`, o anclar al mensaje de `946d023` (2026-09-18: «49+13+18»). Sin corrida nueva: son E.

**H9 · P3 · L387.** E2 remite a T-N1.5.4, cuyo EJ-N1.16 es AC de la etapa 4. El alta del bacheo con dobles ya existe y corrió: EJ-N4.11, `AltaDeBacheoHandlerTests.cs`, con `FakeTramoRepository` y `FakeBacheoRepository`, y `SALIDA.md`. *Dirección:* nombrarlo por id.

**H10 · P3 · L10.** «Regla en la capa de aplicación» (DoD 2), y EJ-N5.7 prueba una regla del dominio. V-NOV lo leería como contradicción. *Dirección:* una frase: el punto 2 se ejercita con la regla del dominio (T-N5.2.1) y con la del handler (EJ-N1.13, T-N5.2.2).

**H11 · P3 · L69, L60/384/517, L389.** Hay siglas y términos sin explicar en su primer uso: «SDD», «CTX-EXISTENTE» y «Compose» (`PL` §7; carta 026, línea 9). *Dirección:* explicarlos en una frase, o remitir al marco por id.

**H12 · P3 · L316/486 frente a L530/584; L390.** Lab-Documentos se cita como `82b2fe1` (último cambio de `Test-Guide/`) y como `19fa5b9` (HEAD) para la misma carpeta. La fila E5 de T-N5.2.2 aplica, y la de T-N5.2.1, la de T-N5.2.3 y `TR` §1 («no toca E5») dicen que no. *Dirección:* usar una sola revisión. E5: «No aplica en el compromiso», con la remisión a T-N5.5.3.

## G1, G2 y G4

**G1.** Pasa: apertura, cabeceras, siete partes, «qué no es» con vecino, preguntas sin el término, mermaid y siete filas. Forma: H11 y H12.

**G2.** Pasa EJ-N5.7. Fallan las versiones (H6), y H8 queda a decidir.

**G4** (lectura crítica, umbral PROPUESTA, PP-2; no aprueba ni rechaza):
- Las preguntas de stub, fake, spy y mock discriminan entre sí por lo que se afirma y por cuándo se escribe la expectativa.
- La de T-N5.2.1 identifica la unitaria pura por «sin dobles».
- «¿Cómo sé que mi prueba prueba algo?» identifica la falla vista, pero H2 la debilita en el propio ejemplo.

**Pistas y órdenes** (carta 026, líneas 10 y 11). Las 14 preguntas traen pista; H7 corrige una. Los pasos de EJ-N5.7 traen su orden. En T-N5.2.3, la orden de EJ-N3.12 pide la base levantada y remite a su `README.md`.

**Investigación propia.** 0 búsquedas y 3 páginas (Microsoft ×2 y Fowler, 2026-12-09). La ausencia de T-N5.2.3 se repitió con `grep -rli 'authoriz'` en `Test-Guide/` y `LE/tests`: 0.
