Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T12:4x-03:00 (borrador de la fase 1334, firmado por la presidencia)
Quién: presidencia de la mesa

# Carta — la cohesión final (etapa 6, fase 1163)

**Qué es.** La mesa que lee todo junto y arma las guías en `RG/`: «coherencia y cohesión e integración… pero que no pierdan la identidad los temas» (`PLAN` §6, `DEV:L266`). Deja `RG/Guias/`, `README.md`, `CHANGELOG.md` y `ART` 2.1.3. Compuerta (`ART` §3.3; `PLAN` §6.1): G5 por guía, verificación global contra el mapa y preguntas de consulta.

Rutas, siglas y reglas: cartas 002 (§1 a §3), 017 y 019 (§1, §5, **§6, las ausencias**, y **§7, el turno en cola**); la 026 §3 (el largo) y la 028 (la guía 5). `LAM/` = `CT/OUTPUTs/Laminas/`; `ERR` = `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`; `COH/` = `BR/Guias/Cohesion/`, nueva.

## 1. Lo que la cohesión no hace

- **No escribe capítulos ni temas nuevos.** Lo que falta se anota con su id.
- **No corre ejemplos** ni cambia `RG/Ejemplos/` o `RG/Integracion/`: es de la 1328. Lo que pida una corrida va a `COH/Para-La-1328.md` y sigue SIN VERIFICAR.
- **No publica:** sin push ni commit. El commit local lo hace la presidencia al cerrar; publicar es de la 1165, tras la revisión de quien pidió (1164).
- **No recorta para llegar a un número** (carta 019 §5) ni parte secciones: sus ids son del temario.
- **No vuelve a meter en la guía 5** el puente a Scrum ni los «dos niveles» (carta 028): son de la guía de SDD en equipo (1239).

## 2. Reglas de la fase

1. **En `RG/` no va nada de la bitácora:** ni anclas (`PC:L…`, `ART` L…, `DEV:L…`), ni `BR/`, `CT/` o `EXP2/`, ni cartas, fases, «presidencia», «quien pidió» o «revisión pendiente». Tampoco hosts, repos privados, secretos ni personas (`PLAN` §5.7; carta 019 §1.5 y §5).
2. **Todo hallazgo lleva `archivo:L<n>`** y su cita. Una ausencia dice qué `grep` se corrió y dónde (carta 019 §6).
3. **Cada rol escribe sólo sus archivos:** los capítulos de `BR/`, el aplicador de su pieza; `ART`, el de la errata; `RG/`, el armador y quien escribe el `README`. Todo cambio queda con su `diff`.
4. Si algo falla o falta, «BLOQUEO» en tus notas y seguís. **Tu texto final tiene 3 líneas como máximo.**

## 3. Los roles, en orden

### 3.1 Lector de la pieza (uno por guía y complemento; sin cómputo; en paralelo)

Leés tu pieza entera (`BR/Guias/<pieza>/U-*.md`, en el orden de `TR` §8) **como el pasante** (carta 019 §1.4). Antes leés `TR` §1 y §2, `PLAN` §4.2 (los temas dueños), `BR/Guias/Aplicacion-Cruces.md` y los `Notas/Pendientes-Presidencia-*.md` de la pieza. Anotás, sin editar:

- **NE · no se entiende:** un término sin definir, un salto, una sigla sin explicar.
- **REP · se repite entre guías:** lo que tu pieza explica y es de otro dueño. Se resume en una o dos líneas y se remite (`PLAN` §5.1).
- **REM · remisión que no existe:** cada `](#id)` y cada id nombrado se busca con `grep -rn 'id="<id>"' BR/Guias/`. También la marcada para la etapa 6.
- **PAR · paráfrasis entre capítulos,** y archivos copiados enteros que ya pueden remitir a `RG/` por ruta (carta 026 §2 y §3, línea 3). Primero, las secciones de más de 30.000 caracteres.
- **VOC · una cosa con dos nombres,** o con otro que el del marco (`BR/01-Marco-De-Referencia/`).
- **PEND · lo que los pendientes mandan a la 1163:** hecho, vigente o ya no aplica.

Escribís `BR/Guias/<pieza>/Notas/Cohesion.lector.md`, de 6.000 caracteres como máximo: una fila por hallazgo (tipo, `archivo:L`, cita y propuesta) y los tres más graves. La guía 1 se lee por documento (§4, punto 2).

### 3.2 Crítico (uno; después de los lectores)

Leés las notas de los lectores y `ERR`, y abrís un capítulo sólo para comprobar. Decidís cada fila: **APLICA** (con el texto o la regla), **NO APLICA** (con motivo) o **A LA PRESIDENCIA**. Comprobás lo que sólo se ve junto:

