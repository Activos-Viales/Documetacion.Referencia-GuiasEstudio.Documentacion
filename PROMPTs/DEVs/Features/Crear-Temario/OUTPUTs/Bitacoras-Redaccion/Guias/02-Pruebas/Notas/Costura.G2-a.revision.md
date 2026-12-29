Método: revisor de costura (carta 039 §2.2; despacho 1328)
Fecha-hora: 2026-12-09T20:5x-03:00
Quién: revisor G2-a (U-N5.1 a U-N5.3), sin cómputo

# Costura G2-a · revisión

**Veredicto: CONFORME.** No edité nada: no encontré remisiones rotas.

**Remisiones.** Todas las anclas `#u-n5-…` y `#t-n5-…` de los tres capítulos existen en la pieza. Los EJ citados existen en `RG/` o son E del laboratorio (EJ-N5.1, EJ-N5.2, EJ-N5.5).

| Pendiente | Comprobación |
| --- | --- |
| EJ-N5.7, la tercera prueba (U-N5.2 H2) | Hecho. `diff` 0 entre el capítulo y `RG/` en `TramoIncompletoTests.cs`, `.csproj` y `.slnx`. Las salidas de los pasos 2 y 3 coinciden con `SALIDA.md` (L102-L103, L143). `Un_tramo_sin_codigo_no_tiene_ruta` no queda en U-N5.1 a U-N5.3, ni en `README.md`, ni en la fila del catálogo (L74). |
| Frontera 400/422 (U-N5.3 P2) | Hecho. El `sed` cae en la L18 real de `AltaDeTramoRequest.cs`. Lo pegado coincide con `Costura.G2-a.ejecutor.salida.md`: 14/1, 500, `traceId` y 15/15 al reponer. La cita del controlador está en `TramosController.cs` (L31-L32 y L37). EJ-N3.3 no tiene cambios en disco. |
| T-N5.1.1, EJ-N5.7 «A CONSTRUIR» | Hecho (L25 y L147). |
| Otros «pendiente de corrida» | No hay. |

**Marcas de otra fase.** No quedan «pendiente de corrida», notas a la presidencia ni «A CONSTRUIR» de algo ya construido. Quedan cinco «A CONSTRUIR» en T-N5.2.3, que son legítimos: el trazado (L76 y L304) lo declara material A CONSTRUIR y no hay ejemplo en `RG/`. Los `<!-- etapa 6 -->` son de la 1165. Los demás comentarios son del código copiado o de la plantilla.

**Código copiado.** También dan `diff` 0, en U-N5.3, el `.csproj`, `ApiConBase.cs` y `AltaYConsultaTests.cs` de EJ-N3.3. El fragmento de EJ-N1.13 en U-N5.1 es igual al de `AltaDeTramoHandlerTests.cs` L32-L43, salvo la sangría.

**`RG/` sin bitácora.** En `EJ-N5.7-Tramo-Incompleto/` y en la L74 del catálogo, el `grep` de fases, presidencia, turno, costura y hallazgos da 0. Tampoco quedan `bin/` ni `obj/`.

**Turno.** El 1436 está en `infra.turno`: i9dev, de 20:28 a 20:32, `terminado`, con la nota de G2-a. `docker ps -a --filter name=guias-` no muestra nada de G2-a.

**A la presidencia (no es de este grupo; no lo toco):**
1. **G2-c:** U-N5.8 y la `SALIDA.md` de EJ-N5.12 todavía nombran `Un_tramo_sin_codigo_no_tiene_ruta` y cuentan 3 pruebas de EJ-N5.7. Lo confirmo con `grep`. Hace falta volver a correr EJ-N5.12 o dejar una nota.
2. **Procedencia de la frontera:** la salida de T-N5.3.1 («medido el 2026-12-09») no tiene respaldo en `RG/`, sólo en `Notas/`. Las Fuentes del anexo no la citan. Propuesta: un paso 13 en la `SALIDA.md` de EJ-N3.3 (guía 1), como anotó el ejecutor. Después, las Fuentes lo citan.
3. **Forma:** `Costura.G2-a.ejecutor.salida.md` es un archivo de evidencia que se suma a la nota de 3.500. No es un defecto.
