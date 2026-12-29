Fecha: 2026-12-09 · Quién: mesa de revisión de U-N1.8 (cap. 13, fase 1144) · Voces: revisor .NET que no escribió, V-EDL, V-NOV

# U-N1.8 · revisión

**Contraste.** `ARQ` §4.8 y §9.2-9.3, y `LD` §2.1, §6.4, §10.1 y §10.4, en `19fa5b9` (está en origin/main): las líneas citadas dicen lo citado. Bogard 2018 y las dos páginas de Microsoft se reabrieron el 2026-12-09: las citas son literales y las fechas coinciden (2026-08-06 y 2026-11-17). `VIS`: `LD` es público. `PC:L230` vale (carta 019 §5). No hay ejemplos ni `SALIDA.md` (`U-N1.8.ejecucion.md`). **Ningún P0.**
**G1:** apertura completa y ancla `u-n1-8`; la forma de una unidad sin temas no está en `PL` 0.4 ni en `TR` §10 y quedó anotada. **G2:** sin hosts ni datos reales, y sin versiones que fijar. Faltan las anclas que piden H9 y H12.
**G4** (lectura crítica, umbral PROPUESTA PP-2, sin veredicto): con el nombre tapado, el novato separa Vertical Slice, CQRS, microservicios y eventos. Confunde monolito modular con DDD estratégico (H5).

## Hallazgos

**H1 · P1 · Monolito modular: fuente mal anclada y un «todavía no» que sus fuentes discuten.** Ancla: `U-N1.8.md:L31`; `LD:L324`, `L373`, `L563`; `PC:L230`.
`LD` §6.4 está en «6. Estrategias de frontend» y habla de Razor Class Libraries: no define el estilo de backend. Además, `LD` §10.4 (L563) pone el «Monolito modular (un solo deploy, separación por carpetas)» en la etapa MVP de 1 a 3 desarrolladores. El mismo `PC:L230` que cita la tabla dice «las etapas se suman como módulos».
Dirección: anclar la definición en §10.1 (L523-L531), o avisar que §6.4 es del frontend. Declarar la contradicción interna de `LD`, que hoy está sólo en las notas. Reescribir la última columna: hoy hay un área (E1 → E2); el Plan prevé sumar etapas como módulos, y esa es la señal que hay que vigilar.

**H2 · P2 · CQRS frente al modelo de lectura de la cadena.** Ancla: `L32`; `RG/Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/` (`IConsultaDeTramos`, `ConsultaDeTramos.cs:L8`).
EJ-N3.16 lee con `TramoDto` proyectado, sin cargar la entidad. El argumento de `ARQ:L1359` («la misma Entity a través del mismo Repository») no lo cubre, y Fowler define CQRS como «a different model to update information than the model you use to read information». El novato va a ver un «modelo de lectura» en N3 y va a creer que se adoptó CQRS.
Dirección: sumar al «qué no es» una línea con remisión a T-N2.7.5 y U-N3.1: una proyección a un DTO sobre la misma base y el mismo esquema. Fijar el límite como criterio de esta guía. Fowler, reabierto por esta revisión el 2026-12-09, también dice «CQRS should only be used on specific portions of a system (a BoundedContext…)». Actualizar su fuente, que hoy dice «no se reabrió».

**H3 · P2 · V-NOV: siglas y términos sin explicar.** Ancla: `L20-L24`, `L31-L35`.
DDD nunca se expande; MVP aparece dentro de una cita; CQRS sólo se da en inglés. «Monolito», «escala/escalar» y «sincrónico» no se definen.
Dirección: una frase cada uno en el bloque de palabras, y al glosario común.

**H4 · P2 · Citas en inglés sin la idea en castellano.** Ancla: `L30` («Minimize coupling…»), `L33` («more moving parts…»), `L34` (la celda de la señal está sólo en inglés).
Las notas de escritura dicen que la idea va antes en castellano, y en estas celdas no está.
Dirección: el castellano primero y la cita corta después, o la traducción entre paréntesis.

**H5 · P2 · G4: monolito modular frente a DDD estratégico.** Ancla: `L31`, `L35`.
«Partido por área del negocio» y «divide el negocio en contextos delimitados» no se distinguen con el nombre tapado.
Dirección: en el «qué no es» de DDD estratégico, decir que el contexto es un borde del modelo y no del código o del despliegue: puede volverse módulo o servicio, o no (criterio de esta guía).

**H6 · P3 · «Evento de dominio» sin nombrar.** Ancla: `L34`; `TAQ:L201`.
El novato va a oír «eventos de dominio», que viven dentro de un monolito.
Dirección: una línea en el «qué no es» de eventos.

**H7 · P3 · Los «dos pasos» de Microsoft son tres.** Ancla: `L35`.
La página lista tres: domain analysis, tactical DDD e identify boundaries. Tampoco llama «estratégico» al análisis del dominio.
Dirección: corregir la cuenta y rotular «estratégico» como término de esta guía.

**H8 · P3 · Vertical Slice: la razón no es del caso.** Ancla: `L30`.
«El objeto de estudio de la guía» es una razón pedagógica.
Dirección: decir qué se observa hoy. `AltaDeTramoHandler` valida y confirma con `IUnidadDeTrabajo`, así que no sólo reenvía y la señal no aparece. La razón pedagógica, como criterio de esta guía.

**H9 · P3 · Afirmaciones sin ancla.** Ancla: `L51` (el malo de la fila 3), `L53` (el segundo antipatrón).
Dirección: rotularlas «criterio de esta guía» o ILUSTRATIVO.

**H10 · P3 · Microservicios: falta la razón que mejor describe el caso.** Ancla: `L33`; `LD:L124`.
Falta «Dominio de negocio cohesivo sin fronteras claras».
Dirección: sumarla a la última columna.

**H11 · P3 · Forma.** Ancla: `L12`.
«Qué hay que saber antes» va en un párrafo, y `PL` §4 pide un prerrequisito por línea.
Dirección: uno por línea. La forma de una unidad sin temas va a la presidencia para `PL` 0.5 (vale también para U-N3.7).

**H12 · P3 · Ancla imprecisa.** Ancla: `L8`.
«Ninguna unidad la tiene como prerrequisito (`ART` §5.1.2)»: la fila de `ART` no lo dice.
Dirección: anclar en `TR-G1` §1 (L37) y en `DET` «Nivel».

**Lo que está bien:** el criterio de la escalera, citado literal; los vecinos de command/query, panel/API y táctico/estratégico; el largo es «lo necesario» (11.830 caracteres, carta 019 §5).
