Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T08:04-03:00
Quién: presidencia de la mesa

# Carta — la regla del largo y lo que le falta a la guía 1 (decisión sobre la mesa 1235)

**Qué es.** Lo que decide la presidencia sobre la mesa del largo (fase 1235; `G1/Notas/Largo.mesa.md`, con sus cuatro notas y la refutación). Rige desde la 1215 para todas las fases de escritura. Donde choque con la carta 019, rige esta.

## 1. El diagnóstico que se acepta

- El largo de la guía 1 es, casi entero, lo que piden M4 (el código que se escribe a mano va entero), M5 (ninguna salida sin corrida) y `PL` §5 (un bloque por concepto).
- Lo que sobra es aparato repetido, del 1,7 % al 3,1 %.
- Falló la previsión de 6.000 caracteres por sección, que estaba SIN MEDIR, no el texto.
- Con el criterio de quien pidió («mantener la calidad del material teorico y practico»), a la guía le falta más de lo que le sobra: pistas en las preguntas guía, las órdenes para correr lo que el texto manda reproducir, y corridas que cierren los SIN VERIFICAR.

## 2. La guía 1: opción B de la mesa, más lo que falta

En la fase de costuras (1234):
1. **El ajuste mecánico**, con un script y un `diff` por capítulo, sin podar:
   - la fuente se cita completa la primera vez del capítulo y después por sigla, con la fecha de consulta una sola vez, en «Fuentes»;
   - la versión y el entorno van completos una vez por capítulo, y después en forma corta;
   - la fórmula «En C1 no hay diferencia» sale cuando el párrafo no dice otra cosa.

   No se quita nada de lo que la refutación sostuvo, que está en `Largo.refutacion.md` §1.
2. **Las pistas de las preguntas guía.** Cada pregunta de la parte 5 lleva una pista de una o dos líneas que dice dónde está la respuesta: la parte, el concepto o el ejemplo, por ancla. No se escribe la respuesta. Así el pasante puede corregirse solo, sin que la guía piense por él.
3. **Las órdenes que faltan.** Donde el texto manda reproducir un paso, el paso trae su orden (`docker run`, `dotnet test`, `dotnet ef database update`…), tomada de la `SALIDA.md` del ejemplo. El primer caso es U-N2.5, pasos 3, 7 y 8.
4. **La corrida de U-N4.9 en navegador,** con captura, que cierra sus SIN VERIFICAR de navegador. También se arregla el menú que el texto da por incorrecto (hallazgo del practicante) y se corre en EJ-N4.19. Se usa Playwright con la imagen oficial de Microsoft, ya prevista para la guía 2, con turno.
5. **Las siglas internas** (E1 a E7, C1 a C5, `PC:`, `ART`) se explican la primera vez del capítulo o se remiten por id al marco (`MR`).

No se parten las tres secciones de más de 40.000 (T-N4.9.1, T-N4.1.1 y T-N2.5.1), porque sus ids son del temario aprobado. Va como propuesta a la errata 2.1.3 («subdividir en el temario»), y la cohesión lo mira.

La paráfrasis entre capítulos va a la cohesión como hallazgo: sólo ella la ve.

## 3. La regla para las guías 2 a 7 (y para la ola 3 de la guía 1)

Estas líneas van, como están, en el despacho de cada fase de escritura desde la 1215:

1. El archivo que el lector escribe a mano y el tema enseña va entero, una vez por capítulo (M4). También va entero el archivo del que depende una salida pegada.
2. El archivo que viene de un paso anterior va como `diff`, con su ruta en `RG/` (modelo: U-N3.2, la parte de `ApiConBase.cs`), sólo si el capítulo trae la base o da la orden para copiarla.
3. Los archivos de apoyo (ayudantes de prueba, hojas CSS) van enteros hasta que `RG/` se publique.
4. Las salidas, como hoy: el tramo que el tema necesita, y el puntero a `SALIDA.md`.
5. La fuente va completa la primera vez del capítulo y después por sigla. La fecha de consulta va una sola vez, en «Fuentes» (ajusta la carta 019 §5).
6. La versión y el entorno van completos una vez por capítulo; después, en forma corta («Las de EJ-N4.1; puerto 5082»).
7. Parte 3: el párrafo «En C1» va sólo si hay diferencia. Las filas «No aplica» conservan su motivo.
8. Van a las notas y no al texto: los avisos a la presidencia, «no se midió», «revisión pendiente» y la historia del ejemplo. «A CONSTRUIR» va en el texto sólo en la línea de estado del ejemplo. SIN VERIFICAR queda en su afirmación (M5), una sola vez.
9. Las siglas internas (E1 a E7, C1 a C5, `PC:`, `ART`) se explican la primera vez del capítulo o se remiten por id al marco. Ninguna ancla de la bitácora (`PC:L…`, `ART` L…) va fuera de un comentario `<!-- etapa 6 -->`.
10. **Cada pregunta guía lleva su pista:** una o dos líneas que dicen dónde está la respuesta, por ancla, sin darla.
11. **Cada paso que el texto manda reproducir trae su orden**, tomada de la `SALIDA.md`.
12. La revisión puede sumar lo que enseña o lo que M5 exige. Informa el antes, el después y lo que quitó. Si suma más del 10 %, dice por qué.
13. **Alarma, no tope:** al cerrar, cada sección se compara con el rango de 11.000 a 26.000 caracteres (P10 a P90 de la guía 1). Si queda fuera, la nota de cierre dice el motivo. Una sección de más de 30.000, o con cinco definiciones o más, se señala a la presidencia.

Los números de 12 y 13 salen sólo de la guía 1: se vuelven a medir al cerrar la guía 2.

## 4. Lo que cambia en la previsión

La previsión de largo y de costo de las guías 2 a 7 pasa a la mediana medida: 16.554 por sección, más unos 4.900 de apertura por capítulo. El recálculo de las etapas 2 a 6 (`BR/Piloto/Medida-Y-Recalculo.md` §2) se rehace con ese dato y con las tarifas medidas en la 1144 a la 1146.

`Largo.medida.md` tiene dos errores que señaló la mesa: cuenta como comentarios HTML ≈ 27.000 de U-N4.1 (las marcas `<!--Blazor:`), y da 9.000 menos de tablas que el rol 3. Se corrigen con una nota al pie.
