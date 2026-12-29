| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador ENM-A (carta `EXP/evidencia/027`) |
| Corrige | — |
| Secciones leídas | ENM-A entero; carta 026 §1–§4 (ENM-A); folio 011 §1–§5; folio 002 §4–§5; `DEV` L52, L75–L135, L148–L170, L224–L250, L276–L281, L317, L399–L405, L420–L431, L554–L666 (lo pertinente); N10 §5; `ART` §0 y las líneas citadas |

# Refutación de ENM-A: Clean frente a vista/servicio/DAL, la E2E y las pruebas por línea

## Índice

1. [Hallazgos](#1-hallazgos)
2. [Anclas verificadas](#2-anclas-verificadas)
3. [Lo que revisé y está bien](#3-lo-que-revisé-y-está-bien)

## 1. Hallazgos

**H-ENM-A.1 · P1 · La apertura de U-N1.9 pide algo que el novato todavía no puede hacer.**
- Ancla E2: el objetivo es «Escribir el alta de un tramo en el esquema clásico» con `Pages/`, `Services/`, `Data/` y `Models/`, y la clase que «mapea el ORM». Su único prerrequisito es U-N1.0. U-N1.0 es «POO, genéricos, LINQ, `async`/`await`, records» (`ART:L437`). El ORM es de U-N2.1 (`ART:L481`), la página de U-N4.1 (`ART:L646`) y la prueba, de la guía 2 (T-N5.1.x).
- La apertura usa «ORM», «DTO», «Entity», «doble» y «probar la regla» sin definirlos. NOV-1 sólo define DAL, BLL y capa. Eso contradice `DEV:L117`.
- Impacto: un orden que rompe una dependencia (folio 002 §4, P1). Quien escriba la guía tendría que decidir si la apertura enseña EF Core y Blazor.
- Dirección: que la apertura **lea y anote** EJ-N1.17 ya dado, sin escribirlo; que la escritura y la reescritura pasen al cierre. Los términos se definen o se postergan, cada uno con su dueño.

**H-ENM-A.2 · P1 · El cierre esencial de la guía 1 depende de la guía 3 y no declara la apertura.**
- Ancla E2: «Cierre (T-N1.9.3, T-N1.9.4): U-N1.4, U-N1.5 y U-N7.4». U-N7.4 es de la guía 3, y la guía 3 «Construye la arquitectura de la guía 1» (`DEV:L170`).
- T-N1.9.4 traduce EJ-N1.17, que es de la apertura, pero T-N1.9.1 y T-N1.9.2 no figuran como prerrequisitos.
- Impacto: la guía 1, leída completa (regla 7), remite hacia adelante a la guía 3 en un tema esencial. La propuesta [MC] de `DEV:L88` era una **entrada de consulta** que cruza las guías, no un prerrequisito.
- Dirección: U-N7.4 queda como remisión de una línea (`DEV:L402`) y A4 sigue siendo el recorrido de consulta. La apertura se declara como prerrequisito del cierre.

**H-ENM-A.3 · P2 · La marca de la apertura no coincide con el lugar que se le da.**
- Ancla E2: la marca es «sin fuente en el Plan», pero A3 la pone en la fila T3, «hasta 32 h», de la ruta de la PPS (`ART:L302`). Además es la base material del cierre esencial.
- N10 §5.4 dice: «Un fundamento que el Plan exige nunca va como opcional: si sin él no se puede hacer lo esencial, es esencial».
- Las 32 h no se vuelven a medir con los temas que se suman.
- Dirección: marcarla esencial por N10 §5.4, con su ancla, o sacarla de T3. Declarar el efecto sobre las horas.

**H-ENM-A.4 · P2 · EF Core aparece como decisión cerrada, y quien pidió la dejó abierta.**
- Ancla E2: el desacuerdo 3 y el §5 dicen «decisión avisada sin objeción (`DEV:L93`, `DEV:L99`)». Pero en `DEV:L95` quien pidió escribió «Tampoco deberían tener vencimiento», y `DEV:L97` [MC] agrega «para que no las tome como aceptadas. Quedan abiertas».
- Las dos anclas citadas son de [MC] o de resumen, y la que la deja abierta se omite.
- Impacto: no se presenta como dicho del PO, así que no es P0. Sí da por cerrado lo que sigue abierto, y P-ENM-A.1 depende de eso.
- Dirección: declarar EF Core como decisión avisada y abierta hasta la revisión de la mañana (`DEV:L95`, `L97`), y atar P-ENM-A.1 a esa revisión.

**H-ENM-A.5 · P2 · Una propuesta [MC] adoptada sin evaluar.**
- Ancla E2: B6 funda la regla de la categoría en `DEV:L431`. Esa línea pertenece al bloque «**[MC]** Para verlos en Windows con Visual Studio» (`DEV:L427`), que trata `Ejemplos.sln` y es pieza de ENM-C.
- `DEV:L431` no está entre M1 y M10 del §4.
- Dirección: evaluarla en el §4, con decisión y motivo, o remitirla a ENM-C.

**H-ENM-A.6 · P2 · Quedaron «SIN VERIFICAR» versiones que se podían verificar, y algunas cambian de versión mayor.**
- Contraejemplo E3, con las páginas NuGet abiertas el 2026-12-08:
  - NUnit: «NUnit 5.0.0», «Last updated 9/27/2026». El laboratorio usa 4.3.2.
  - Microsoft.AspNetCore.Mvc.Testing: «11.0.0», «Last updated 11/10/2026». El laboratorio usa 10.0.11, y el stack es .NET 10 (`ART:L85`).
  - bunit: «2.15.2», «Last updated 11/10/2026».
- EF Core, PostgreSQL y PostGIS se nombran sin versión y sin marca. `ART` sí declara «EF Core 10: SIN VERIFICAR» (`ART:L490`).
- Impacto: la restricción 9 del folio 011 admite «SIN VERIFICAR» sólo cuando la versión no se encuentra. Los saltos de NUnit 5 y de .NET 11 son una decisión que la guía 2 tendría que volver a tomar.
- Dirección: completar B8 con la URL y la fecha. Dejar declarado el salto de versión mayor para `Directory.Packages.props`, que es de ENM-C. EF Core remite a la línea de N2 que fija su versión.

**H-ENM-A.7 · P2 · T-N5.1.4 y T-N5.5.4 no tienen todos los campos de N10 §5.2.**
- Ancla E2: N10 §5.2 pide, por tema, contenidos con «qué es, qué problema resuelve y qué no es», al menos dos preguntas guía, metodología y ejemplos. Las dos tablas tienen la columna «qué es · qué no es», sin preguntas guía. T-N5.5.4 no tiene `EJ`, y T-N5.1.4 sólo tiene la metodología de B5.
- El prerrequisito de U-N5.1 sigue siendo U-N1.2 (`ART:L692`), pero T-N5.1.4 usa el repositorio como puerto (U-N1.3, U-N1.5) y el puente con T-N1.9.2.
- Dirección: completar los campos y actualizar los prerrequisitos de U-N5.1, o llevar T-N5.1.4 a una unidad que ya los tenga.

**H-ENM-A.8 · P2 · Dos citas no dicen lo que el documento les atribuye.**
- Ancla E2, `ARQ:L2272`: el documento la usa para afirmar «una clase plana de `Models/` que es a la vez transporte, modelo de la tabla y objeto del negocio». La línea dice: «clases planas en `Models/`, un servicio por concepto y **DTOs para lo que viaja**». Contradice la parte del transporte.
- Ancla E2, `MS`: la P4, «Business logic is scattered between the Models and Services folders», está en la sección «All-in-one applications» y no en «Traditional "N-Layer"». T-N1.9.1, en cambio, define el esquema como las tres capas de N-Layer.
- Dirección: anclar lo del transporte en `ARQ:L2346`, que habla de la Entity en la pantalla, o retirarlo. Atribuir P4 al monolito de un solo proyecto y explicar cómo se relaciona con el esquema vista/servicio/DAL.

**H-ENM-A.9 · P3 · Ancla corrida.**
- Ancla E1: `sed -n 838p ART` da una línea vacía. La lista «A CONSTRUIR (62)» está en `ART:L837`. El documento cita L838 en B3 y en el §3.3.
- Dirección: corregir a `ART:L837`.

**H-ENM-A.10 · P3 · Un nombre inventado sin marca.**
- Ancla E1: `grep -n 'TramoService'` da sólo la L103, la evaluación de U-N1.9. `TramoService.Guardar` no sale de ninguna fuente y no lleva «ILUSTRATIVO» (`grep -c` da 0), que exige la carta 026, regla 1.
- Dirección: marcarlo ILUSTRATIVO o atarlo a EJ-N1.17.

**H-ENM-A.11 · P3 · Temas con dueño ajeno, y una solución más chica.**
- Ancla E2:
  - T-N1.9.2 y T-N5.1.4 explican los dos el mismo `PAN:L592`.
  - T-N5.5.4, con «esperar la interactividad» y «aislar el estado que vive en el servidor», se cruza con U-N4.1, «qué pasa si se corta el circuito» (`ART:L646`), y no remite a ella.
  - La tabla de T-N1.9.3 ubica Request/Response (N3) y ViewModel (N4) sin remitir a sus dueños (`DEV:L279`).
  - EJ-N5.15 repite EJ-N1.17, cuya descripción ya dice «la prueba de la regla necesita base», junto con EJ-N1.13.
- Dirección:
  - T-N5.1.4 es dueño del tema y T-N1.9.2 lo nombra en una línea.
  - Las remisiones a U-N4.1, N3 y N4 se agregan.
  - En vez de crear EJ-N5.15, se capturan las dos salidas en EJ-N1.17 y en EJ-N1.13, con lo que el catálogo pasa a 129 y 64.

## 2. Anclas verificadas

| Grupo | Anclas | Resultado |
| --- | --- | --- |
| `ARQ` | L76, L415, L423, L531, L2111, L2238–L2240, L2272, L2277–L2280, L2346, L2352, §7.1 (L2113) | 10 de 11; L2272 no sostiene (H-8) |
| `PAN` | L572–L577, L592, L594, L1030 | 4 de 4 |
| `KB-CADM` y `KB-DTN` | CADM L7, L180, L249; DTN L94 («Una propiedad por columna, mismo nombre SQL») y L176 | 5 de 5 |
| `E2G/`, `LE-IDX07` | IDX07:L15; Beginner §6.1 L623, §7.3 L836, §7.6 L986, §8.4 L1296; Mapa:L94; `doc_id` de E2E-00 a E2E-04; «De qué va», «Para quién» y «Qué deja» en los 11 documentos y los 3 de `Test-Guide/`; `PruebaE2E` 1 frente a 20 y `ServidorDeLaAplicacion` 1 frente a 23 | 9 de 9 |
| Plan | `PC:L230`, `L233`, `L237`; `PA:L239` | 4 de 4 |
| Núcleos | N1 L97, L169; N5 L14, L77, L78–L80, L224 | 6 de 6 |
| `ART` | L302, L304, L331, L432, L444, L451, L453, L464, L566, L692, L695, L696, L699, L713–L715, L722, L723, L726, L821, L827, L838 | 19 de 20; L838 vacía (H-9) |
| `DEV` | L83, L93–L99, L117, L125, L127–L134, L152, L168, L228–L236, L239–L240, L242–L244, L248, L279, L317, L401–L403, L431, L567, L581, L648 | 16 de 18; L93–L99 omite L95 y L97 (H-4); L431 es [MC] sin evaluar (H-5) |
| Comandos E1 | `grep -c` de los 11 IDs nuevos y de DAL, MVC y `E2E-Guide` en `ART` y en N1 (todos 0); `ls` de `LAB/capturas/L06-todo-junto.txt` y `L07-separado.txt` (existen; L06 compila, L07 falla con CS0234); `ls` de `E2G/` (11 `.md`) y de la copia vieja (2); `PackageReference` en `LE/tests` (Sqlite 10.0.11, Playwright 1.62.0, NUnit 4.3.2, Mvc.Testing 10.0.11, sin Npgsql), `git log -1` de `59399ba`; `git grep bunit 1f02f40` da 2.15.2; `Testing/E2E-Guide` sin `WebBlazor-Guides` da 0 | 5 de 5 |
| URL del documento | `MS` (`updated_at: 2026-12-04T13:13`; las 10 citas son literales); Playwright.NUnit 1.65.2, «Last updated 12/1/2026»; Testcontainers.PostgreSql 4.17.0, «Last updated 11/16/2026», sin mención de PostGIS | 3 de 3 (en `MS`, la sección de P4 es otra: H-8) |
| URL propias (E3) | NuGet NUnit, bunit y Microsoft.AspNetCore.Mvc.Testing | contraejemplos de H-6 |

Total: 85 anclas del documento abiertas o ejecutadas; sostienen 81. Además, 3 URL propias.

## 3. Lo que revisé y está bien

1. **Lo que pidió quien pidió quedó aplicado:** D1 a D4, con su dictado literal en el anexo B (`DEV:L567`, `L581`, `L648`). Ninguna propuesta [MC] se presenta como decisión de quien pidió, y las tres preguntas de `DEV:L131-L133` van rotuladas [MC].
2. **La copia vigente de la serie E2E está bien probada:** los conteos de B4, los 11 documentos y la cita de `LE-IDX07:L15` coinciden con mis comandos.
3. **Las cuentas del catálogo cierran:** 126 → 130 ejemplos, 62 → 65 A CONSTRUIR y 191 → 197 temas, sobre `ART:L821` y L411, con los IDs nuevos sin colisión.

Sigue: aplicación · aplicador ENM-A