- **el dueño único:** quién explica cada concepto repetido y quién remite;
- el vocabulario común, que va al glosario (`Anexos/`, de la 1160);
- el hilo del caso y las contradicciones entre guías;
- **la identidad:** rechazás el arreglo que iguala dos temas o le quita a uno lo que lo distingue.

Además decidís:
- **`ERR` §3:** las subdivisiones, la deuda de los niveles de aislamiento y las propuestas de G4. Un tema nuevo va a la 2.1.3 con id nuevo y **no se escribe en esta fase**.
- **El prompt estructurado de la guía 4:** tema nuevo (T-N11.3.4) o dentro de T-N11.3.1 (`ERR` §1, última fila).
- **Para todas las guías** (pendientes de las guías 1 y 2): la línea de la apertura que explica E, E\*, Er, AC y Ext; el ancla del Plan sólo en comentario; C5 como en el marco; la marca única y la fila E1 con HC-8.

Escribís `COH/Critica.md` (12.000): una tabla por pieza y otra para `ART`.

### 3.3 Aplicador de la pieza (uno por pieza con filas APLICA; en paralelo)

Aplicás en tus capítulos sólo las filas APLICA. No sumás contenido propio: ponés el texto del crítico, resumís, remitís y renombrás. La fila que pide una corrida va a `COH/Para-La-1328.md`. Si un capítulo cambia más del 10 % en caracteres, decís por qué (carta 026 §3, línea 12). Escribís `Notas/Cohesion.aplicacion.md` (3.000) y `Notas/diffs/cohesion.diff`.

### 3.4 Aplicador de la errata: `ART` 2.1.3 (uno; en paralelo con 3.3)

1. Copiás `ART` a `COH/ART-2.1.2.copia.md`.
2. Aplicás **`ERR` §1 entero: es pedido de quien pidió y no se discute.** Entran el rediseño de la guía 5 (carta 028; `TR5` 2.2 si la 1251 cerró; si no, la 2.1, y lo decís), T-N12.3.6 nueva, la LG-05E como lámina de la guía 5 y **la guía de SDD en equipo como alcance nuevo,** con el id que propuso la mesa de la 1239 (sin trazado, la fila queda «id: pendiente de la 1239»).
3. Aplicás `ERR` §2 y lo que el crítico decidió de §3.
4. Subís la versión a 2.1.3, con su fila en §12, «Control de cambios». Recontás los ejemplos de §6 y comprobás con `grep -c` que ningún id se repite.
5. Las filas de `ERR` que tocan `TR-G1`, `TR-G3`, `TR-G6` y `PLAN` se aplican igual, con su `diff`.

Escribís `COH/Aplicacion-Errata-2-1-3.md` (5.000): una línea por fila de `ERR`, aplicada (y dónde) o BLOQUEO.

### 3.5 Armador de `RG/Guias/` (uno; después de 3.3 y 3.4; con script, sin copiar a mano)

El árbol es el de `PLAN` §5.4. El script vive en `COH/armado/`. Por pieza:

- **El documento, `RG/Guias/<nn>-<Nombre>/<Nombre>.md`:** el frontmatter, el índice y los capítulos en el orden de `TR` §8, con sus niveles de título (`PL` §2). **La guía 1 va en cuatro documentos,** uno por núcleo, cada uno con su frontmatter (`PL` §3, «Guía partida»), y un índice común.
- **El frontmatter** sale de `00-Frontmatter.md`. Si no existe, lo armás desde `TR` y las `SALIDA.md` (`sdk_validado`, sólo lo capturado) y lo listás.
- **Las anclas:** se conservan las explícitas (`<a id="t-n1-1-2"></a>`, `PL` §5.1). Con una tabla id → documento, hecha desde los `<a id>`, **reescribís toda remisión cuyo destino quedó en otro documento:** `](#t-…)` pasa a `](<ruta relativa>.md#t-…)`, y `#mr-…` va a `RG/01-Marco-De-Referencia/`. La que no resuelve se lista, no se inventa.
- **La limpieza:** quitás sólo el `<!-- etapa 6 -->` literal y los comentarios fuera de bloques de código. Las marcas `<!--Blazor:…` de U-N4.1 no se tocan. Si un capítulo pierde más del 1 % de sus caracteres, parás e informás.
- **Los hashes:** la «revisión» de cada ejemplo es `git -C RG log -1 --format=%h -- <carpeta>`.
- **La lámina y su fuente:** de `LAM/LG-…/` van los PNG, el SVG y el `.def.json`, y el generador a `RG/tools/laminas/`; no van `Revision.md`, `Aplicacion.md`, `recortes/` ni `version-*`. La explicación del `LEEME.md` va en el documento (`PLAN` §5.2). Son las aprobadas a las 10:55, con la 1325. **La lámina de la guía 5 es la LG-05E;** la LG-05 es complementaria (§4, punto 6). Antes arreglás, con el generador de cada carpeta, las cuatro notas del verificador de la 1325 (`ERR` §3).
- **Las plantillas** de `BR/Guias/<pieza>/Plantillas/` (`PLAN` §5.3, con su actualización 2.1.1), **`Images/`** y, en la guía 1, `Anexo-Mapeos-EF-Core.md`. La plantilla que falta se lista; no se escribe.

