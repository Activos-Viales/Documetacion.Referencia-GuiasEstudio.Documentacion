# U-N2.9 · T-N2.9.4 · escritura (1398, grupo tn294, 2026-12-10)

**Hecho.** `### T-N2.9.4 Niveles de aislamiento` (ancla `t-n2-9-4`), después de T-N2.9.3, con las siete partes; línea de temas y apertura («Qué es», una frase; «Ejemplo base», EJ-N2.17 atraviesa las tres primeras y la cuarta usa EJ-N2.18). Nada más tocado. Sin cómputo y sin turno: no levanté contenedores.

**Caracteres (`wc -m`):** sección 38.923 (código 14.243: `Modelo.cs`, `Casos.cs` y `Program.cs` enteros, iguales a `RG/`, comprobado; salidas ~3.200; órdenes ~1.100). **Alarma: más de 30.000 (carta 026, regla 13), se señala.** Motivo: reglas 1 y 3, los tres archivos enteros, porque las salidas pegadas dependen de los tres. Ya recortado: el arranque y `cupo-rr` remiten a `SALIDA.md`. Si se quiere bajar, la salida es `Program.cs` en `diff` o remitido.

**Lo que PL no resolvió:**
- `ART` no trae la pregunta identificadora («A CONSTRUIR») y el trazado no tiene fila para el tema. Escribí dos preguntas sin el término, «Mientras mi transacción está abierta, otra confirma un cambio…» y «Dos altas leen lo mismo…», más un bloque corto con la API de EF.
- Marca: la de la unidad, opcional (`ART` L772). Escenarios: E2.
- Revisión del ejemplo: EJ-N2.18 está sin commit (`??`), así que «Dónde» va sin revisión. Hay que sumarla al hacer el commit.

**Decisiones técnicas (aviso):**
- Lo único medido: los cinco casos de `SALIDA.md`. Van SIN VERIFICAR: la lectura con seguimiento, el 40001 envuelto desde `SaveChangesAsync`, el nivel en otra computadora, la lectura sucia y la fantasma, la actualización de la misma fila con REPEATABLE READ y los bloqueos explícitos.
- «Leer no hizo esperar a nadie»: lo deduzco de `lectura-rr`. El programa corre en un solo hilo y terminó; si el `UPDATE` de B hubiera esperado a A, se habría trabado.
- El 40001 llega como `PostgresException` desde `CommitAsync`. Lo contrasto con el 23505 de T-N2.9.3, que llega en `DbUpdateException`.
- El nombre *write skew* no está: la página de PostgreSQL no lo usa. Uso «anomalía de serialización», el término de §13.2.
- Fuentes abiertas hoy y citadas al pie de la letra: PostgreSQL 18 §13.2 (verificada con curl y grep), EF Core *Transactions* y la API de `BeginTransactionAsync`.

**Para la presidencia:**
- U-N2.9 L654 (T-N2.9.3) dice «ninguna unidad del temario enseña los niveles (deuda anotada para el temario)», y ya no es cierto. No la toqué porque es otra sección. Propuesta: «los enseña [T-N2.9.4](#t-n2-9-4)».
- Al glosario común (`RG/Anexos/Glosario.md`), que no es de mi lista: nivel de aislamiento, lectura no repetible, lectura sucia, lectura fantasma, anomalía de serialización y SQLSTATE.

**V-NOV:** el ejemplo corre en un solo hilo con dos sesiones. Sin el párrafo del orden fijo, a un lector nuevo le puede costar leerlo. Quedó en la parte 4.
