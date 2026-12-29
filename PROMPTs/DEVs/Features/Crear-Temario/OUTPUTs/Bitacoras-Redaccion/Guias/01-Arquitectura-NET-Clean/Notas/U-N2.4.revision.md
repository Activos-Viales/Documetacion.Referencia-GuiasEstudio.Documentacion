Método: mesa de revisión (carta 019 §2.4), fase 1145 · 2026-12-09 · voces: revisor EF Core que no escribió, V-EDL, V-NOV

# U-N2.4 · revisión

**Cotejo.** El código de las seis piezas coincide con `src/` de EJ-N2.9 (diff vacío). Los bloques de `TramoConfiguration` y `BacheoConfiguration` son la única diferencia contra EJ-N2.7 y EJ-N2.14. Las salidas coinciden con `SALIDA.md`, pasos 3, 5, 9, 10, 11, 13 y 14. Hoy abrí *Data Seeding* (`updated_at` 2026-08-11): las once citas son literales. También están bien las de PostgreSQL y las del Plan (`PC:L178`, `L343`; `PA:L206`, `L390`).

## Hallazgos

1. **P0 · salida predicha** · L274, L580 y L610. «Un cambio de nombre, que sí es un `UpdateData`»: sólo se corrió el cambio de la descripción (paso 11). **Dirección:** decir sólo «la descripción» o poner SIN VERIFICAR (deducido del paso 11). Si no, queda pendiente de corrida para la presidencia.
2. **P1 · el nombre no es libre** · L258, L276, L403, L428, L588 y L607. `Nombre = s.ToString()`: para renombrar «Reparado» hay que renombrar el miembro del `enum`. Eso cambia el dominio y la palabra de la API (`Caso-De-Estudio.md` §5.2, «Palabra en la API»). La pregunta de L588 supone otra cosa. **Dirección:** decirlo en la parte 2 de T-N2.4.2. La respuesta de L588 es: el `enum`, `UpdateData` del nombre (SIN VERIFICAR) y el contrato.
3. **P2 · las vías contradicen a U-N2.3** · L41, L67, L190-L191 y L219. «Las tres vías de U-N2.3: … el arranque del programa». U-N2.3 rechaza `MigrateAsync` en el arranque (`U-N2.3.md:L515`, `L533`), y sus vías son la actualización, el script y el *bundle*. En EJ-N2.9, `MigrateAsync` lo llama una prueba: `src/` no migra. **Dirección:** «`MigrateAsync` desde código (aquí, la prueba)». Nombrar el *bundle* como vía no medida.
4. **P2 · antipatrón contra la fuente** · L214. «Editar la migración generada para agregar filas»: Microsoft lo da como salida a los límites de `HasData` («Manual migration customization … appropriate when the values and keys are fixed»). **Dirección:** rotularlo como criterio de esta guía, con su condición, y nombrar la alternativa en L202. En L209, anclar el «malo» con «The seeding code should not be part of the normal app execution».
5. **P2 · rama lateral sin aviso** · L22 y L604. EJ-N2.9 trae su propia `20261209095205_Bacheos`, y EJ-N3.3 tiene `20261209054648_Bacheos`. Una base de este capítulo no sirve para el paso siguiente de la cadena, y el catálogo desaparece desde el cap. 25. **Dirección:** en «De dónde viene», decir que es una rama, que usa una base propia y por qué la cadena no lleva el catálogo. Para la presidencia: catálogo en la cadena o CDE 0.3 (§4.4, L212).
6. **P2 · G2, sin revisión** · L25, L245, L634 y L822. La carpeta está sin versionar (`git status`: `??`). **Dirección:** la presidencia pone el commit al cerrar, y también `Ejemplos.sln` y la fila del README (notas de ejecución).
7. **P3 · dos salidas imprecisas** · L191 y L192. La segunda vez también manda `CREATE TABLE IF NOT EXISTS "__EFMigrationsHistory"` (`SALIDA.md`, L1149). De los 20 `INSERT`, 3 son del historial, y 2 de ellos dependen de `Inicial` y de `Bacheos`, no de `CatalogoYSemilla`. **Dirección:** «ningún `INSERT` ni tabla del caso», y decir que la condición de `CatalogoYSemilla` es la de sus filas.
8. **P3 · cita sin captura** · L147. «No changes have been made…» es un comentario del bloque de órdenes, no una salida capturada. **Dirección:** anclar en el paso 3, `El_modelo_no_tiene_cambios_sin_migrar` (Passed).
9. **P3 · falta la marca** · L83. EJ-N2.I «se construye en la ola 3» va sin A CONSTRUIR (despacho). **Dirección:** «EJ-N2.I (A CONSTRUIR: se construye en la ola 3)».
10. **P3 · digest** · L25. SIN VERIFICAR es correcto, y no se traslada el de EJ-N2.8 (R4). **Dirección:** pendiente de corrida, `docker image inspect` en el mismo host.
11. **P3 · V-NOV** · L21 y L266. «23503» y «SqlState» aparecen antes de definirse. **Dirección:** al primer uso, «código SQLSTATE de PostgreSQL (clase 23: violación de una restricción)», y llevarlo al glosario. Equivalencia con Spring (Flyway, `data.sql`): sólo con una cita oficial (R3); si no, nada.
12. **P3 · V-EDL** · L81 y L295. «La naturaleza … es nula»: el caso dice SIN VERIFICAR (`Caso-De-Estudio.md` §5.1), y nulo es como se guarda. **Dirección:** «no se conoce (SIN VERIFICAR en el caso) y se guarda nula».

## G4 (lectura crítica, umbral PROPUESTA, PP-2: no aprueba ni rechaza)

- **T-N2.4.1.** Un novato responde «con un script de `INSERT` que corro a mano». El «qué no es» no lo corta: sólo lo hace la tabla de criterios (L208). PROPUESTA: nombrarlo como vecino.
- **T-N2.4.2.** Reemplaza «tipo de bacheo» (`ART:L738`) por «estado»: está bien para el ejemplo, pero tiene que ir como errata a la cohesión. «Un `enum`» lo corta bien la validación del dominio.
- **T-N2.4.3.** «Red mínima» casi dice la respuesta, y discrimina poco. PROPUESTA: «¿Qué tiene que existir en una base recién creada para que el alta de un tramo no falle?».

## Lo que revisé y está bien

- No nombra ninguna fuente privada (`EFL` y `KB` no aparecen) ni hosts. `RG/` no trae nada de la bitácora (grep vacío).
- 23001 frente a 23503 (RESTRICT) y el orden CK antes que FK, sin generalizar: los dos están medidos y anclados.
- Lo deducido va SIN VERIFICAR (L55, L461, L661 y L743), y `UseSeeding` se declara no corrido (L194).
