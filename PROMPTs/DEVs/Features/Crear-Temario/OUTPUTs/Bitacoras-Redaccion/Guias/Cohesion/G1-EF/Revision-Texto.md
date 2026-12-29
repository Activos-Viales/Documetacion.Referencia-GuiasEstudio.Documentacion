# G1-EF · revisión del texto y la cohesión (rev-texto) · 17/12/2026 06:23

**Veredicto: CONFORME CON OBSERVACIONES.** P0: 0 · P1: 3 · P2: 9. Se revisó la revisión `c0919ba` (diff contra `5ae745b`, 51 archivos), nunca el árbol de trabajo. `P2` = `Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md` en `c0919ba`. No corregí nada.

## Lo comprobado

- **Fuentes (punto 1).** Bajé las 19 páginas citadas (Microsoft Learn, PostgreSQL 18, Npgsql) y busqué cada cita literal: **91 fragmentos, 91 presentes**. Las que llevan versión: «Returning unmapped types from SqlQuery was introduced in EF Core 8.0» (sql-queries), el mapeo de `SaveChanges` a procedimientos en «What's New in EF Core 7.0» con «does not imply that stored procedures are recommended», y Npgsql 7.0: «PostgreSQL 14 or above is required to use this feature (for output parameters)». *SQL Queries* figura actualizada el 2026-11-04, como dice el tema. `IgnoreChanges` no aparece en *Managing Migrations* ni en *port-code*, como afirma T-N2.8.5. Model First y la tercera estrategia van como su fuente; «camino mixto» se declara nombre de la guía.
- **Anclas a los ejemplos.** Unas 60 referencias `archivo:L` de los tres temas y del anexo, contra `SALIDA.md` y el código de EJ-N2.15, EJ-N2.17 y EJ-N2.19 en `c0919ba`: coinciden, salvo lo de abajo.
- **Coherencia (punto 2).** U-N2.3 (`P2:L3427`, `L3891`), T-N2.8.2 (`L4435`, `L4453`, `L4545`, `L4569`) y U-N2.9 (`L7595`, `L8143`, `L8300`, `L8340`) ubican las estrategias sin contradecir que en el caso manda la migración. La regla del dominio queda en el código (`L3221`, `L3378`) y la remisión a la tabla de tres lugares de T-N2.9.3 existe. Ningún ejemplo arma SQL con un dato de afuera, salvo INY, que es la falla provocada.
- **Forma (punto 3).** Las siete partes, la marca y «¿Cuándo no aplica?» al final, en los tres. `V7_largo.py` sobre `c0919ba`: VERDE, 0 rojos; U-N2.7 1,0154 y U-N2.8 1,0051 de RG sobre BR.
- **Cohesión (punto 4).** Temario (artefacto y público): 98 unidades y 347 temas por ids únicos, N2 34; `traces` de la guía 1, 127. Filas 14 y 15 del anexo, contra `Fila14EntidadSinClave.cs`, `Fila15FuncionMapeada.cs` y `SALIDA.md` L2000-L2011, L2071-L2078, L2094-L2095: coinciden. CON-11 y CON-12 enlazan a sus dueños. LG-01.def: 2.2.2, 127 temas.
- **Lo público (punto 5).** `V1_bitacora.py` y `V2_privados.py` sobre los 49 archivos de la ampliación: VERDE, 0 hallazgos en las cinco clases. Un grep propio (rutas, IP, hosts, marcas de decisión) sólo da `localhost`, `127.0.0.1` y la clave de muestra de los vecinos. Los json fueron al scratchpad; `verificar/salida/` no se tocó.
- **Armado (punto 6).** 15 párrafos de `P2` (temas nuevos y cohesión) idénticos a su línea en `U-N2.2`, `U-N2.3`, `U-N2.7`, `U-N2.8` y `U-N2.9` de las fuentes de redacción.

## P1 (antes de publicar)

