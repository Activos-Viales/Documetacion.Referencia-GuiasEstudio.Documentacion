# U-N2.2 · Aplicación (fase 1145, cap. 17)

2026-12-09. Contrasté con `ART` (L230, L730, L785), `PC` (L237, L344), `GeometriaTests.cs`, el props, U-N2.6 y `LAB@19fa5b9`. Abrí PostgreSQL 19 *INSERT* y apéndice A, *NuGet Package Dependency Resolution* y EPSG:5348 en epsg.io y spatialreference.org. Apliqué los 12 (dos con una parte pendiente de corrida); ninguno rechazado.

## Hallazgos

1. **Pendiente de corrida (presidencia).** El texto ya declaraba la diferencia con `CDE` §3.1 y no predice nada. Comentario en l.656: correr con 0 a 12,5 km y escribir la cifra.
2. **Aplicado.** La identificadora es la de `ART:L730`. La anterior, a pregunta guía.
3. **Aplicado.** «La regla del temario (`ART` §3.1)»: la versión de referencia, y la vigente sólo con una corrida; la excepción, en §5.1.3 (L785).
4. **Aplicado y pendiente de corrida.** Se cita textual la regla *Lowest applicable version*. «Relational quedaría en 10.0.4» va SIN VERIFICAR; comentario: restaurar EJ-N2.7 sin la referencia directa.
5. **Aplicado.** «E, fragmento de lectura, no ejecutable; sin salida». **Presidencia:** `TR` y `ART` dicen E\*; G2, excepción.
6. **Aplicado.** T-N2.2.2 trae las constantes, los dos ayudantes y la sonda completa (L245-L292). T-N2.2.3 trae el SQL de los tres `ST_Length` para `psql`, con alias, SIN VERIFICAR.
7. **Aplicado.** Hay una frase para ADO.NET, LINQ, sistema proyectado, faja (la 6, de 58°30' a 55°30' O) y elipsoide; LINQ no se remite: U-N2.7 no lo define.
8. **Aplicado.** El criterio de esta guía va rotulado en las partes 2, 5 y 6 y en la nota de la tabla.
9. **Aplicado.** L.291 cita *INSERT* («If a column list is specified…») y 42501 = `insufficient_privilege`, del apéndice A y de `PostgresErrorCodes.InsufficientPrivilege`. L.261 remite a T-N2.6.2, medido en EJ-N2.12. L.560 cita el área de uso, y la línea queda cerca del borde oeste. L.50: `MyProject/…/DependencyInjection.cs:L13`.
10. **Aplicado.** El texto dice ahora «otorgó…; midió el alta y el rechazo del cambio de la línea; un cambio permitido no se corrió».
11. **Aplicado.** El mermaid queda `I --> A[Application] --> D`, con la leyenda.
12. **Aplicado.** Cita textual de `PC:L237` («con la cuenta de cada vía, porque parte de las reglas viven en la base») y L344, en punto clave y lista. Spring (optativo): no, sin fuente abierta.

## Caracteres finales (`wc -m`)

| Bloque | Antes | Después |
| --- | --- | --- |
| Apertura | 5.662 | 5.736 |
| T-N2.2.1 | 14.919 | 16.635 |
| T-N2.2.2 | 14.866 | 20.963 |
| T-N2.2.3 | 18.682 | 20.557 |
| Total | 54.129 | 63.891 |

21 `####`. T-N2.2.2 sube por la sonda (M4).

Sin BLOQUEO.
