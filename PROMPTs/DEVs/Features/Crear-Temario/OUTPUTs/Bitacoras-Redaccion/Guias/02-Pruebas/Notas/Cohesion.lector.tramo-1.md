# Cohesión · lector · guía 2, tramo 1 de 3 (U-N5.1, U-N5.2, U-N5.3) · 1163 · 2026-12-10

Leído como el pasante. Remisiones: `grep -rn 'id="<id>"' BR/Guias/ BR/01-Marco-De-Referencia/` sobre cada `](#id)`: todas resuelven. V1 (fuera de comentarios): 0.

| Tipo | Lugar | Cita | Propuesta |
| --- | --- | --- | --- |
| REP | U-N5.1:L527-L578 | órdenes `docker run` de EJ-N1.17 y salidas de los pasos 5, 6 y 9 | Las mismas están en U-N1.9:L503-L546 (T-N1.9.2). Una sola copia: T-N5.1.4 deja «Se lee así» y la tabla de la actividad, y remite a T-N1.9.2 para órdenes y salidas (o al revés; A LA PRESIDENCIA) |
| REP | U-N5.1:L486 / L578 | «esta sección es dueña de la explicación» / «Por qué el esquema clásico obliga a eso lo explica la guía 1» | Se contradicen. `PLAN` §4.2 hace dueña a T-N5.1.4: L578 dice «la corrida está en T-N1.9.2» |
| VOC | U-N5.2:L311, L388; L483, L524; U-N5.3:L25, L86, L552 | «EJ-N1.13 (E, guía 1…)», «EJ-N3.12 (E…)», «EJ-N3.3 (E, guía 1…)», ídem N3.16, N3.15 y N3.11 | En la guía 1 son AC (U-N1.5:L24; U-N3.1:L154, L1022). Decisión 1: «EJ-N3.3 (AC, guía 1)» |
| VOC | U-N5.1:L25, L86, L460, L525 | «EJ-N1.13 (AC de la guía 1, construido y corrido el 2026-12-09, con `SALIDA.md`…)» | «EJ-N1.13 (AC, guía 1)» (decisión 1) |
| REM | U-N5.3:L18 | «levantar un contenedor con `docker run` … complemento de Entorno, U-N6.1» | U-N6.1 es «Git y ramas cortas»: va U-N6.2, como en U-N5.2:L16 |
| NE | U-N5.1:L145, L284 | «Su código, su revisión y su salida se presentan en T-N5.2.1» | U-N5.2:L245 no muestra código ni salida (SIN VERIFICAR). Decir «sus casos se comentan en T-N5.2.1» |
| VOC | U-N5.1:L196, L665 / U-N5.2:L306, L478; U-N5.3:L654 | `PAN` en `19fa5b9` / en `82b2fe1` | Una sola revisión en la guía; si cambia, verificar las líneas citadas de `PAN` |
| VOC | U-N5.3:L65 | «**Falla provocada:** un cambio hecho a propósito…» | Se usa desde U-N5.2:L73 y L195. Definir en T-N5.2.1, parte 2 («¿Cómo sé que mi prueba prueba algo?») |
| PAR | U-N5.1:L213; U-N5.2:L36, L355; U-N5.3:L33 · U-N5.1:L43; U-N5.2:L42; U-N5.3:L41 · U-N5.1:L6; U-N5.2:L8 | «sistema bajo prueba (SUT)» ×4; «`PAN` … en adelante» ×3; la glosa de «PPS» ×2 | En un documento, una vez (U-N5.1) y al glosario |
| VOC | U-N5.2:L8, L17; U-N5.3:L8, L17 | «`Marco-De-Referencia.md`, secciones 2 y 3», «`Caso-De-Estudio.md` (§3.2 y §6)» | U-N5.1 enlaza (`#mr-…`, `#cde-…`). Igual aquí, para que el armador reescriba |
| PAR | U-N5.3:L253-L406 (T-N5.3.1, 45.984) | `AltaYConsultaTests.cs`, «completo», 15 pruebas | La salida muestra 3 (L439-L466). Dejar `ApiConBase.cs` entero (L125: «el archivo que enseña este tema»), y de éste, 3 pruebas y la ruta en `RG/`. Que el crítico pese M4 |
| NE | U-N5.1:L10, L78; U-N5.2:L382 · U-N5.1:L513 · U-N5.1:L629 · U-N5.2:L503 | «MAUI» · «ViewModel» · «la serie E2E» · «nivel 4» | Glosar en media línea |

## PEND (`Notas/Pendientes-Presidencia-G2.md`)

- 1149, rótulos de T-N5.1.3: **vigente**. U-N5.1:L358, L364, L370 («**La pirámide.**», «**El trofeo.**», «**En qué coinciden.**»); L356: «Este tema no tiene pregunta propia».
- 1149, «prueba» para el método (U-N5.6 H4): **vigente**. U-N5.1:L37: «Un **caso de prueba** es un método marcado como prueba»; también el diagrama, L62. Decir «Una **prueba** es…» y dejar «caso» para el `TC-`.
- 1149, secciones de más de 30.000: aquí sólo T-N5.3.1. Sin paráfrasis (fila PAR).
- 1149, marca única: **vigente** (filas VOC). Fila E1/HC-8: fuera del tramo.
- 1149, dec. 4, T-N5.2.2 en orden: **hecho**. U-N5.2:L323-L357 va así: doble, stub, fake, spy, mock y cómo se elige. Sólo repite «SUT» (L355).
- 1221, «EJ-N5.7 A CONSTRUIR» en T-N5.1.1: **ya no aplica**. U-N5.1:L25 dice «(AC, con `SALIDA.md`)».

## Los tres más graves

1. Dos dueños de la comparación de EJ-N1.17, con texto que se contradice (U-N5.1:L486 frente a L578; U-N1.9:L503-L546).
2. Marca «E» en ejemplos que son AC en la guía 1 (siete lugares de U-N5.2 y U-N5.3).
3. Remisión a U-N6.1 para los contenedores (U-N5.3:L18).
