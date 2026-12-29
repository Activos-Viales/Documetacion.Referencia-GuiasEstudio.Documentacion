Método: ejecutor de corridas (carta 039 §2.1; despacho 1328, grupo MAP-b; carta 019 §2.2, §7 y §8)
Fecha-hora: 2026-12-09T21:3x-03:00 · Quién: ejecutor de MAP-b (U-N9.3)

# MAP-b · ejecutor

Lista: `Pendientes-Presidencia-MAP.md`, «Para la 1328» (U-N9.3 y «U-N9.3 a U-N9.5»), más `U-N9.3.aplicacion.md` (hallazgos 2, 4 y 12). No hay otro «pendiente de corrida» en las notas de U-N9.3.

| Pendiente | Estado |
| --- | --- |
| Los dos `CHECK` de T-N9.3.4 sobre la base de EJ-N9.5 | **BLOQUEO, turnos 1479 y 1482**: los dos 20 min en cola (i9dev con carga 23 a 27 de 24 hilos) y cancelados. El texto sigue SIN VERIFICAR (L1636 y la fila de la ficha, L1932); no lo toqué. |
| `.env.example` de EJ-N9.4 con `../../../../` | **Hecho.** Dice «por ejemplo, $HOME/pruebas-mapas.env: cuatro niveles arriba sigue siendo el repositorio». Sincronicé también los `README.md` de EJ-N9.4 (L53-54) y EJ-N9.5 (L55), que daban la misma ruta, con la orden del capítulo (`"$HOME/pruebas-mapas.env"`). |
| La revisión `372f648` en «Dónde» (decisión 2) | **Hecho** en EJ-N9.4 (L90) y EJ-N9.5 (L1137), con la forma «revisión `…`» de las demás guías. Medí con `git ls-tree 372f648` que trae las dos carpetas, y con `git log 372f648..HEAD` que no hay commits posteriores sobre ellas. |

## La corrida de los CHECK

Instrumento: `EJ-N9.5-Capa-Publicada/tests/reglas-del-codigo.sql` (nuevo, sin seguir). Va dentro de una transacción con `ROLLBACK` y no cambia `capa-y-reglas.sql`, que heredan EJ-N5.13 e ID-3. Se corre como administración, después de los pasos 1 y 2 de `correr.sh`. El envoltorio que usé está en el scratchpad: `correr.sh` cortado tras el paso 2, más `admin -f /ej95/tests/reglas-del-codigo.sql`. `correr.sh` no cambió, porque el capítulo lo copia entero.

**Primera versión, con turno 1465 (terminado, 20:47).** Esa versión entraba con `SET ROLE`. Salidas:
- los dos `ALTER TABLE … ADD CONSTRAINT` pasan sobre los datos del paso 2, `00000`; entre esos datos está el tramo sin código que dio de alta el técnico;
- `RN9999005` da `23514`, `CK_Tramos_CodigoFormato`;
- el alta de la aplicación, `RN99980020`/`RN9998`, da `00000`;
- después del `ROLLBACK` la base vuelve a como estaba.

**Lo que no sirvió:** el caso `RN99990050`/`RH0001` y el alta sin código dieron `23502`, NOT NULL en `"AutorDeLaModificacion"`. Con `SET ROLE`, `session_user` sigue siendo `postgres` y el disparador de autor no lo llena. Lo corregí con `SET SESSION AUTHORIZATION` y conté por nombre las dos restricciones después del `ROLLBACK`. Esa versión, la que está en `RG/`, **no corrió**: es la de los turnos 1479 y 1482.

Por eso no pegué nada en `SALIDA.md` ni cambié el texto: el caso del Plan, que es la afirmación central, sigue sin salida. **Para la presidencia o el barrido** (`Cohesion/Corridas-Pendientes.md`): correr `reglas-del-codigo.sql` con un turno prioritario de 2 CPU y 4 GB (unos 2 min). Si confirma, sale el SIN VERIFICAR de L1636 y L1932 y se pega en `SALIDA.md` un paso «3b». Si no se corre antes del commit, el archivo se puede dejar o sacar de `RG/`: no lo cita nada.

## Cierre

`docker ps --filter name=guias-`: 0. No quedan contenedores `guias-ej-n9-5`, envoltorios vivos ni volúmenes míos. No toqué EJ-N9.1 ni EJ-N9.2, que tienen cambios de MAP-a, ni el contenedor `guias-ej-n9-2`: apareció detenido a las 20:48, no era mío y al cierre ya no estaba.
