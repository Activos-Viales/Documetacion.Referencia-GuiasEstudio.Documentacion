Método: mesa de escritura (carta 019 §2.3; despacho 1144), fase 1144 · 2026-12-09 · voces V-NET, V-EDM, V-ACA, V-NOV

# U-N1.5 (cap. 9) · escritura

**Caracteres (`wc -m`):** apertura 2.768; T-N1.5.1 16.147; T-N1.5.2 13.603; T-N1.5.3 19.482; T-N1.5.4 10.588; total 62.588. `TR` §3 estimaba 24.000 (SIN MEDIR): 2,6 veces, por el código completo (M4) y la salida del rojo. No se recortó (carta 019 §5).

**Lo que `PL` no resolvió:**
1. El estado de un AC ya corrido: «AC; construido y corrido el 2026-12-09, con `SALIDA.md`», como U-N6.2.
2. Un ejemplo de otro capítulo usado como prueba (EJ-N3.3, paso 8: sin la regla de la ruta, 500 y 23503) va en prosa, con ruta, sin entrar a la cabecera.
3. El modelo `RegistrarPedido` (`ARQ` §4.10, V02) no tiene id EJ: se cita como fuente compilada y capturada.
4. En T-N1.5.2, que no tiene pregunta propia, sumé el bloque de la unidad de trabajo con la pregunta guía de la unidad (N1 §4: «¿Dónde se confirma la escritura?»), que no es inventada.
5. El Plan (`PA:L239`, `PC:L230`, `PC:L237`) va citado en el texto y no en «Fuentes», que lista sólo lo público.

**V-NOV marcó:** `record`, `CancellationToken`, puerto y adaptador, doble, *fake*/*stub*/*mock*, agregado, proyecto de pruebas, NUnit frente a xUnit (`[Test]` y `[Fact]`), unidad de trabajo y ADR. Cada uno se define donde aparece por primera vez y va al glosario común. «Qué regla va en el handler» chocaba con el «no decide reglas» de `ARQ`: lo aclaran la extensión 2a (`ARQ` L1505) y la frase de Martin.

**Decisiones técnicas que se avisan:**
1. **T-N1.5.4:** el alta del bacheo va como fragmento ILUSTRATIVO no compilado, SIN VERIFICAR, porque HC-5 dice A CONSTRUIR. Usa nombres reales de EJ-N2.14 (`Bacheo.Crear(tramo, …)`, `GetByIdAsync`). `IBacheoRepository` es hipotético y así se rotula.
2. **EJ-N1.5** lleva el estado «E: SDK 10.0.400» y no se repitió. **La nota del ejecutor se equivoca:** L11 da 3 y 2 en verde con código 0. La falla con código 1 es L12, una prueba por proyecto. El texto sigue a las capturas.
3. El paso 3 de EJ-N1.13 corre sólo el proyecto de `Application`. No se afirma nada de Domain en el rojo.
4. **Criterio de esta guía:** dónde va cada puerto, como en EJ-N1.13. `ITramoRepository` va en Domain; `IConsultaDeRutas` e `IUnidadDeTrabajo`, en Application. Martin 2017 queda SIN VERIFICAR (`ARQ` lo cita sin texto literal).
5. **Fuentes web abiertas el 2026-12-09,** con cita textual:
   - Fowler, *Repository* y *Unit of Work*;
   - Martin 2012;
   - Microsoft Learn, *Best practices for writing unit tests*;
   - Spring Data Commons 4.2.0, *Working with Spring Data Repositories*. Es la única equivalencia, con Spring (regla 4); React no aplica.

**Para otros:**
- Remisiones con `<!-- etapa 6 -->`: `#u-n5-2`, `#u-n5-4`, `#u-n7-3`, `#u-n6-2`, `#u-n2-1`, `#u-n2-7`, `#u-n3-1`, `#u-n3-6` y `#t-n3-1-5`. El ancla `#u-n1-9-cierre` sigue `PL` §11.1.
- La carrera de dos altas con el mismo código (23505) está SIN MEDIR en EJ-N3.3; se nombra como límite.
