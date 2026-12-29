# U-N2.9 · T-N2.9.4 · aplicación (1398, 2026-12-10)

Aplicador (carta 019 §2.5). Sin cómputo: ni turno ni contenedores. Cada cita nueva se comprobó literal en la página descargada (curl + grep), no de memoria.

| # | Decisión | Qué se hizo |
| --- | --- | --- |
| 1 | Aplicado | Parte 4: las proyecciones no se siguen (*Tracking vs. No-Tracking Queries*); la trampa es la del `Tramo` entero («EF Core doesn't overwrite…»); ambas lecturas, SIN VERIFICAR. Pregunta 4, fila 4 (parte 6) y casilla 4 reescritas. Código intacto |
| 2 | Rechazado | U-N2.9.md:654 es de T-N2.9.3, fuera de lo que este rol puede tocar (sección, línea de temas y apertura del tema nuevo). Va a la presidencia |
| 3 | Aplicado | Viñeta REPEATABLE READ con la cita §13.2.2 de la primera orden que no es de control y la aclaración de `current_setting(…)`; punto clave 3 |
| 4 | Aplicado | La cita del reintento pasa a §13.2.3 («However, like the Repeatable Read level…»); «the whole transaction from the beginning» queda atribuida a REPEATABLE READ (§13.2.2) |
| 5 | Aplicado | SQLSTATE remite a `SqlState` de [T-N1.4.3] con `<!-- etapa 6 -->` (U-N1.4.md:539 lo define; la línea 514 es el ancla). La nota de escritura no es mía: SQLSTATE sale de su lista para el glosario (presidencia) |
| 6 | Rechazado | `RG/Anexos/Glosario.md` no es de mi lista. Va a la presidencia |
| 7 | Aplicado | Cada viñeta lleva su lugar: `README.md` «En los casos de cupo…», `SALIDA.md` «Lo que se lee en la salida» o «Salida completa», `Casos.cs` |
| 8 | Aplicado | Fila E4 sin SIN VERIFICAR, con la cita de *Client Connection Defaults* («The default is "read committed"») |
| 9 | Aplicado | La otra vía, con *Connection Resiliency* abierta («…as a retriable unit») y `IsTransient` de Npgsql v10.0.3 (L219, `SerializationFailure`); su efecto sobre el 40001, SIN VERIFICAR |
| 10 | Aplicado | Parte 2: `IsolationLevel.ReadCommitted` en `TransactionOptions` («Using System.Transactions»; grep: único nivel de la página) |
| 11 | Aplicado | `sequenceDiagram` de `cupo-ser` antes de su salida |
| 12 | Aplicado | Apertura, «Qué deja»: una frase para T-N2.9.4 |

Parte 7: se suman las cuatro fuentes nuevas.

Ningún hallazgo pide una corrida nueva: no se suman filas a `Corridas-Pendientes.md`, y la fila T-N2.9.4 queda como estaba.

**Caracteres finales (`wc -m`):** sección `### T-N2.9.4` hasta el final, 43.176 (antes 38.923); capítulo, 109.698.

**Para la presidencia.**
- U-N2.9.md:654 (T-N2.9.3): «ninguna unidad del temario enseña los niveles» ya es falso; remitir a [T-N2.9.4](#t-n2-9-4).
- `RG/…/EJ-N2.18…/README.md` («Una trampa de EF Core») y el comentario de `LecturaAsync` en `Casos.cs` dicen que `AsNoTracking()` cambia la corrida; con proyecciones no la cambia. Si se corrige `Casos.cs`, la copia de la parte 4 cambia en el mismo paso.
- Glosario: «Serialización» (Glosario.md:422) es la de JSON; «anomalía/fallo de serialización» necesitan entradas propias que distingan. SQLSTATE ya está (Glosario.md:441).
