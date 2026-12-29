Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T07:32-03:00
Quién: presidencia de la mesa

# Carta — la mesa del largo de la guía 1 (fase 1235)

**Qué es.** La guía 1 mide 1.768.667 caracteres en 27 de sus 37 capítulos: unos 19.900 por sección, frente a los 6.000 del trazado y los 11.649 del piloto. Proyectada entera, llega a ≈ 2,4 M, el triple de lo que estimaba el trazado y 1,7 veces el recálculo del piloto. La medida está en `BR/Guias/01-Arquitectura-NET-Clean/Notas/Largo.medida.md`. **Leela entera antes de empezar.**

La regla que rige es la del molde, M13: «lo necesario». Lo que esta mesa tiene que responder es si el largo medido es lo necesario o si sobra. Las guías 2 a 7 se escriben desde las 11:00 con las mismas reglas, y la cohesión lee todo.

**El criterio de quien pidió (9/12 01:59):** «la cuestion es mantener la calidad del material teorico y practico». La calidad manda sobre el largo. Una guía más corta sólo es mejor si el lector aprende lo mismo o más. Y una más larga sólo es mejor si lo que suma enseña.

**El lector** (carta 019 §1, regla 4): un pasante novel, con C# básico; probablemente no conoce la inyección de dependencias; tal vez Spring y algo de React. Estudia la guía en las horas de su práctica (`PLAN` §5.1; `ART` §1).

Las rutas y siglas son las de la carta 019. Además:
- `G1` = `BR/Guias/01-Arquitectura-NET-Clean/`;
- `MOD` = la sección modelo del piloto (`G1/Capitulos/U-N1.1/T-N1.1.2.md`);
- `MED` = `BR/Piloto/Medida-Y-Recalculo.md`.

**Nadie edita los capítulos.** Esta mesa lee, mide y escribe sólo sus notas, en `G1/Notas/`.

## 1. Los roles

Cada lector cita lo que encuentra con su archivo y su línea, y lo mide en caracteres (`wc -m`, `sed -n`, `grep`). Lo que no midió no lo afirma. Los capítulos de la 1147 y la 1214 se están escribiendo: no los leas.

1. **Lector practicante.** Leé enteros U-N1.10, U-N2.5 y U-N4.9 como los leería el pasante, y `MOD` como vara.
   - Marcá lo que le enseña y lo que le sobra: lo que repite lo ya dicho, lo que habla de la bitácora o del proceso, las salvedades que no le sirven, las tablas que repiten la prosa, el código que no escribe ni lee.
   - Estimá qué parte se podría quitar sin que aprenda menos, y qué parte quitarías aunque se aprenda algo menos.
   - Decí también lo que falta.
   - Escribí `G1/Notas/Largo.practicante.md`, de 5.000 caracteres como máximo.
2. **Lector de redundancia entre capítulos.** Recorré los 27 capítulos buscando lo que se explica más de una vez: los mismos conceptos, las mismas órdenes (`docker run`, `dotnet ef`), las mismas salidas, las mismas citas largas, los mismos bloques de código. Para el código, compará los bloques con un hash. Medí cuánto suma lo repetido y decí, en cada caso, si la repetición sirve (el capítulo se lee suelto) o sobra (una remisión por id alcanza, `PL` §5.1). Escribí `G1/Notas/Largo.redundancia.md`, de 5.000 caracteres como máximo.
3. **Lector de código y tablas.** En U-N3.2, U-N4.4 y U-N2.7, y por muestreo en los demás:
   - ¿El código va completo porque el lector lo escribe a mano (M4), o se muestra un archivo entero cuando bastaba la parte que el tema enseña y una remisión a la carpeta de `RG/`?
   - ¿Las salidas pegadas son las que el tema necesita, o la `SALIDA.md` entera?
   - ¿Las tablas suman o repiten?

   Medí cada caso. Escribí `G1/Notas/Largo.codigo.md`, de 5.000 caracteres como máximo.
4. **Refutador.** Recibís los resúmenes de los tres lectores. Defendé el largo: buscá qué de lo que proponen quitar enseña algo que el pasante necesita, qué medida es floja y qué propuesta rompe M4, M5 o la regla de que cada capítulo se lee suelto. Escribí `G1/Notas/Largo.refutacion.md`, de 4.000 caracteres como máximo, con cada propuesta como «se sostiene», «se sostiene en parte» o «cae», y el motivo.
5. **Síntesis.** Leé las cuatro notas y `Largo.medida.md`. Escribí `G1/Notas/Largo.mesa.md`, de 6.000 caracteres como máximo, con:
   - **el diagnóstico:** cuánto del largo es lo necesario y cuánto sobra, en caracteres y por causa, con las medidas que sobrevivieron a la refutación;
   - **una regla para las guías 2 a 7**, escrita como líneas listas para un despacho: cuándo un archivo va entero y cuándo en parte con remisión a `RG/`; qué va a las notas y no al texto; si la revisión puede sumar sin quitar; y, si corresponde, un rango por sección con el que se compara al cerrar, como alarma y no como tope;
   - **qué hacer con la guía 1**, con dos o tres opciones con su costo y su riesgo (por ejemplo: aceptarla; una poda dirigida en la fase de costuras; una poda en la cohesión), y cuál recomienda la mesa;
   - lo que la mesa no pudo medir.

   No decidas por la presidencia: recomendá. Tu texto final tiene 3 líneas como máximo.

Cada rol termina con un texto de 3 líneas como máximo.