Escribís `COH/Armado.md` (6.000): por pieza, archivos, caracteres y remisiones.

### 3.6 `README` y `CHANGELOG` (uno; después del armador)

`RG/README.md`: qué es el material, para quién, el árbol real y las rutas RL-1 a RL-6 (`ART` §8), con enlaces que existen. `RG/CHANGELOG.md`: lo que entra, por guía, con el temario 2.1.3.

### 3.7 Verificador global (uno; al final; no corrige)

Escribís los controles en `COH/armado/verificar/` y los corrés sobre `RG/` con `grep`, `git` y `python3`, sin instalar nada. Si hace falta contenedor: `python:3.13.18-slim`, con `correr-con-turno.sh` y la carta 019 §7. **Cada control se prueba antes con una falla plantada en una copia en `/tmp`: da rojo. Con la lista vacía también** (`ERR` §3, `verificar_lc00.py`).

| Control | Qué comprueba |
| --- | --- |
| V1 | Nada de la bitácora en `RG/` (regla 1 de §2) |
| V2 | Ningún host ni repo privado: la lista llega en el despacho y no se copia al informe; todo repo citado es público en `VIS` |
| V3 | Ningún secreto: tokens, claves, URL con usuario y datos personales |
| V4 | Enlaces y anclas: cada enlace abre un archivo, cada `#ancla` tiene su `<a id>` en el destino, cada imagen existe y ningún `<a id>` se repite |
| V5 | Hashes: cada revisión citada existe en `git -C RG` y es la última de su carpeta |
| V6 | Contra el mapa (`ART` 2.1.3 y `traces`, en los dos sentidos): huecos, solapamientos y contradicciones abiertas |
| V7 | Largo: los caracteres de cada capítulo, en `BR/` y en `RG/` |
| V8 | `README` y `CHANGELOG`: cada ruta RL lleva a secciones que existen |
| V9 | Preguntas de consulta (`PLAN` §6.3): cada una, con su recorrido. Sin `Preguntas-De-Consulta.md` (1160), BLOQUEO |

V1 a V4 son la G5 de cada guía (`ART` §3.3). Escribís `COH/Verificacion-Global.md` (6.000): por control, la orden, el recuento, su falla plantada y el veredicto.

## 4. Para la presidencia (antes de lanzar)

Medido el 9/12 a las 12:2x (`ls`, `wc -m` e `infra-db.sh`, sólo lectura). La lista de V2 la trae el despacho.

1. **Dependencias.** `infra.tarea_dependencia` da para la 1163: 1154, 1155, 1157 a 1160, 1188, 1234, 1236 y 1325. **No figuran la 1328 ni la 1239.**
2. **El lector de la guía 1.** Sus 37 capítulos miden 2.939.731 caracteres y no entran en una lectura. Propuesta: cuatro lectores, uno por documento, en tramos de 300.000 como la 1234, y uno que une.
3. **La estimación.** Los 1.810 de la base salen de ~3,4 M de caracteres. Hoy hay 4.168.538 en cinco piezas (guías 1, 2, 4 y 6 y Entorno), y faltan las guías 3, 5 y 7 y Mapas. **SIN MEDIR.**
4. **Lo que no llegue a las 20:10.** Las fases de las guías 3, 5, 6 y 7 están pendientes y Mapas, en curso. La nota de la 1163 prevé cohesionar sin la 7 y sumarla después: falta decidirlo para las demás y para la guía de equipo. Sin ésta, la línea de la guía 5 que la nombra va sin enlace.
5. **No hay ningún `00-Frontmatter.md`** (0 de 9 piezas) y **sólo la guía 2 tiene `Plantillas/`** (dos archivos). Con Spec Kit, ¿siguen las tres plantillas de la guía 5 (`PLAN` §5.3)? Lo dice `TR5` 2.2.
6. **La LG-05,** «variante: el SDD del PO»: ¿va en la carpeta de la guía 5 o en la de la guía de equipo? ¿El rótulo puede ir en un repo público?
7. **`00-Temario/`** (`PLAN` §5.4): ¿lo arma esta fase desde `ART` 2.1.3, o la 1165?
8. **Las anclas en GitHub.** La documentación oficial nombra `<a name="…">` (docs.github.com, «Basic writing and formatting syntax», «Custom anchors», leída hoy); los capítulos usan `<a id="…">` (238 en 55 archivos). Prueba de hoy con `POST api.github.com/markdown`: el `id` sale como `user-content-t-n1-1-2`, igual que `name`. La vista en el repo: SIN VERIFICAR (1165).

