Método: mesa de revisión (carta 019 §2.4; despacho 1144) · Fecha: 2026-12-09 · Voces: revisor .NET que no escribió, V-EDL, V-NOV

# U-N1.4 · Revisión (cap. 8)

**Contraste.** Coinciden: el código de `Domain` con EJ-N1.12 (diff vacío); las salidas con los `SALIDA.md` de EJ-N1.12, EJ-N2.7 (pasos 12 y 17) y EJ-N3.3 (paso 6); L09, L10 y V06 (`19fa5b9`); `ARQ` y el Plan en las líneas citadas; PostgreSQL 18, Microsoft Learn y Fowler 2014 (abiertos el 2026-12-09). Sin P0. G1 y G2 pasan, salvo lo de abajo. El mermaid, revisado a ojo, sin validador.

## Hallazgos

1. **P1 · L401, L543, L55, L468, L475 y el comentario de L255-L258.** La precisión 9,3 se justifica por la base («la base, sola, redondearía»), que es la razón técnica que T-N1.4.1 (L55) y la pregunta de cierre de T-N1.4.2 (L468, «el largo de una columna… no en `Domain`») excluyen de `Domain`, como `ARQ` §3.2 (fila `nvarchar(200)`). **Dirección:** justificar los tres decimales por el diccionario (resolución de un metro: pasa la prueba del papel). Decir que el tope 999.999,999 sale del tipo, y que el caso lo pone en el dominio para responder 422 y no 500 (carta 021 §2.2), con el rótulo «criterio de esta guía» y una frase que resuelva el choque con L468. El código queda igual.
2. **P2 · L41 y L344 contra L600 y L607.** «La entidad es lo que es verdad del tramo en cualquier vía» contradice T-N1.4.3, que pone esa frase en la columna «Malo». **Dirección:** acotarla a las vías que pasan por la aplicación (panel, API, lote y pruebas), y remitir a T-N1.4.3 para QGIS. La pregunta de `ART` no cambia.
3. **P2 · L580 y L618 contra L543.** Para la tabla, sobre las progresivas «no hay ninguna restricción: sólo el tipo» y QGIS «no» frena la precisión. Pero la cita de PostgreSQL de L543 dice que el tipo da error si sobran dígitos enteros. **Dirección:** partir la fila en tres. Orden: la base no lo frena. Rango: lo frena el tipo, con error (documentación; la corrida queda SIN VERIFICAR, ver 12). Decimales: la base redondea sin avisar.
4. **P2 · L517 contra L212 y L560.** Se cita al Plan: el tramo incompleto es el que llega «sin ruta o sin código», y «la base lo marca». Sin embargo, `EstaIncompleto` mira sólo `Codigo`, y en la v1 la base no marca nada. **Dirección:** una frase. En el caso, la ruta sale del código. La fila de QGIS con código y ruta ajena es el límite de la v1 (`CDE` §8). La marca en la base es de los Bloques 1 y 2 ([T-N9.3.4]).
5. **P2 · L647, L655 a L660.** La respuesta en negrita dice que lo esperable se devuelve, la pregunta 1 da «Sí», y los ejemplos lanzan. Las preguntas 3 y 4 se contestan con lo que hoy hace el controlador, y eso es circular. **Dirección:** contestar la 3 y la 4 desde el requisito: la HC-2 pide que el sistema «dice cuál es el formato esperado», y nadie ramifica. Aclarar en la respuesta que la regla de la entrada esperable es el punto de partida de `ARQ`, y que decide la cuenta de las cuatro preguntas.
6. **P2 · L324, L377, L627, L696 y L739.** «Lab-Documentos (repositorio público)» va sin URL, y el lector no lo encuentra (PL §5.2, parte 7). **Dirección:** sumar `https://github.com/hdcm-dev/Lab-Documentos` (`VIS`, público, 2026-12-09). A T-N1.4.4, la URL de Fowler 2014 (`martinfowler.com/articles/replaceThrowWithNotification.html`, verificada hoy). A T-N1.4.1, `ARQ` §3.7 y la captura V07, que la sección cita.
7. **P2 · L37.** *Business Rule* no sale de DDD: `ARQ` L560 la toma de Martin (2017). Lo de «táctico, no estratégico» va sin ancla. **Dirección:** *Entity* y *Value Object* vienen de Evans (L543 y L548), y *Business Rule* de Martin (L560). Para lo táctico, una fuente pública, o SIN VERIFICAR.
8. **P2 · V-NOV · L529 a L583, L55, L678 y L687.** SQL, migración, clave foránea, índice único, `CHECK`, `SqlState`, JSON, `ProblemDetails` y Release se usan sin definirlos, ante un lector que sólo sabe C# básico. **Dirección:** una frase en su primer uso y al glosario común, o «se aprende en [T-N2.1.4]».
9. **P3 · apertura, L8, L10 y L639.** «El único contexto que cambia algo aquí es C4» deja afuera a C5, el tramo incompleto, que usan T-N1.4.1, T-N1.4.2 y T-N1.4.3 (`MR` C4 dice «que cambia el cálculo»). `try`/`catch` aparece «se da por sabido» sólo en T-N1.4.4, y no en «Qué hay que saber antes» (PL §4, M10). Además, el punto 2 de la definición de terminado dice «capa de aplicación»: conservarlo así, y decir que `Domain` es su parte que no depende de nada. **Dirección:** las tres correcciones.
10. **P3 · forma: L109, L318, L564 a L578 y fin de la parte 2 de T-N1.4.3.**
    - «Se suman sólo archivos en `src/…Domain/`», pero también se suman `TramoTests.cs` y `CodigoDeTramoTests.cs` (diff contra EJ-N1.11).
    - El SQL omite `IX_Tramos_RutaCodigo`, y los errores van con la ruta recortada: marcar «fragmento».
    - Falta el enlace del artefacto con la pregunta siguiente: de T-N1.4.3 a T-N1.4.4, y de T-N1.4.4 a U-N1.5 (G1).
11. **P3 · G4, lectura crítica (umbral PROPUESTA, PP-2; no aprueba ni rechaza) · L39, L57 y L521.**
    - La pregunta de la invariante en L57 repite la definición al revés: se identifica sin pensar.
    - El mismo concepto tiene dos preguntas, la de L57 y la de `ART` en L521.
    - La de la entidad (L39) el novato la contestaría «las reglas» o «el diccionario».
    - Género: la prosa dice «una invariante» y el comentario de L197, «un invariante».
12. **P3 · evidencia · L256-L257, L467, L391, L324 y L680.**
    - Lo que dice el comentario de `Tramo.cs` (el 500 y `12.346`) está medido sólo en la bitácora (Cadena.revision-3, L24 y L39), y no en un `SALIDA.md` de `RG/`: **pendiente de corrida** para la presidencia.
    - L467: anclar el 400 de `pavimentada` a EJ-N3.3, paso 6, y no a `CDE` §4, que dice SIN VERIFICAR.
    - L391: la cita de `PA:L206` viene de la fila del bacheo; decirlo.
    - EJ-N1.4 y V06 van con la etiqueta móvil `sdk:10.0`: sumar el digest `e1ffd2a9…a64c`.

**Para la presidencia:** capturar en `RG/` la sonda de 22003; `CDE` §4 y §8 siguen SIN VERIFICAR, aunque ya está medido. Sin BLOQUEO.
