Fecha: 2026-12-09 · Quién: mesa de revisión de U-N1.5 (cap. 9, fase 1144) · Voces: revisor .NET que no escribió, V-EDL, V-NOV

# U-N1.5 · revisión

**Contraste.** Los 9 archivos C# y el `.csproj` de pruebas coinciden con `RG/…/EJ-N1.13-Alta-De-Tramo/` (diff vacío). Las cifras citadas coinciden con su `SALIDA.md`: 8, 21, 1 y 2; el rojo con 1 y 7, rc 1; 32 al final. EJ-N3.3, pasos 6 y 8: 422, y 500 con 23503. `ARQ` en `19fa5b9` (= origin/main): las 16 líneas citadas dicen lo citado. L11, L12 y V02 están en `203ebd7`; la nota de escritura acierta y la del ejecutor no: L11 da 3+2 con rc 0, y L12 da 1+1 fallas con rc 1. Se reabrieron Fowler (×2), Martin 2012, Microsoft Learn y Spring Data 4.2.0: las citas son literales. `PA:L239`, `PC:L230` y `PC:L237` también lo son. `VIS`: `LD` es público. **Ningún P0.**
**G1:** apertura completa; cuatro temas con ancla, cabecera, siete partes y siete filas; el mermaid es válido; T-N1.5.2 y T-N1.5.4 remiten a su pregunta. **G2:** EJ-N1.5 tiene ruta y revisión, y EJ-N1.13 su `SALIDA.md`; ID-2 queda A CONSTRUIR; el fragmento del bacheo va ILUSTRATIVO; los paquetes, con su versión del props; sin hosts.
**G4** (lectura crítica, umbral PROPUESTA PP-2, sin veredicto): con el nombre tapado, el novato separa caso de uso de endpoint, command/query de CQRS, repositorio de DAO y unitaria de integración. Confunde el puerto de consulta con el servicio técnico (H3) y la unidad de trabajo con la transacción (H8).

## Hallazgos

**H1 · P2 · La falla provocada no se puede deshacer como dice el texto.** Ancla: `L635-L654`; `SALIDA.md`, paso 3.
El texto dice «se repone el archivo», sin la orden. La `SALIDA` repone con `cp /tmp/AltaDeTramoHandler.cs …`, pero nunca muestra la copia previa.
Dirección: mostrar la copia antes del `sed` y la reposición después. Que la `SALIDA` muestre la copia previa queda pendiente para la presidencia, sin predecir nada.

**H2 · P2 · La revisión `883da15` es local.** Ancla: `L85`.
`git branch -r --contains 883da15` vuelve vacío: la rama `construccion/escritura` no se publicó.
Dirección: marcarla `<!-- etapa 6 -->` para poner la revisión publicada en la 1165, o quitarla y dejar la fecha.

**H3 · P2 · `IConsultaDeRutas` no es una «interfaz de servicio técnico».** Ancla: `L251`; `ARQ:L1039`.
`ARQ` la define como «capacidad técnica… que no es del negocio» (correo, usuario conectado, `IUnitOfWork`). El handler llama a esa pregunta «Regla del alta» (`L131`).
Dirección: llamarlo puerto de consulta, declarado en `Application` por criterio de esta guía (`L261`), y anclarlo en `ARQ:L1187`. `L1039` vale sólo para `IUnidadDeTrabajo`.

**H4 · P2 · Referencias de la bitácora en el texto.** Ancla: `L42` (`N1 §3`), `L165`, `L253` y `L413` (`N1 §4`), y `L763` (`NI` §5.1, K-NI.1).
El lector no las puede abrir. El despacho saca los ids K- de `RG/`, y ningún otro capítulo de la 1144 cita `N1 §`.
Dirección: anclar en la fuente pública que cita el núcleo, `ARQ` §4.11 para «¿Dónde se confirma la escritura?» y `ARQ` §4.1 para la n.º 7, o quitarlas. K-NI.1, sin el id.

**H5 · P2 · La carrera del código no es la clave foránea.** Ancla: `L678`; EJ-N3.3 `SALIDA.md:L64`.
La carrera de dos altas con el mismo código la resuelve el índice único (23505), no la clave foránea (23503, la ruta).
Dirección: «…ya están probadas las defensas de la base: la clave foránea y el índice único. La carrera del mismo código la frena el índice único, y en EJ-N3.3 quedó sin medir.»

**H6 · P2 · V-NOV: términos antes de definirse.** Ancla: «raíz de agregado» en `L249`, `L351` y `L353`, definida recién en `L748`; `null!` y `error!` en `L541-L543` y `L571`; `Assert.ThrowsAsync` sin `await`; 422 y 500 en `L161`; «porción B» y «método B» en la misma frase, `L8`.
Dirección: definir el agregado en `L249` y remitir; una frase para `!` y para 422/500; en `L8`, «la porción del bacheo».

**H7 · P3 · C5 mal usado.** Ancla: `L757`.
C5 es el estado de carga del dato, el tramo incompleto (`MR:L97`), no el estado «detectado» del bacheo.
Dirección: «—», y la frase en prosa.

**H8 · P3 · G4: unidad de trabajo frente a transacción.** Ancla: `L257`.
El «qué no es» no nombra la transacción de la base. U-N2.9 es dueña del contraste DAO frente a unidad de trabajo (`ART:L721`).
Dirección: una línea con remisión a [U-N2.9](#u-n2-9)<!-- etapa 6 -->.

**H9 · P3 · Una pregunta propia en una sección que no la tiene.** Ancla: `L253`; `ART:L667`; `PL` §5.2.
No es inventada: N1 la da como pregunta de la unidad (L218, con `ARQ` §4.11). `PL` 0.4 no prevé esta forma.
Dirección: mantenerla, anclada en `ARQ` §4.11, y llevar la forma a la presidencia para `PL` 0.5.

**H10 · P3 · Anclas que no sostienen lo que dicen.** Ancla: `L54`, `L335` y `L405`.
`ARQ:L1109` no dice quién crea el handler. La salida del paso 2 da `Passed: 8`, no nombres, así que no muestra «la octava». «Uno por proyecto probado» es la convención de los ejemplos.
Dirección: anclar `L54` en `U-N1.10`, decir en `L335` «una de las 8» y rotular `L405` como criterio de esta guía.

**H11 · P3 · EJ-N1.16, descrito de dos maneras.** Ancla: `L750` frente a `L763` y `L767`.
`L750` dice que EJ-N1.16 usa la forma del bacheo; `L763` y `L767` dicen que compara E1 y que el bacheo es la extensión.
Dirección: en `L750`, «la usará EJ-N1.16 al sumar el bacheo como extensión».

**H12 · P3 · Fuente sin URL.** Ancla: `L225`, `L388`, `L720` y `L858`.
«Lab-Documentos (repositorio público)» va sin URL ni fecha de consulta (`PL` §5.2, parte 7). Pasa lo mismo en otros capítulos.
Dirección: `https://github.com/hdcm-dev/Lab-Documentos`, con la revisión y la fecha, o marcarlo para la etapa 6.

**Lo que está bien:** el código transcripto es exacto y la salida no se predice. El reparto de reglas entre `Tramo.Crear` y el alta coincide con EJ-N1.13 y con la carta 021 §2.2. La corrección de L11 y L12 sobre la nota del ejecutor es exacta.