## Decisiones de la presidencia (9/12 12:4x), que rigen sobre lo de arriba

1. **Dependencias.** La 1163 ahora depende también de la 1328 y de la 1239 (cargadas a las 12:4x): la cohesión lee después de las costuras. Por eso lo que pida una corrida no va a `COH/Para-La-1328.md`, sino a **`COH/Corridas-Pendientes.md`**. Sigue SIN VERIFICAR en el material, y la presidencia lo lleva a quien pidió con la revisión (1164).
2. **El lector de la guía 1:** en tramos de 300.000 caracteres, en el orden de los cuatro documentos (unos diez lectores), y un lector que une, como en la 1234.
3. **La estimación** se recalcula al lanzar, con `wc -m` de todas las piezas y la misma proporción de los 1.810 sobre 3,4 M. La carga la presidencia y avisa a INFRA. Provisional: unos 3.000.
4. **Lo que no llegue:**
   - la guía 7 va con su parte 1 (1155); la parte 2 (1180) se suma después, con una pasada propia;
   - de la guía 8 (SDD en equipo) entran el id y la lámina en borrador; sus capítulos (1350, tras el OK de quien pidió) también se suman después, con una pasada propia;
   - la línea de la guía 5 que nombra la guía 8 va sin enlace, con «A CONSTRUIR».
5. **El frontmatter** lo escribe la última fase de cada pieza: 1150 (Entorno y Mapas), 1151 (guía 3), 1153 (guía 5), 1221 (guía 2), 1154 (guía 6) y 1180 (guía 7). Las guías 1 y 4 cerraron sin él: lo arma el armador desde `TR` §7 y lo lista (§3.5). **Las tres plantillas de la guía 5 siguen,** con el texto de Spec Kit y el aviso MIT al pie (despacho de la 1153, decisión 9).
6. **La LG-05** va en la carpeta de la guía 5, como lámina complementaria. En `RG/` su rótulo no dice «del PO»: dice **«Variante: SDD continuo»**, con su origen público (Lab-Documentos), por la regla 1 de §2. La guía 8 tiene su propia lámina, la LG-08.
7. **`00-Temario/`** lo arma esta fase, desde `ART` 2.1.3, con la limpieza de la regla 1 (V1).
8. **Las anclas** quedan como `<a id>` (`PL` §5.1). La vista en GitHub se verifica en la 1165; si falla, un script las pasa a `name`.
9. **La guía 8 en la errata** (choque A de la revisión cruzada). Las filas del id N14 van en `ERR` §3 hasta que quien pidió dé el OK al trazado. El aplicador de la errata las pasa a `ART` sólo si el despacho de la 1163 asienta ese OK. Sin el OK, la fila del alcance nuevo (§1) queda «id: pendiente del OK al trazado».
10. **Lo que deja la 1158** (choque C). Las filas de `ART` §7 y `NI` §5 las suma la propia 1158 a `ERR` §2. El enlace de B con `id1-i3` a `id1-i5`, que está en `RG/Integracion/`, es de la 1328. Los enlaces de U-N8.1 a EJ-N8.10 y de U-N1.5 a EJ-N1.16 son de esta fase.
11. **Las horas:** rige la ventana de la base, no las de la carta 036. **V2:** la lista de términos privados llega en el despacho al lanzar y no se copia a ningún informe.
12. **El OK de la guía 8 llegó** (quien pidió, 9/12 13:50): las filas de N14 están en `ERR` §1, y el aplicador de la errata las aplica enteras. Los capítulos (1350) entran en la cohesión si ya cerraron; si no, rige la decisión 4.
13. **El título de la guía 5 es «SDD (Spec Kit)»** (quien pidió, 9/12 14:34; P-9). La cohesión lo aplica en lo que ya está hecho:
    - **la LG-05E:** su título pasa a «C · SDD (Spec Kit)», con su generador y su verificador. Suma una línea con qué es Spec Kit (abierto, lo creó y lo mantiene GitHub) y que no es una norma. La carpeta conserva su nombre;
    - **la serie de contraste:**
      - «SDD (Spec Kit)», la guía 5, con la LG-05E;
      - la variante, con la LG-05 («Variante: SDD continuo» en `RG/`, decisión 6);
      - la evolución, el CDD, que no va a `RG/` porque su repositorio es privado.

      Sus títulos y rótulos se alinean;
    - **la Presentación 001** (`RG/Presentaciones/Presentacion-001/`): en el guion y en la lámina 29 (y en las demás láminas que lo digan), «SDD estándar de la industria» pasa a «SDD (Spec Kit)», con la misma línea sobre Spec Kit;
    - **ningún texto de `RG/`** dice «SDD estándar» ni «estándar de la industria» (sumalo a V1).