1. **El aviso EF1002: T-N2.7.6 contradice a T-N2.2.2.** `P2:L3244` dice que si el analizador avisa ante un `…Raw` con texto interpolado queda SIN VERIFICAR, y titula el «Qué no es» como «una protección del compilador». `P2:L2162` (T-N2.2.2) ya lo enseña medido: «el analizador de EF Core avisa (EF1002), y el archivo lo apaga con `#pragma warning disable EF1002`» (`Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/tests/…/ConBase/GeometriaTests.cs` L13-L15). El CHANGELOG (L10) nombra EF1002 como no verificado. **Dirección:** en el bloque (b), remitir a T-N2.2.2: con texto interpolado en `ExecuteSqlRawAsync` el analizador avisa (medido allí); con `+` no avisó (INY, `SALIDA.md` L246); sólo `FromSqlRaw` interpolado queda sin correr. Ajustar el antipatrón (`L3384`) y el CHANGELOG.
2. **T-N2.8.5 cita el paso 8d como «antes de la reposición».** `P2:L5130`: «los dos dieron verde en EJ-N2.19 antes de la reposición (pasos 6 y 8d, `SALIDA.md:L710`-`L716` y `L936`-`L942`)». En `EJ-N2.19/SALIDA.md` la reposición es el 8c (L867) y el 8d viene después (L922). La afirmación se sostiene con el paso 6; el 8d muestra que tampoco cambian después. **Dirección:** «antes y después de la reposición».
3. **Glosario, «SQL interpolado» (`Anexos/Glosario.md:L468`):** dice que el texto de las variantes `…Raw` llega «a la base con el valor adentro». La fuente muestra lo contrario para el valor: `FromSqlRaw($"SELECT * FROM [Blogs] WHERE {columnName} = @columnValue", columnValue)`, con un `SqlParameter` (*SQL Queries*, «Dynamic SQL and parameters»). El capítulo (`P2:L3242`) lo dice bien. **Dirección:** limitar el «No es» al texto armado con un valor adentro.

## P2 (mejoras)

1. **Largo:** T-N2.7.6 mide 28.502 caracteres, fuera de la banda 11.000–26.000 de V7 (alarma, no rojo; no llega a 30.000). T-N2.8.4, 25.701; T-N2.8.5, 19.895.
2. **Forma de T-N2.7.6:** sus bloques llevan «(a)» a «(d)» (`L3227`, `L3238`, `L3246`, `L3270`), que ningún vecino usa; la pregunta (d) nombra «entidad sin clave» y `SqlQuery<T>`, los términos que define; «**Fuentes** (todas consultadas…)» (`L3417`) en vez de «**Fuentes.**».
3. `P2:L3352`: «17 de 17» y «siguen 15 de 15» sin decir que 15 son los casos de la prueba de migración y modelo (`EJ-N2.15/SALIDA.md` L1857).
4. **CHANGELOG L10:** lista cinco SIN VERIFICAR; el capítulo tiene dos más: la forma 2 de P-OUT (`L3344`) y la causa de que el *scaffold* no lea el `CHECK` (`L4977`). O se suman, o no se presenta como lista cerrada.
5. **`EJ-N2.15/SALIDA.md`:** la tabla (L1860-L1863: 28 Rojo 4, 29 Repuesto, 30, 31) y los títulos (L2173 «28. Repuesto», L2178 «29», L2203 «30», L2223 «28. Rojo 4») numeran distinto; el anexo (`Anexo-Mapeos-EF-Core.md:L59`, «pasos 22 y 28») sigue los títulos.
6. `P2:L5254`: «Se insertan las tablas del historial a mano»; es la fila del historial.
7. **`EJ-N2.19/SALIDA.md` L776 y L945:** `database update --connection "Host=…;Password=…"` escribe la cadena en la orden, lo que T-N2.8.4 marca como malo (`L5054`). Conviene la variable, o decir por qué no.
8. **Glosario L374:** «en PostgreSQL, `INOUT`»; la tabla del tema dice «`INOUT` u `OUT`» (`L3402`).
9. La deducción «vaciar `Up` deja sin tablas a una base nueva» va como «no se corrió» en `L5122`, pero como hecho en el criterio (`L5253`) y en la fila del temario.

## Fuera de alcance, para la presidencia

- `Bitacoras-Redaccion/Guias/01-Arquitectura-NET-Clean/` figura sin seguimiento (`??`) en el repositorio de documentación.
- V9 sigue con la lista fija CON-4 a CON-10 (ya lo anota `1828/Verificacion.md`).

## Lo que no revisé

Las láminas (svg y png), el código de EJ-N2.19 más allá de lo citado y la correspondencia de `Fuentes.md` renglón por renglón. No corrí ningún ejemplo. La revisión es completa en sus seis puntos; no hay informe parcial.
