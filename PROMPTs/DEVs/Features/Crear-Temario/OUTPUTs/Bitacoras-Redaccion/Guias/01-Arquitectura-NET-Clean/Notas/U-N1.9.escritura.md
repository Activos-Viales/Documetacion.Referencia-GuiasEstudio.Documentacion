# U-N1.9 · escritura (fase 1144; caps. 2 y 10)

**Caracteres** (`wc -m`, 2026-12-09): apertura del capítulo 7.415; T-N1.9.1 17.829; T-N1.9.2 19.774; encabezado del cierre 186; T-N1.9.3 12.767; T-N1.9.4 15.838. Total 73.809 (apertura 45.018, cierre 28.791), contra 12 + 12 del trazado (3,7× y 2,4×). La apertura pesa por el código completo de EJ-N1.17 (5 archivos) y las salidas literales de los pasos 3 a 7 y de L06 y L07: es un capítulo de lectura y anotación sobre código, y sin el código no se puede anotar. No recorté (carta 019 §5).

**Lo que PL no resolvió.**
1. EJ-N1.18 es un ejemplo de documento sin carpeta propia (`03-Metodos-Y-Marcos/`) y sin `SALIDA.md`. PL (parte 4) pide para un documento la revisión de un compañero como `SALIDA.md`; aquí no hay. Lo comprobé con `grep` (cada clase que nombra existe en EJ-N1.12, 1.13, 2.7, 3.3 y 3.16) y lo dije en la parte 4. G2 queda abierta para la presidencia.
2. Un ejemplo base en un capítulo partido: PL §4 lo prevé en la apertura; el cierre lo nombra por id, «ver U-N1.9».
3. La pregunta literal de T-N1.9.4 (`DEV:L83`) contiene su término; la conservé porque `ART` la fija literal.

**V-NOV, lo que marcó y cómo quedó.**
- DAL, BLL, capa, página, ORM, atributo, *tier*: definidos en su primer uso (T-N1.9.1).
- Entity y DTO aparecían dentro de citas de `ARQ` en la apertura: glosa de una frase y remisión a U-N1.4 y N3 (ENM-A NOV-7).
- «Doble» y «puerto» no aparecen en la apertura; «prueba» se glosa en el ejemplo base.
- restore, digest y JSON: glosa en una frase.
- El error `CS0234` de L07 antes de U-N1.1: se remite a T-N1.1.2.
- Queda: la apertura pide leer C# con constructor primario y `async`; se apoya en la ficha de T-N1.0.1, que ya ubica cada rasgo en EJ-N1.17.

**Decisiones técnicas que se avisan.**
1. EJ-N1.17 es el ejemplo base de las cuatro secciones; EJ-N1.19 va en T-N1.9.2 (P1), no en T-N1.9.1.
2. Las equivalencias: sólo Spring (estereotipos `@Controller`, `@Service`, `@Repository`, 7.1.0); React no aplica.
3. Hallazgo del código, usado como evidencia de P4 y no corregido (no es mi archivo): la página ofrece «No pavimentada» y el catálogo dice `NoPavimentada`; nadie revisa la superficie. El alta con una superficie fuera del catálogo no se corrió: SIN VERIFICAR. Si la presidencia lo corrige en RG/, el párrafo de P4 cambia.
4. P3 usa `cargadoPor` con la regla del caso (`Caso-De-Estudio.md` §4.5: el autor no va en las capas publicadas y sólo se muestra con sesión).
5. E3 en T-N1.9.2 y T-N1.9.3 va como «criterio de esta guía».
6. Citas verificadas en la web el 2026-12-09: `MS` (todas literales), Fowler (*Transaction Script*, *Domain Model*), Spring 7.1.0. `ARQ` y `PAN` en Lab-Documentos `19fa5b9`; capturas `203ebd7`.
7. Fuentes privadas: `KB-CADM` y `KB-DTN` no se nombran (la variante sin ORM va en una frase, sin cita); `DEV` no se cita en el texto.
8. Remisiones fuera de N1 con `<!-- etapa 6 -->`.

Búsqueda R5: «Spring Framework reference stereotype annotations Repository Service Controller».
