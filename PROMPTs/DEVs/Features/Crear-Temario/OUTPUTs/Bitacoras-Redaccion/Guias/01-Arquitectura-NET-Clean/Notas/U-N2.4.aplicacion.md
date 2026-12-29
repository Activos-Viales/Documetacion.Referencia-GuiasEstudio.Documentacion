Método: aplicador (carta 019 §2.5), fase 1145 · 2026-12-09

# U-N2.4 · aplicación

Cotejé cada hallazgo con `SALIDA.md` de EJ-N2.9, `U-N2.3.md`, `Caso-De-Estudio.md` §5.1 y §5.2, y con *Data Seeding - EF Core* y *PostgreSQL Error Codes*, abiertas hoy. Las citas nuevas son literales.

| H | Qué se hizo |
| --- | --- |
| 1 P0 | Aplicado. Lo medido es la descripción (paso 11). El nombre queda SIN VERIFICAR (deducido) en T-N2.4.2 (parte 2, paso 11 y puntos clave). Si se quiere afirmar: **pendiente de corrida** (renombrar `Reparado` en el `enum`). |
| 2 P1 | Aplicado: un párrafo nuevo en la parte 2 (el nombre sale del `enum`, del dominio y de la palabra de la API, con su ancla en §5.2). También la pregunta, los criterios y los puntos clave. |
| 3 P2 | Aplicado: «`MigrateAsync` desde código (aquí, una prueba)», en la apertura, el resumen, el diagrama y las vías. El *bundle* se nombra como vía no medida, y «tres vías» pasa a «cualquier vía». |
| 4 P2 | Aplicado: el antipatrón queda como criterio de esta guía y cita la salida de Microsoft. La alternativa va en «¿Cuándo no aplica?», y el «malo» queda anclado en la cita. |
| 5 P2 | Aplicado en parte: en «De dónde viene», es una rama lateral (las dos `Bacheos`), con base propia, y la cadena sigue sin catálogo. Para la presidencia queda **por qué** la cadena no lleva el catálogo (cadena o CDE 0.3, §4.4); no lo inventé. |
| 6 P2 | No toca el texto: ya dice «revisión pendiente». Para la presidencia: el commit de la carpeta, `Ejemplos.sln` y la fila del README; después, reemplazar «revisión pendiente» por el hash. |
| 7 P3 | Aplicado: el historial también manda el `CREATE TABLE IF NOT EXISTS`. Los 20 `INSERT` se reparten en 17 de la semilla (uno por fila: 2+2+6+2+3+2) y 3 del historial. Cada bloque pregunta por su propia migración. |
| 8 P3 | Aplicado: la frase queda anclada en la prueba `El_modelo_no_tiene_cambios_sin_migrar` (Passed, paso 3). |
| 9 P3 | Aplicado: «EJ-N2.I (A CONSTRUIR: se construye en la ola 3)». |
| 10 P3 | Sin cambio en el texto, que ya dice SIN VERIFICAR. **Pendiente de corrida:** `docker image inspect postgis/postgis:18-3.7` en el mismo host. |
| 11 P3 | Aplicado: SQLSTATE y la clase 23 se definen al primer uso, y el término va al glosario (parte 2 de T-N2.4.2). La equivalencia con Spring queda **rechazada**: no hay una cita oficial abierta (R3). |
| 12 P3 | Aplicado en el ejemplo base y en T-N2.4.2: «no se conoce (SIN VERIFICAR en el caso) y se guarda nula». |

**G4 (PROPUESTA, sin aprobar ni rechazar).**
- T-N2.4.1: aplicada. El script de `INSERT` a mano se nombra como vecino en «Qué no es».
- T-N2.4.3: no la apliqué. La pregunta es la de `N` (fila T-N2.4.3), y la propuesta va a la cohesión.
- «Tipo» → «estado» (`ART:L738`): va como errata a la cohesión.

**Caracteres finales (`wc -m`):**

| Sección | Caracteres |
| --- | --- |
| Apertura con el ejemplo base | 6.084 |
| T-N2.4.1 | 18.311 |
| T-N2.4.2 | 26.239 |
| T-N2.4.3 | 13.951 |
| Total | 64.585 |
