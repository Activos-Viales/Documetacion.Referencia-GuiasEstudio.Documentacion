Método: mesa de escritura (carta 019 §2.3; despacho 1144), fase 1144 · 2026-12-09 · voces V-NET, V-EDM, V-ACA, V-NOV

# U-N1.0 · escritura

**Caracteres (`wc -m`):** apertura 2.199; T-N1.0.1 10.413; T-N1.0.2 19.006; total 31.618. El trazado estimaba 12.000 (SIN MEDIR): 2,6 veces. Pesan la tabla del inventario (19 filas con línea) y los ocho bloques de T-N1.0.2. No se recortó (`MOL` M13).

**Lo que `PL` no resolvió:**
1. Un tema «sin pregunta propia: A CONSTRUIR con el material» que no comparte la pregunta de otro tema. T-N1.0.1 abre con «la de cada concepto, en T-N1.0.2», y T-N1.0.2 construye ocho preguntas, que también usa T-N1.1.3.
2. Un ejemplo de otra sección usado sólo como lectura: «EJ-N1.12 y EJ-N1.13 (AC, con `SALIDA.md`; ver U-N1.4 y U-N1.5), como lectura». Remito a la unidad, no al tema, porque esos capítulos se escriben en paralelo.
3. Los ejercicios de un material sin id: van completos en la parte 4 (M4), sin salida y rotulados SIN VERIFICAR (M5).
4. El separador «Parte 1 · Clean y el arranque» no va en el archivo: lo pone la etapa 6.

**Lo que marcó V-NOV:** delegado, atributo, `m` y `_` en los números, árbol de expresión: se definen al usarlos y van al glosario. Si le falta el C# básico: queda «se da por sabido», como deuda del temario, con el enlace a *Get started*. Las dos `=>` quedan como «qué no es» y como pregunta guía.

**Decisiones técnicas (se avisan):**
1. **El inventario es una medida.** Se hizo con `grep` de cada rasgo de `TST` §2.2 sobre EJ-N1.11 a EJ-N1.13 (`RG` `883da15`), más EJ-N2.7 y EJ-N3.3. `struct`, `event` y `delegate` dan 0; `catch` y `this I…` dan 0 en N1. Las líneas se verificaron con `grep -n`.
2. **Dueños.** Interfaces, `record`, constructor privado y `async` quedan en T-N1.1.3 (N1 §4). Excepción frente a resultado queda en T-N1.4.4: aquí va sólo el mecanismo.
3. **Ninguna salida propia.** Todas salen de los `SALIDA.md` de EJ-N1.12 (25 en verde) y EJ-N1.13 (32 en verde, 0 avisos, el rojo del paso 3), o de la captura V08 de Lab-Documentos `19fa5b9`. Que el bacheo no sume rasgos queda SIN VERIFICAR.
4. **Web:** tres páginas de Microsoft Learn abiertas el 2026-12-09, con cita textual: *Lambda expressions*, *Nullable reference types* y *Extension members*. Genéricos y `enum` se anclan al código y a `ARQ:L549` y `L993`.
5. **Equivalencias:** sólo `strictNullChecks` de TypeScript, que cita la página de Microsoft. Con Spring no hay: no se abrió una fuente de Java.
6. **El Plan de Trabajo** se cita textual («Lenguaje y plataforma», `PC:L229`), sin ruta. No hay fuentes privadas: el `grep` de `PC:`, `PV/`, `FPT`, `IDEA`, `KB` y hosts da 0.

**Para la presidencia:** para que los ejercicios tengan salida real, el material necesita un id y una carpeta en `TR` §3. PP-1 sigue abierta: la ficha de T-N1.0.1 sirve para medirla.
