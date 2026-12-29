# U-N2.5 · Revisión (fase 1145, cap. 22)

2026-12-09. Voces: revisor .NET y PostgreSQL que no escribió, V-EDL y V-NOV. Contrasté el capítulo con la `SALIDA.md` de EJ-N2.11 (pasos 0 a 10), el `README.md` y el código. El código transcripto coincide con los archivos. También contrasté `TR` §1-§3 y §9, `ART:L717`, `L740-741`, `L471` y `L802`, `CDE` §3.2, §4.5, §6 y §8, `PA`/`PC`, `FPT`, el anexo de mapeos (fila 12), U-N2.2, `VIS`, el Profile y `PL` §4, §5, §7 y §9. Abrí las cinco páginas citadas. Las citas son literales.

**G1:** pasa. La apertura está completa, el ejemplo base trae sus seis campos, cada tema tiene sus siete partes y sus siete filas de escenario, y las remisiones llevan la marca de etapa 6. **G2:** sin P0. No hay fuentes privadas ni hosts, y `RG/` no tiene nada de la bitácora. Cada salida está en `SALIDA.md`, y la prueba de la ola 3 está marcada. La revisión del commit y el digest quedan pendientes, a cargo de la presidencia. **G4** (lectura crítica, umbral PROPUESTA, PP-2; no aprueba ni rechaza): la pregunta más débil es la de l.66, «¿Qué pieza hace cumplir una regla a toda fila…?». Un `CHECK` también la responde, así que la pregunta no discrimina. Lo que la distingue es que la pieza «corrige la fila».

## Hallazgos

1. **P1 · El interceptor no alcanza «toda escritura».** Anclas: l.78-82, l.386, l.397, l.404 y l.432. `ExecuteUpdate` trabaja «without using EF's traditional change tracking and SaveChanges()» ([MS Learn](https://learn.microsoft.com/en-us/ef/core/saving/execute-insert-update-delete), `updated_at` 2026-06-24). Además, en un `UPDATE` de la cuenta de la aplicación, el disparador no toca `AutorDeLaModificacion` (l.273-278), y la fila queda firmada por el autor anterior, sin error. Esto lo deduzco del código, no se corrió. El 23502 sólo cubre el alta. Dirección: declarar el límite en el «qué no es» del interceptor y en la lista de verificación, con la cita. Agregar una prueba («`ExecuteUpdate` sin autor: queda el anterior»), pendiente de corrida. El mecanismo alternativo va al ADR.
2. **P2 · Las citas del Plan no son literales y las anclas no le sirven al lector.** Anclas: l.4, l.10, l.50, l.453 y l.461. Lo que va entre «» es el texto del índice (`PA`, `PC` y el glosario indexado), no el del Plan. Dos ejemplos:
   - `FPT:L2336` dice «Marca de inactividad de un registro, que lo conserva en la base en lugar de borrarlo».
   - `FPT:L362` dice «parte de las reglas que protegen el dato viven en la base».

   «anexos, L261» es una línea del índice, que el lector no tiene. Dirección: citar el texto de `FPT` con su sección («Anexo B, Trazabilidad»), como hizo U-N1.10 en su aplicación, o sacar las comillas. Llevarlo a la cohesión, porque U-N2.2, U-N2.3, U-N2.4 y U-N2.6 usan la misma forma.
3. **P2 · Permisos de tabla entera sin aviso.** Anclas: l.262, l.286 y l.415. `GRANT … UPDATE ON "Tramos"` contradice lo que enseña T-N2.2.2 (U-N2.2, l.252-277: por columna) y la matriz del Plan (técnico: «Modificar otros datos», `FPT:L1647`). Con esto, QGIS podría cambiar la superficie o deshacer una baja (SIN VERIFICAR). Dirección: un aviso que diga que EJ-N2.11 no trae la línea y simplifica, y que al juntarse con EJ-N2.10 rigen las columnas. En el anexo, «¿Puede revertir la baja?: sí, por permiso (no medido)».
4. **P2 · Falta la preparación de la prueba (M4).** Anclas: l.101, l.290 y l.313. El aporte es «una prueba por vía», pero no se muestra cómo se crea la cuenta de login dentro del rol (`TrazabilidadTests.cs:L87-90`, `CREATE ROLE … LOGIN … IN ROLE tramos_qgis`) ni las dos cadenas. Dirección: transcribir el `[SetUp]` o, como mínimo, esas dos sentencias y `ConCuenta`.
5. **P3 · `now()` es la hora del comienzo de la transacción.** Anclas: l.62 y l.403. La documentación de PostgreSQL 19 (*Date/Time Functions*, abierta hoy) dice: «Current date and time (start of current transaction)». Dirección: una frase que diga que los tramos de un mismo `SaveChanges` comparten el instante.
6. **P3 · ¿Quién prueba el autor del cuerpo?** La l.82 dice «eso lo prueba T-N3.6.1». En cambio, la l.17, la l.379 y `ART:L471` dicen que la prueba de autor por vía es de U-N2.5. Dirección: «lo probará EJ-N2.11 cuando exista la identidad de T-N3.6.1».
7. **P3 · Afirmaciones sobre el código que no se corrieron.** Anclas: l.286 y l.433. El `Down` no se corrió, y no borra los roles. Ancla: l.288. Que las filas previas quedan con autor vacío no se midió. Dirección: corregir la lista («deshace disparador y permisos; los roles quedan») y marcar SIN VERIFICAR, o hacer la corrida `migrations script Trazabilidad Inicial`, pendiente de corrida.
8. **P3 · Las salidas se recortaron sin aviso.** Anclas: l.537-549. Faltan `@p2 = …` y las líneas `SQL>` entre las consultas (pasos 8, l.344-372). Dirección: agregar «(extracto)».
9. **P3 · La fila E7 es incoherente.** La l.479 dice «E7 es anterior al código». Sin embargo, la baja (permiso frente a filtro) es una decisión de arquitectura, como en la l.95. Dirección: remitir también al ADR, o dar otro motivo.
10. **P3 · El superusuario no es el único riesgo.** Ancla: l.369. Quien tenga la cadena de `app_tramos` también firma por cualquiera. Dirección: decir que la cadena es un secreto (`FPT`: «Las contraseñas no se guardan en el repositorio», `FPT:L1641-L1642`) y remitir a T-N2.2.2.
11. **P3 · V-NOV y V-EDL.**
    - V-NOV: `plpgsql`, `DO $$ … $$`, `TG_OP` y `:=` no se explican (l.251-286); `RETURNING` sólo se explica de paso (l.123). Dirección: media frase en el «Leído por partes».
    - V-EDL: «La tercera mitad» (l.453). Dirección: «Lo tercero».

## Lo que está bien

- Toda la salida transcripta coincide carácter por carácter con `SALIDA.md`: horas, 23502, 23505, 42501, `RX12` y las cuentas 65/84/19. Lo no corrido (QGIS real, la API ante 23505 y `current_user`) está declarado.
- Cada falla provocada cambia una sola variable y prueba dónde vive la regla.
- La marca PPS partida, la remisión a P-14 (U-N1.7) y el límite de H12 enseñado con `RX12` siguen el despacho.
