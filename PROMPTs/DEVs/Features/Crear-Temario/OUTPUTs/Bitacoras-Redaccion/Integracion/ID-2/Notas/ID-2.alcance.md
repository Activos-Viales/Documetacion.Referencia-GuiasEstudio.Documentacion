# ID-2 · Alcance (V-COO, 1158, punto 1)

9/12 20:3x, sin cómputo. Rigen las decisiones 1, 2 y 7.

## 1. Funcionalidades de C

| Etiqueta | Spec | HC | Cómo |
| --- | --- | --- | --- |
| `id2c-i1` | (constitución) | — | Copia declarada de EJ-N8.5 |
| `id2c-i2` | 001-alta-tramo | HC-2 y HC-3 (por id, por ruta y por código, FR-021) | Copia declarada de EJ-N8.9, estado final (converge 3). No se corre (d. 2) |
| `id2c-i3` | 002, bacheo sobre un tramo | HC-5 (P1), HC-6 (P2) | Obligatoria: ciclo entero, pruebas pedidas en SK-2, matriz sin filas vacías |
| `id2c-i4` | 003, niveles y autor | HC-7, HC-8 sobre el bacheo (la 001 trae FR-010 y FR-017 para el tramo) | Sólo si cabe (§3) |
| `id2c-i5` | 004, desde cero | HC-9 | Ídem |

- **El resto de I2:** HC-1 y HC-4 no entran en C. La 001 los deja fuera: «la modificación» (`spec.md` L27) y «el alta de rutas queda fuera» (L316). Quedan A CONSTRUIR en C.
- **«El cambio de E2» de EJ-N8.9** es la consulta del tramo por su código, que E2 necesita (`SALIDA.md` §8). El bacheo no está construido en C, así que `id2c-i3` no repite nada.
- **EJ-N8.17** no entra: su spec 002 es otra; la numeración de ID-2C es propia.

## 2. Para la comparación (punto 5)

- **E1 se compara sobre HC-2 y HC-3,** lo que tienen los dos lados. `id1-i2` cubre de HC-1 a HC-4 (`SALIDA-I2.md`). Sus filas de HC-1 y HC-4 van «sin par en C».
- **Medidas.** C sale de `Cadena-1` a `Cadena-3` (1153, d. 15). Implement: 1.340 s; converge: 3 vueltas (2 en E1, 1 en el cambio). B sale de las notas de la 1156. B no se instrumentó: la tabla lo declara y no concluye cuál es más rápido.
- **El orden.** B (1156) y C (1153) son fases y agentes distintos: la premisa de `NI` §5.3 («la misma persona hace B y después C») no rige. El orden se declara como fue.
- **¿C leyó a B?** Busqué `ID-1`, `Integracion/` e `id1-i` en las 20 sesiones de EJ-N8.8, 8.9 y 8.17 (`grep -il`): ningún archivo. Es una búsqueda estrecha: EJ-N8.5 a 8.7 no tienen `sesiones/` en `RG/`. PdC-6 la amplía.

## 3. Cuándo entran `i4` e `i5` (d. 1)

- La ventana de la base es hoy de 20:25 a 22:10: `infra.tarea_fase` 1158 (refechada a las 20:2x; la de 17:15 a 19:00 ya no rige). El tope es de 2.463 ktok y no se amplía.
- `id2c-i4` empieza sólo si, al etiquetar `i3`:
  - la hora más el reloj medido de `i3` no pasa de las 21:25. Eso deja 45 min a los puntos 4 a 6: es un supuesto, SIN MEDIR;
  - el consumo de la fase deja lugar para ese mismo gasto.
- `i5`, con la misma regla, después de `i4`. Si no entran: A CONSTRUIR.
- **Referencia:** en la 1153, de la 2.ª vuelta de clarify al converge 2 se sumaron 3.421 s, unos 57 min (`Cadena-2` y `Cadena-3`), sin contar specify ni la 1.ª vuelta de clarify. Lo esperable: `i4` e `i5`, A CONSTRUIR.

## 4. Errata y lo que deja

- Sumé seis filas a `ERR` §2: tres de `ART` §7 (con `PLAN` §5.6) y tres de `NI` §5.
- El enlace de B con `id1-i3` a `id1-i5` es de la 1328.
- U-N8.1 → EJ-N8.10 y U-N1.5 → EJ-N1.16 son de la 1163 (d. 7).
