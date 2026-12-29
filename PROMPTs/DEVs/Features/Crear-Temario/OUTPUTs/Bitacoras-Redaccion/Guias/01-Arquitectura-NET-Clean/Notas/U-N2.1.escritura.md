# U-N2.1 · Escritura (fase 1145, caps. 14 y 16)

2026-12-09. Voces: V-NET, V-EDM, V-ACA, V-NOV (TR §1).

## Caracteres (`wc -m`)

| Bloque | Caracteres |
| --- | --- |
| Apertura (con ejemplo base y diagrama) | 5.093 |
| T-N2.1.4 | 18.221 |
| T-N2.1.1 | 16.297 |
| T-N2.1.2 | 10.952 |
| Continuación (cabecera) | 523 |
| T-N2.1.3 | 12.815 |
| T-N2.1.5 | 10.674 |
| Total | 74.575 (TR: 30.000; 2,5×) |

El exceso es código escrito a mano completo (M4): Zona, Ruta, contexto, tres configuraciones, repositorio, unidad de trabajo y consulta. No se recortó (carta 019 §5).

## Lo que PL no resolvió

1. El estado de un AC ya construido y capturado: puse «AC, construido y con salida capturada»; PL sólo da AC o E.
2. El ejemplo base (PL §4) con un ejemplo que crece en dos partes y cuya segunda parte es de otro capítulo: cada sección dice qué paso usa.
3. Fuentes de la bitácora (N2, PA) en el texto: N2 salió del texto; PA va con su ancla (§5), pero no en «Fuentes», que lista sólo las públicas.

## V-NOV

- «Propiedad en la sombra», «conversor», «huella», «transacción», «clave foránea», «CHECK», «23514»: se definen al usarse por primera vez; van al glosario.
- «¿Por qué la base no rechaza un código mal formado?»: se dice con el §8 del caso y se remite a T-N1.4.3.
- Tabla, fila y columna: se dan por sabidas (deuda del temario, en la apertura).
- Las dos instrucciones del CHECK que no compilan sin el paquete relacional: aviso ⚠ en T-N2.1.1.

## Decisiones técnicas (se avisan)

1. Cito la salida de la segunda parte de EJ-N2.7 (pasos 12 y 17: el SQL del esquema, el 23514, el alta y la lectura sin seguimiento) en los caps. 14 y 16, aunque TR §3 la ubicaba en el 19: ya está capturada, y no se predice nada. El cap. 19 sigue siendo el dueño de la migración y del proveedor.
2. Confirma el caso de uso con `IUnidadDeTrabajo` (carta 021 §2.2); el laboratorio confirma en el repositorio: se enseñan los dos con `ARQ:L1530`.
3. H12 (conversor de `Codigo`): se enseña como límite, SIN VERIFICAR (sin corrida). La huella vale «con el mismo commit» (T-N2.1.2).
4. El diccionario se enseña a leer y traducir, como dice `Caso-De-Estudio.md` §7; `MR` §9 dice «a producir»: diferencia para el dueño de `MR`.
5. La 422 de la ruta inexistente queda en N3; aquí, sólo la `DomainException` capturada.
6. Equivalencia con Spring en T-N2.1.2 (Spring Data JPA 4.2.0, página abierta el 2026-12-09). Las citas de Microsoft Learn (Indexes, Value Conversions, Transactions, Tracking) se abrieron el 2026-12-09.
7. La transacción explícita se muestra como cita de la documentación, sin corrida.

Sin BLOQUEO.
