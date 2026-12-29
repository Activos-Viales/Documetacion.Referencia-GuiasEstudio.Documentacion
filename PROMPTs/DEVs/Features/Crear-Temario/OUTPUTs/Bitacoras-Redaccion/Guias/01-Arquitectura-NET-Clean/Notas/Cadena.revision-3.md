# Cadena, revisión 3 (carta 024 §2, revisor)

**Veredicto: CONFORME.** Tres notas P3; lo de forma ya está corregido.

**Corrida:** turnos 968 (`postgis/postgis:18-3.7`, volumen `guias-rev3-pg` en `/var/lib/postgresql`, ya borrado) y 969 (`sdk:10.0.403`, en la red de la base, `--user` local), 2026-12-09 06:36:24–06:40:11 UTC. Sobre una copia de `RG/` (árbol sobre `8c59f17`, sin commit), montado sólo para lectura.
- **Compilación:** 8 de 8 dan 0 avisos y 0 errores, y `Ejemplos.sln` también.
- **Pruebas sin base / con base**, todas en verde. Coinciden con el constructor:

  | 1.11 | 1.12 | 1.13 | 2.7 | 2.14 | 2.15 | 3.3 | 3.16 |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | 5 / 5 | 25 / 25 | 32 / 32 | 60 / 67 | 66 / 74 | 13 / 13 | 72 / 102 | 74 / 112 |

- **`Ejemplos.sln`** (sin base): 347 pruebas en verde y 83 ignoradas, en 29 proyectos.
- **`has-pending-model-changes`:** sin cambios en 2.7, 3.3 y 3.16.

**El panel:**
- Los siete pasos lo llevan, con una sola referencia: Panel → Contracts.
- Está en cada `.slnx` (1) y en `Ejemplos.sln` (7).
- El de 1.11 es idéntico al de `f741df5` (`diff -r`).
- Los otros seis son idénticos al de 1.11 una vez normalizado el prefijo.
- EJ-N2.15 no lo lleva.

**Las validaciones** (`CDE` §4.3). Rompí cada regla en una copia de 3.16, con base, y las pruebas quedaron en rojo las tres veces:
- **Sin `RevisarPrecision`:** fallan 4 pruebas de dominio, 2 del alta y 2 de la API. La API responde 500.
- **La consulta sin `Trim().ToUpperInvariant()`:** fallan los 2 casos de `?ruta=` (`rn9999` y `%20RN9999%20`).
- **`[Required]` de vuelta en `Codigo`:** los 2 casos sin código dan 400 en vez de 422.

**`RG/` sin bitácora:** `grep` de turnos, fases, ids P-/K-, presidencia, piloto, etapa 0, mesa, carta, ramas y hosts en todo `RG/`: 0 resultados tras el hallazgo 1.

## Hallazgos

1. **P3 · forma · corregido en `RG/`:**
   - `EJ-N6.3/SALIDA.md:17` y `EJ-N6.6/SALIDA.md:24` nombraban la rama interna `construccion/base-tecnica`: queda sólo el commit `79d501f`.
   - `Directory.Packages.props:63-64` y `:77` decían «la corrida de la mesa de escritura»: ahora dicen «sólo con una corrida que la(s) pruebe», la regla de la cabecera del archivo.

   La salida capturada no se tocó.
2. **P3 · `CDE` · para su dueño.** La nota del constructor dice que `CDE` §4.3, «Código», dice «contrato». No es así: ya dice «caso de uso». Ahora el código coincide con él (422; el hallazgo 5 de la revisión 2 queda resuelto por el código). Lo que sí sigue atrasado en `CDE`:
   - L169, «`pavimentada` se rechaza (SIN VERIFICAR)»: está medido, da 400;
   - §8 L314, el número que excede la precisión: está medido (22003 y redondeo sin aviso) y ahora lo frena el dominio con 422.
3. **P3 · para la mesa.** El bacheo tiene precisión 9,3 en la progresiva y 7,2 en el área, y el dominio no la valida. No hay alta de bacheo por la API, así que hoy no llega un 500; si una guía la suma, necesita la misma regla. Además, el alta pregunta por la ruta antes de crear el `Tramo`: con una ruta que no existe y una progresiva inválida, el 422 nombra la ruta. T-N3.1.3 puede mostrarlo como orden de las reglas.

**SIN VERIFICAR:** el digest de PostGIS no se volvió a medir, porque del host sólo puedo leer `docker version`.

**Del host:** sólo `docker run` con turno, `docker inspect` de mi contenedor, `docker volume rm guias-rev3-pg` (mío) y `cerrar_turno(968)`. El guion se cortó al parar la base, y lo cerré a mano.
