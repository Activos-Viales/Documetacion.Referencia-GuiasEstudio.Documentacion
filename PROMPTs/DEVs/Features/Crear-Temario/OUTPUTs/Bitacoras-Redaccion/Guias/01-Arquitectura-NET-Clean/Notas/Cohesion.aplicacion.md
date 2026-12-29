# Cohesión · aplicador · guía 1 (1163) · 2026-12-10

Filas A de `COH/Critica.md` §0, §1 y §3 (G1). 37 de 39 archivos; 2.961.771 → 2.905.640 car. Diff: `Notas/diffs/cohesion.diff`.

## Aplicado
- **R2/V1:** 152 `SIGLA:L` y 62 «`ARQ` §x, Lnnn» van a `<!-- etapa 6 -->`; 45 `ART`/`PLAN` y 29 «anexos/cuerpo, L…», también. Las del ADR 0002 salen del `~~~` (U-N1.7). «deuda del temario» (9), «etapa 4», «ejecutor» y `RG/` en prosa (22), reescritos.
- **R1:** la línea de las marcas, en la apertura de U-N1.0. **Siglas:** `ARQ`, `PAN`, `LD`, `TMIN`, `SER`, `MS-RM`, `DOC-UX`, `WCAG22` y `LAB/`, definidas en su primer uso. «cap. n» pasa a id. L06/L07, N3 y D.3 resueltos.
- **I0-I7, Bloques y líneas:** enlaces a `#mr-incrementos` y `#mr-lineas`. **R10:** «tradicional (B) o SDD (C)» pasa a palabras (12).
- **Escenarios y contextos:** 6 enumeraciones largas pasan a una remisión. **R9:** 60 «al glosario común», fuera.
- **Preguntas guía:** 24 respuestas fuera; «¿Cuándo no…?» queda.
- **R8:** 10 remisiones a U/T-N13.8, sin enlace y con «A CONSTRUIR».
- **R7:** `ITramoRepository` sólo en U-N1.1; U-N1.3, U-N1.4 y U-N1.5 remiten, y U-N4.3 muestra la diferencia. Fragmento y ruta en U-N4.5 (4 archivos), U-N4.9 (`panel.css`, `Fuentes.cs`), U-N3.1 (EJ-N1.20), U-N3.3, U-N3.4, U-N3.6, U-N2.5 y U-N2.6 (órdenes y anexo). `docker run`: 27 remisiones a U-N6.2.
- **§1 y t1-t12:** remisiones a sus dueños (DoD, dobles, bUnit, LINQ, EF Core, PK/FK, objeto de valor, ámbito, *dispose*). Hilos: puerto v3, Bearer y cookie, identidad, modo de render. VOC: «de respaldo», «repositorio de guías», «la API». R3 (C5) y R6. Decisión 10: U-N1.5 y U-N1.9 enlazan ID-2.
- **PostgreSQL 19 → 18** en U-N2.5 y U-N2.2: 7 citas leídas en `/docs/18/` (10/12).
- **Corridas:** G1-C1 a C10, en `COH/Corridas-Pendientes.md`.

## Más del 10 %
- **U-N4.5 (−19,4 %):** cuatro archivos estaban copiados enteros y quedan con su ruta y el fragmento que enseña (R7). Ningún otro capítulo pasa del 10 % (U-N4.9: −9,6 %).

## No aplicado
- **P o NA:** «Ext pendiente» (U-N3.1 a U-N3.7), el mermaid, H-1 H7, U-N4.7 H9, «Lo que sirve a quien escribe» y `ComplexProperty`.
- **Armador:** hashes (V5), `Plantilla-ADR.md`, `#cde-` y el nombre `Anexo-Mapeos-EF-Core.md` (ya enlazado a `#anexo-mapeos`).
- **R11:** no se aplicó. La copia local de Lab-Documentos no es un repositorio git, y U-N4.5 sólo cita `82b2fe1`.
- **Sin fila:** `AbmDeTramos.razor` entero en T-N4.3.2 («aquí va completo»), `app_tramos` frente a `tramos_app` (dos ejemplos, ya aclarado), el digest de U-N3.3 y U-N3.4, y el `rm` de U-N4.10.

## Verificación
Todas las `](#id)` resuelven en `BR/Guias/` y el marco: 0 rotas. Cercos pares. Las marcas `<!--Blazor` están intactas. V1 da 0 fuera de comentarios. Quedan «Anexo B/C» del Plan y `LAB/`, definido en U-N2.1.
