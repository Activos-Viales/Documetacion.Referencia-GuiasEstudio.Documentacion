Método: aplicador del capítulo (carta 019 §2.5), fase 1145 · 2026-12-09

# U-N2.8 · aplicación

**Caracteres finales (`wc -m`):** apertura 2.981; T-N2.8.1 21.669; T-N2.8.2 13.763; T-N2.8.3 19.025; total 57.438 (antes 53.894). 21 `####`.

**Citas:** abrí hoy *EF Core tools reference*, *Simple logging*, *Reverse Engineering*, *Migrations Overview*, *NuGet PackageReference* y *Collection expressions*. Las citas nuevas son literales.

**Hallazgos:**
1. **P1, aplicado.** Pasos 5 y 6: `(Pending)` es cierto porque la base no existe, y con la base inalcanzable la lista no prueba nada; `remove` intentó preguntar, no pudo y la quitó igual. Sumado a los antipatrones.
2. **P1, aplicado.** Sin «P-ENM-A.1», «enmienda», «citada por el temario» ni `ART`. Queda «pregunta abierta de esta guía», «criterio de esta guía» y la metodología dicha en el texto. La clase parcial «se da por sabida» (PL M10). **Para la cohesión:** ninguna unidad enseña `partial` (deuda del temario).
3. **P2, aplicado.** Cita literal «Most developers prefer installing `dotnet ef` as a global tool», y la herramienta local queda rotulada como criterio de esta guía, por E4 (definición, criterios y antipatrones). *Migrations Overview*, reabierta: la cita sigue igual y va con su enlace.
4. **P2, aplicado.** «Va adonde lo mande quien lo configura», con «Logging to a file». Debug sin valores: SIN VERIFICAR. «Cientos de líneas» se cambió por la cita de `Debug` or above.
5. **P3, aplicado.** En el extracto del paso 7: «...» y una frase sobre el tercer `fail:` 20004. `Tramo` lleva la aclaración de que va sin `using` ni `namespace`.
6. **P3, aplicado.** En el paso 8 entra una línea: *Reverse Engineering* pide `Design` «in the project you are scaffolding to»; el *scaffold* corrió con 0 con Infrastructure sin `Design`, y lo medido manda.
7. **P3, aplicado.** En los cuatro «Dónde» y en las fuentes: «revisión: se completa con el commit de la fase». **Presidencia:** el commit de EJ-N2.16, la fila de `Ejemplos/README.md` y `Ejemplos.sln`.
8. **P3, pendiente de corrida.** Repetir el paso 12 con la ruta al `.csproj` y el filtro. Si achica la corrida, la orden de T-N2.8.3 lleva el filtro. Queda marcado con un comentario HTML junto a la orden.
9. **P3, aplicado en parte.** Las filas de T-N2.8.1 quedan en orden de E1 a E7: se partió «E3, E5, E6» en dos. **Rechazada** la alineación de la cabecera. Motivo: `MOD` (T-N1.1.2) lleva en la cabecera sólo el escenario principal (E1), aunque E2 y E4 tienen fila. Aquí la cabecera dice dónde el tema es la herramienta principal, y las filas, todo uso.
10. **P3, aplicado.** `PrivateAssets="all"` se explica en la lista y lleva su fuente de NuGet. La expresión de colección `[…]` se explica con cita, y se dice que equivale a `new[] { … }` de *Simple logging*. No se dice qué versión de C# la trae, porque la página abierta no lo dice.

**Sin cambio:** G4 y «Lo que está bien».
