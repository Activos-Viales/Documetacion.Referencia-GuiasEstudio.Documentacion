<a id="u-n7-5"></a>
## U-N7.5 Backlog, priorización e incrementos

Marca PPS: esencial (tarea 4 del Plan de Trabajo) · opcional (la definición de listo, dentro de [T-N7.5.2](#t-n7-5-2))<!-- etapa 6: ART:L988; FPT:L613-L632 -->

**Qué es.** De los capítulos 3 y 4 salieron las historias con sus criterios ([U-N7.3](#u-n7-3)) y las tareas por capa que pide cada una ([U-N7.4](#u-n7-4)). Falta decidir en qué orden se hacen, qué le falta a cada una para poder empezarla y qué versión del sistema se puede mostrar cuando un grupo de ellas está hecho. El Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) lo pide en su tarea 4: «una lista priorizada de historias separada en compromiso, Bloques 1 a 3 del alcance de ampliación y etapas del horizonte, y su reparto en tres incrementos»<!-- etapa 6: FPT:L615-L617 -->. Scrum le da nombre a cada pieza: la lista es el Product Backlog; el trabajo continuo de detallarla, el refinamiento; y la versión que se muestra, el incremento. La priorización no tiene tema propio: es ordenar la lista, y se trata en [T-N7.5.1](#t-n7-5-1).

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->), en el escenario E7 del marco, «Del problema a las tareas del equipo» ([§2](#mr-escenarios)<!-- etapa 6 -->). La tarea 4 es de los tres, y la aprueban los tutores: el de la entidad, con el de la facultad<!-- etapa 6: FPT:L631 -->. También le sirve a quien lee la guía 1 y quiere saber de dónde sale el orden en que el caso cierra sus historias.

**Qué deja.** El Product Backlog del caso ordenado en cinco lugares (compromiso, Bloque 1, Bloque 2, Bloque 3 y horizonte), con lo que le falta a cada ítem, de qué depende y en cuál de los tres incrementos entra; y, para una historia, la lista de los seis puntos del terminado que dice si ya entra al incremento. Se comprueba con la lista de la tarea 4 del Plan y con los seis puntos de la definición de terminado aplicados a un ítem<!-- etapa 6: ART:L988, «lista de T4 y los seis puntos sobre un ítem» -->.

**Qué hay que saber antes.**
- [U-N7.3](#u-n7-3) (esta guía, «Épicas, descubrimiento e historias»): qué es una historia con criterios «dado, cuando, entonces». Las nueve del caso, de HC-1 a HC-9, están dadas en el [Caso de estudio, §3](#cde-historias)<!-- etapa 6 -->.
- [U-N7.4](#u-n7-4) (esta guía, «De la historia a la tarea técnica»): las tareas por capa, que explican por qué un ítem depende de otro.
- [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 --> (guía 2, «Definición de terminado»): los seis puntos del terminado. Quien sigue la ruta de la PPS puede llegar aquí antes: [T-N7.5.3](#t-n7-5-3) los da en una tabla y remite.
- Del [Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->: compromiso, Bloques 1, 2 y 3, Encuentro y período.

**Temas.** [T-N7.5.1 Product Backlog](#t-n7-5-1) · [T-N7.5.2 Refinamiento](#t-n7-5-2) · [T-N7.5.3 Incremento y terminado](#t-n7-5-3)

La lista del caso, de arriba abajo, con sus tres incrementos (EJ-N7.8). Arriba, el detalle; abajo, la idea:

```mermaid
flowchart TB
  C["Compromiso · HC-1 a HC-9<br/>con criterios completos"] --> B1["Bloque 1 · 8 ítems<br/>sólo listados"]
  B1 --> B2["Bloque 2 · 8 ítems<br/>sólo listados"]
  B2 --> B3["Bloque 3 · 7 objetivos<br/>si quedan horas"]
  B3 --> H["Horizonte · Etapas 1 a 5<br/>propuestas para otros planes"]
  C -.-> I1["1.º incremento<br/>Encuentro 3, 51 h"]
  B1 -.-> I2["2.º incremento<br/>Encuentro de ampliación 1, 92 h"]
  B2 -.-> I3["3.º incremento<br/>Encuentro de ampliación 2, 128 h"]
```

<a id="t-n7-5-1"></a>
### T-N7.5.1 Product Backlog

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.8 (AC), EJ-N7.2 (E), EJ-N7.1 (E, ver [T-N7.1.3](#t-n7-1-3))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué es el Product Backlog, cómo se ordena el del caso en los cinco lugares que pide el Plan y cuándo una dependencia le gana al valor.

**Qué se necesita.** Las historias HC-1 a HC-9 ([U-N7.3](#u-n7-3)) y saber qué tareas por capa pide una historia ([U-N7.4](#u-n7-4)).

Con las historias escritas aparece la tentación de hacer un plan cerrado: todas las historias, su orden y sus fechas, decididos al principio. Scrum propone otra cosa: una sola lista, ordenada de arriba abajo, que cambia a medida que el equipo aprende. Arriba van los ítems que se van a hacer pronto, con todo su detalle; abajo, ideas apenas nombradas. En el caso, el Plan de Trabajo reparte esa lista en cinco lugares, del compromiso de 60 horas a las etapas que quedan para otros planes. Esta sección muestra la lista completa del caso, cómo se lee y cómo se comprueba que su orden no se contradice.

#### 2. Definición

Dos términos de apoyo. Un **ítem** del backlog es cada renglón de la lista: una historia, un objetivo que todavía no es historia, una investigación. Una **dependencia**, aquí, es un ítem que tiene que estar hecho antes que otro; cómo se declara y se vigila lo enseña [T-N7.7.3](#t-n7-7-3).

**¿Qué trabajo conocido existe para hacer evolucionar el producto?**

**Respuesta: el Product Backlog, una lista ordenada y emergente de lo que el producto necesita.**

Resuelve dónde está el trabajo: hay una sola lista, y lo que no está en ella no se hace. *The Scrum Guide* (Ken Schwaber y Jeff Sutherland, versión de noviembre de 2020; en adelante, la Scrum Guide) la define así: «The Product Backlog is an emergent, ordered list of what is needed to improve the product. It is the single source of work undertaken by the Scrum Team.» Es decir: una lista emergente y ordenada de lo que hace falta para mejorar el producto, y la única fuente del trabajo del equipo (traducción de esta guía). «Emergente» quiere decir que la lista crece y cambia con lo que se aprende; «ordenada», que cada ítem tiene un lugar, uno arriba de otro. Quién la ordena: la Scrum Guide se lo asigna al Product Owner, que responde, entre otras cosas, por «Ordering Product Backlog items». En el caso, la lista la arman los tres practicantes y la aprueban los tutores, que son el análogo parcial del Product Owner ([Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->). **Qué no es:** un plan completo del proyecto. El mapa del recorrido lo dice en su paso 5, «el Product Backlog no es un plan completo del proyecto.», y resume la idea de Scrum con una frase: «Sabemos hacia dónde vamos, pero vamos refinando el camino mientras aprendemos.» (EJ-N7.1). Tampoco es el cronograma, que ubica el trabajo en horas ([U-N7.7](#u-n7-7)). Ni el Sprint Backlog, que reúne los ítems elegidos para un período con su objetivo y el plan para entregarlos ([T-N7.6.3](#t-n7-6-3)): sale de esta lista, pero es otra. Y no es, sin aclararlo, la «hoja de ruta»: la tarea 4 del Plan llama así a esta lista («Proponer la hoja de ruta de la práctica: una lista priorizada de historias…»), pero el glosario del Plan da a «hoja de ruta» otro sentido, el «Ordenamiento del sistema completo en una etapa base y cinco etapas del horizonte, con sus dependencias», que ordena etapas y no ítems<!-- etapa 6: FPT:L615; FPT:L2361 -->.

**¿Qué parte del trabajo se promete con las horas mínimas de la práctica, qué parte se hace si sobran horas y qué parte queda para otros planes?**

**Respuesta: los cinco lugares de la lista del caso, en este orden: compromiso, Bloque 1, Bloque 2, Bloque 3 y horizonte.**

Resuelve que la lista diga, además del orden, qué se promete. El Plan la pide «separada en compromiso, Bloques 1 a 3 del alcance de ampliación y etapas del horizonte» (tarea 4). El compromiso es lo que se entrega y se evalúa con 60 h ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->). Los tres Bloques forman el alcance de ampliación, que «se aborda con las horas que cada practicante cumpla por encima del mínimo, hasta las doscientas que prevé el organismo» (Plan, §2.3): los Bloques 1 y 2 completan la etapa base, y el Bloque 3 la excede; de él, «Lo que se logre se reconoce y lo que no, queda para la Etapa 1» (§2.3). El horizonte son cinco etapas que el Plan deja como propuesta: cada una «no es un compromiso de esta práctica» (Anexo A.5)<!-- etapa 6: FPT:L299-L307; FPT:L1390-L1391 -->. Dentro de cada lugar también hay un orden. **Qué no es:** una clasificación por importancia. La guía de estudio de Scrum de Lab-Documentos (EJ-N7.2) agrupa las historias con MoSCoW, en cuatro grupos (Must Have, Should Have, Could Have y Won't Have v1), y advierte: «si todo es Must Have, no hay priorización real.» Un grupo dice cuánto importa un ítem, pero no cuál va primero dentro del grupo; la lista del caso dice las dos cosas. Tampoco son los incrementos: hay cinco lugares y tres incrementos, porque el Bloque 3 y el horizonte no tienen incremento propio ([T-N7.5.3](#t-n7-5-3)).

**El orden y sus excepciones.** El orden sigue el valor para el organismo, salvo donde una dependencia obliga: un ítem que necesita otro va después, aunque valga más. En la lista del caso, la geometría de los tramos va primera en el Bloque 1 porque el mapa, la corrección desde QGIS (un programa de mapas de escritorio) y las capas la necesitan, y el Plan la pone como hito a las 68 h<!-- etapa 6: FPT §7, tabla de la ampliación; PC:L399 -->. Que ningún ítem dependa de uno de más abajo se comprueba con una orden (parte 4).

El artefacto que deja esta sección, la lista ordenada en cinco lugares, es lo que usa la pregunta siguiente: ¿qué actividad continua le agrega detalle, orden y tamaño a cada ítem hasta que se puede elegir? ([T-N7.5.2](#t-n7-5-2)).

#### 3. Aplicación por escenario

E1 a E7 son los escenarios del [Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->, y C1 a C5, sus contextos ([§3](#mr-contextos)<!-- etapa 6 -->).

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La lista del caso, 37 ítems en cinco lugares: el entregable de la tarea 4 del Plan | C3: el lugar del ítem es su alcance (compromiso, Bloques 1 y 2, o Bloque 3) |
| E1, E2 | El tramo y el bacheo, de HC-1 a HC-6, son los seis primeros ítems del compromiso | C4: la superficie va dentro de HC-2 y no cambia el orden |
| E3 | La corrección de la geometría desde QGIS y su fecha y autor son los ítems 11 y 12 del Bloque 1, después de la geometría (10) | C3: Bloque 1 |
| E4 | HC-9, levantar el sistema desde cero, va última en el compromiso: sólo prueba algo cuando existe lo que hay que levantar | — |
| E5, E6 · No aplica | Son la extensión opcional `X` del caso; la lista sólo la roza en el horizonte, con la Etapa 5, «Inventario móvil», que es propuesta para otro plan | — |

En C1 hay diferencia. La línea B (este método) ordena todo el trabajo en un Product Backlog. El desarrollo guiado por especificaciones de la línea C, SDD (Spec Kit), parte de una funcionalidad y no trae backlog: un cambio es una spec nueva o revisada, no un ítem nuevo en la lista. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6: RN8 §5 -->. Con SDD, cómo se reparte el trabajo está en la guía 8 ([T-N14.1.2](#t-n14-1-2)<!-- etapa 6 -->); su relación con Scrum es allí una hipótesis ([T-N14.1.3](#t-n14-1-3)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N7.8 (AC).** El Product Backlog del caso: compromiso, Bloques y horizonte. Demuestra la lista que pide la tarea 4 del Plan, ordenada en cinco lugares, con el incremento de cada ítem, lo que le falta y de qué depende. Precondiciones: las historias HC-1 a HC-9 del caso de estudio; para leer «Depende de», las tareas por capa de [U-N7.4](#u-n7-4); para la verificación, una terminal con `awk` y `grep` (Linux, macOS o Git Bash en Windows). Resultado esperado: 37 ítems (9 en el compromiso, 8 en el Bloque 1, 8 en el Bloque 2, 7 en el Bloque 3 y 5 en el horizonte), en orden de lugar y sin ninguna dependencia hacia abajo. Dónde: `Ejemplos/03-Tradicional/EJ-N7.8-Backlog-Priorizado/`, en este repositorio, con `README.md`, `Backlog-Priorizado.md` y `SALIDA.md`<!-- etapa 6: revisión del commit que agrega los cambios del ejemplo; la anterior es 7cbcc15 -->. Es un documento: no se ejecuta, y su `SALIDA.md` registra la verificación del documento contra su lista, con la fecha.

La lista, entera, como está en `Backlog-Priorizado.md`. «Lugar en el backlog» toma uno de cinco valores; «Refinamiento» dice qué le falta al ítem para poder elegirlo en un período ([T-N7.5.2](#t-n7-5-2)). Dos nombres que aparecen en ella: OpenStreetMap, un mapa del mundo libre y abierto, que el mapa web del caso usa de fondo; y KMZ, un archivo comprimido de capas geográficas ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->):

| Orden | Ítem | Lugar en el backlog | Incremento | Refinamiento | Depende de |
| --- | --- | --- | --- | --- | --- |
| 1 | HC-1 · Consultar zonas y rutas | Compromiso | 1.º | Con criterios en el caso | — |
| 2 | HC-2 · Dar de alta un tramo con su superficie | Compromiso | 1.º | Con criterios en el caso | — |
| 3 | HC-3 · Consultar un tramo y los tramos de una ruta | Compromiso | 1.º | Con criterios en el caso | 2 |
| 4 | HC-4 · Modificar un tramo | Compromiso | 1.º | Con criterios en el caso | 2, 3 |
| 5 | HC-5 · Dar de alta un bacheo sobre un tramo | Compromiso | 1.º | Con criterios en el caso | 2 |
| 6 | HC-6 · Modificar un bacheo | Compromiso | 1.º | Con criterios en el caso | 5 |
| 7 | HC-7 · Quien consulta ve todo y no modifica | Compromiso | 1.º | Con criterios en el caso | 2, 5 |
| 8 | HC-8 · Fecha y autor sin suplantación | Compromiso | 1.º | Con criterios en el caso | 2, 4, 5, 6 |
| 9 | HC-9 · Levantar el sistema desde cero en otra computadora | Compromiso | 1.º | Con criterios en el caso | 1 a 8 |
| 10 | Geometría de los tramos | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 2 |
| 11 | Corrección de la geometría desde QGIS, con cuentas individuales | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 10 |
| 12 | Fecha y autor por la vía de QGIS | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 8, 11 |
| 13 | Segundo tipo de elemento: señal horizontal | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 5 |
| 14 | Bajas lógicas | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 2, 5 |
| 15 | Mapa web de consulta sobre OpenStreetMap | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 10 |
| 16 | Sólo lectura desde QGIS y capas publicadas, con la cuenta de consulta | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 10 |
| 17 | Respaldo probado | Bloque 1 | 2.º | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) | 9 |
| 18 | Alta de tramos desde QGIS con ruta y código, su completado y la corrección del código | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 11 |
| 19 | Estado de tramo incompleto | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 18 |
| 20 | Tercer tipo de elemento: señal vertical | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 13 |
| 21 | Cuarto tipo de elemento: banquina | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 13 |
| 22 | Quinto tipo de elemento: alcantarilla | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 13 |
| 23 | Sexto tipo de elemento: defensa | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 13 |
| 24 | Control de tipos del mapa y capas publicadas de los elementos | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 15, 20 |
| 25 | Capa de cruce y archivo KMZ en QGIS, y prueba exploratoria del costo de importar KMZ, en una rama que no se integra, de 4 h como máximo | Bloque 2 | 3.º | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) | 10 |
| 26 | Ficha del tramo en el visualizador | Bloque 3 | — | Objetivo: se vuelve historia si quedan horas | 15 |
| 27 | Importación de archivos KMZ al sistema (opcional) | Bloque 3 | — | Objetivo: se vuelve historia si quedan horas | 25 |
| 28 | Alta, modificación y baja de zonas y rutas desde el panel | Bloque 3 | — | Objetivo: se vuelve historia si quedan horas | 1 |
| 29 | Proyecto de QGIS guardado en la base | Bloque 3 | — | Objetivo: se vuelve historia si quedan horas | 16 |
| 30 | Pantalla de alta de usuarios | Bloque 3 | — | Objetivo: se vuelve historia si quedan horas | 7 |
| 31 | Listado de inventario exportable | Bloque 3 | — | Objetivo: se vuelve historia si quedan horas | 5 |
| 32 | Análisis preliminar de la Etapa 2 | Bloque 3 | — | Objetivo: se vuelve historia si quedan horas | 1 a 25 |
| 33 | Etapa 1 · Inventario web completo | Horizonte | — | Propuesta: la estima el plan siguiente | 10 a 32 |
| 34 | Etapa 2 · Evaluación y priorización | Horizonte | — | Propuesta: la estima el plan siguiente | 33 |
| 35 | Etapa 3 · Planificación anual | Horizonte | — | Propuesta: la estima el plan siguiente | 34 |
| 36 | Etapa 4 · Tipos restantes y consolidación | Horizonte | — | Propuesta: la estima el plan siguiente | 33 |
| 37 | Etapa 5 · Inventario móvil | Horizonte | — | Propuesta: la estima el plan siguiente | 13, 20 a 23, 33 |

Cómo se lee:
- **Arriba, el detalle; abajo, la idea.** Las historias del compromiso traen criterios «dado, cuando, entonces» en el caso. Las de los Bloques 1 y 2 sólo están listadas: el Plan dice que «se listan priorizadas y se completan al empezar cada bloque» (Anexo D.2)<!-- etapa 6: FPT:L1783-L1784 -->. La tarea 2 del Plan pide algo más: listarlas «con su título y su criterio principal». EJ-N7.8 trae sólo el título, porque el caso todavía no da esas historias; el criterio principal se completa en el ejercicio de [T-N7.5.2](#t-n7-5-2), parte 4. El Bloque 3 es una lista de objetivos, y el horizonte, una lista de propuestas.
- **Cinco lugares, tres incrementos.** Las columnas «Lugar» e «Incremento» no son la misma: el Bloque 3 y el horizonte van con «—» ([T-N7.5.3](#t-n7-5-3)).
- **Dónde el orden no es por valor.** El documento lo dice ítem por ítem: la geometría (10) va primera en el Bloque 1, porque la necesitan el mapa (15), la corrección desde QGIS (11) y las capas (16); HC-9 (9) va última en el compromiso, porque «Levantar el sistema desde cero sólo prueba algo cuando existe lo que hay que levantar»; la matriz de permisos de la cuenta de consulta se define al empezar el Bloque 1, antes de 16; y el control de tipos del mapa (24) necesita el mapa (15) y más de un tipo cargado (20).
- **Si las horas no alcanzan.** Los tipos de elemento van en el orden del organismo (13 y 20 a 23), y si no se llega, quedan sin abordar «siempre los últimos de la lista —la defensa y después la alcantarilla—, por acta y con aviso al organismo» (Plan, §2.3)<!-- etapa 6: FPT:L311-L312 -->. En la lista son los ítems 23 y 22: el recorte se lee de abajo hacia arriba.

**Para comprobar la lista.** Desde la raíz de este repositorio, se entra a la carpeta del ejemplo y se corren las cuatro órdenes de su `README.md`:

```bash
cd Ejemplos/03-Tradicional/EJ-N7.8-Backlog-Priorizado
```

```bash
# 1. Cada fila de la lista tiene uno de los cinco lugares
awk -F'|' '$2 ~ /^ [0-9]+ $/ {print $4}' Backlog-Priorizado.md | sort | uniq -c
# 2. Los lugares van en orden: ningún ítem queda arriba de uno de un lugar anterior
awk -F'|' '$2 ~ /^ [0-9]+ $/ {gsub(/^ | $/,"",$4); r["Compromiso"]=1; r["Bloque 1"]=2; r["Bloque 2"]=3; r["Bloque 3"]=4; r["Horizonte"]=5; if (!($4 in r)) {print "lugar desconocido en", $2; m=1} else if (r[$4]<u) {print "fuera de orden:", $2, $4; m=1}; u=r[$4]} END {exit m}' Backlog-Priorizado.md && echo "orden: bien"
# 3. Las nueve historias del caso están en la lista, cada una una sola vez
awk -F'|' '$2 ~ /^ [0-9]+ $/' Backlog-Priorizado.md | grep -o 'HC-[0-9]' | sort | uniq -c
# 4. Ninguna dependencia apunta a un ítem de más abajo
awk -F'|' '$2 ~ /^ [0-9]+ $/ {n=$2+0; s=$7; while (match(s, /[0-9]+/)) {d=substr(s,RSTART,RLENGTH)+0; if (d>=n) {print "depende de uno posterior:", n, "->", d; m=1}; s=substr(s,RSTART+RLENGTH)}} END {exit m}' Backlog-Priorizado.md && echo "dependencias: bien"
```

La salida capturada (`SALIDA.md`, 2026-12-09, con GNU Awk 5.2.1 y GNU grep 3.11 en Linux) es ésta, con código de salida 0:

```text
      8  Bloque 1 
      8  Bloque 2 
      7  Bloque 3 
      9  Compromiso 
      5  Horizonte 
orden: bien
      1 HC-1
      1 HC-2
      1 HC-3
      1 HC-4
      1 HC-5
      1 HC-6
      1 HC-7
      1 HC-8
      1 HC-9
dependencias: bien
```

La primera orden cuenta los ítems por lugar; la segunda dice si los lugares van en orden; la tercera, que cada historia del caso está una sola vez; la cuarta, que ninguna dependencia apunta hacia abajo. Con el `awk` de macOS no se corrieron: SIN VERIFICAR.

Lo que la orden 4 no ve: toma como número de ítem cualquier número de la columna «Depende de», también el que está dentro de un texto. Una dependencia escrita «Bloque 3» en la fila 20 pasa como el ítem 3, sin aviso (`SALIDA.md`, falla C), y una escrita sólo con palabras («la geometría») no se controla. Por eso la columna lleva sólo números de fila, y lo que no es un ítem, como los datos iniciales de HC-1 y HC-2, va en el párrafo que el documento pone antes de la lista.

**La falla provocada.** En una copia, fuera del repositorio, la fila 28 (Bloque 3) se movió arriba de la fila 10. La orden 2 dio esto y terminó con código 1:

```text
fuera de orden:  10  Bloque 1
```

En otra copia, HC-5 (fila 5) pasó a depender de «2, 9». La orden 4 dio esto, también con código 1:

```text
depende de uno posterior: 5 -> 9
```

Un ítem que depende de uno de más abajo no se puede hacer en el orden de la lista: la orden lo marca antes de que lo descubra el equipo.

**EJ-N7.2 (E).** La guía de estudio de Scrum de Lab-Documentos. Demuestra un Product Backlog de un dominio ajeno al caso, un sistema de turnos para una clínica, con las historias agrupadas por MoSCoW. Precondiciones: ninguna; se lee. Resultado esperado: en «Paso 3 — Construir el Product Backlog (User Stories + MoSCoW)», la tabla de los cuatro grupos y su regla práctica; en «Ejemplo A — Sistema de turnos para una clínica», un backlog de diez historias (US, de *User Story*, historia de usuario), de US-01 a US-10: cinco Must Have, dos Should Have, dos Could Have y una Won't Have v1. Lo que conviene mirar: la columna «Prioridad» agrupa, y el ejemplo no dice qué decide el orden dentro de un grupo. Dónde: repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/Scrum-Guide/Estudio-Guide.md`, en `82b2fe1`.

**EJ-N7.1 (E, ver [T-N7.1.3](#t-n7-1-3)).** El mapa del recorrido. Esta sección usa tres cosas de él. En el tercio medio, a la derecha, el paso 5, «Se convierten funcionalidades en elementos del backlog», con la frase «el Product Backlog no es un plan completo del proyecto.» y los tipos de ítem que puede tener la lista: Funcional, Técnico, Calidad, Seguridad, Investigación y Bugs (errores). En el tercio inferior, a la derecha, el recuadro que empieza «el Product Backlog está "vivo".», sigue con «después de cada Sprint se incorpora el aprendizaje, aparecen nuevas necesidades, se corrigen prioridades y se refinan historias existentes.» y termina con «el plan queda definido al inicio del proyecto.». Esa última línea contradice todo lo anterior del mismo recuadro, y es la versión mala de la parte 6. Dónde: `02-Mapa-Conceptual/mapa-simple.png`, en este repositorio, revisión `7cbcc15`. Los ejemplos del mapa son de un dominio ajeno al caso, que esta guía no copia.

#### 5. Preguntas guía

- ¿Qué entra al compromiso, y por qué HC-9 va última?
  *Pista:* las filas 1 a 9 de la lista y la viñeta «Dónde el orden no es por valor» de la parte 4.
- El tutor de la entidad quiere ver el mapa cuanto antes y propone subir «Mapa web de consulta sobre OpenStreetMap» (15) arriba de «Geometría de los tramos» (10). ¿Qué le respondés, y cómo lo mostrás sin discutir?
  *Pista:* la columna «Depende de» de la fila 15, el párrafo «El orden y sus excepciones» de la parte 2 y la orden 4 de la parte 4.
- Te pasan un backlog de treinta historias, todas Must Have. ¿Qué le falta para ser una lista ordenada, y qué le pedirías al equipo?
  *Pista:* el «qué no es» del segundo bloque de la parte 2 y la regla práctica de EJ-N7.2.
- Si al cerrar el Bloque 2 sobran horas, ¿de dónde sale el trabajo siguiente, y qué pasa con lo que no se llegue a hacer?
  *Pista:* la cita del Plan, §2.3, en el segundo bloque de la parte 2, y las filas 26 a 33.
- ¿Cuándo no aplica? Cuando el trabajo es uno solo, de alcance cerrado, y nada de lo que se aprenda lo va a cambiar: no hay nada que ordenar ni que emerja. Es criterio de esta guía.
  *Pista:* qué quiere decir «emergente» en el primer bloque de la parte 2.

#### 6. Criterios de calidad

Los pares que no llevan fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «el plan queda definido al inicio del proyecto.» (la última línea del recuadro del mapa, EJ-N7.1) | «an emergent, ordered list of what is needed to improve the product»: un ítem del Bloque 3 que no se alcanza baja a la Etapa 1 |
| Treinta historias marcadas Must Have | Los mismos ítems numerados del 1 al 30, cada uno en uno de los cinco lugares |
| Ítems que son capas: «Base de datos», «API», «Pantallas» | Ítems que son historias, cada una una porción vertical ([T-N7.4.3](#t-n7-4-3)): «HC-2 · Dar de alta un tramo con su superficie» |
| HC-5 depende de un ítem que está más abajo | Ninguna dependencia apunta hacia abajo, y una orden lo comprueba |
| Todos los ítems con el mismo detalle, o ninguno con detalle | Arriba, criterios completos; en los Bloques 1 y 2, título y criterio principal (tarea 2 del Plan); en el horizonte, una propuesta |

**Antipatrones.** Escribir el backlog una vez y no volver a tocarlo; no marcar dónde termina el compromiso y mezclar lo prometido con lo deseable; ordenar sólo por valor sin mirar lo que cada ítem necesita; detallar ítems del horizonte que quizás nunca se hagan; tener dos listas, una en una planilla y otra en el tablero de incidencias, que se contradicen.

**Puntos clave.**
- El Product Backlog es una sola lista, ordenada y emergente.
- En el caso tiene cinco lugares: compromiso, Bloques 1, 2 y 3, y horizonte.
- El orden sigue el valor, salvo cuando una dependencia obliga.
- No es el plan completo del proyecto: cambia con lo que se aprende.

#### 7. Anexo

Cada ítem de la lista que es una historia se escribe con la plantilla de la guía, `Plantilla-Historia-De-Usuario.md`, que se presenta en [T-N7.3.3](#t-n7-3-3). Este tema completa su campo «Lugar en el backlog». Las columnas de la lista, comentadas:

| Columna | Pregunta que la completa |
| --- | --- |
| Orden | ¿Qué ítem va inmediatamente arriba de éste, y por qué ése? |
| Ítem | ¿Qué historia es, con su id, o qué objetivo que todavía no es historia? |
| Lugar en el backlog | ¿Compromiso, Bloque 1, 2 o 3, u horizonte? (el campo de la plantilla) |
| Incremento | ¿En qué versión demostrable entra? ([T-N7.5.3](#t-n7-5-3)) |
| Refinamiento | ¿Qué falta para poder elegirlo en un período? ([T-N7.5.2](#t-n7-5-2)) |
| Depende de | ¿Qué ítem de más arriba tiene que estar hecho antes? |

**Lista de verificación.**
- [ ] Cada ítem tiene orden, lugar, incremento, refinamiento y dependencias.
- [ ] Los lugares son cinco y van en orden: compromiso, Bloque 1, Bloque 2, Bloque 3 y horizonte (orden 2).
- [ ] El compromiso es el 1.º incremento; los Bloques 1 y 2, el 2.º y el 3.º; el Bloque 3 y el horizonte no tienen incremento.
- [ ] Las historias del compromiso traen sus criterios; las de los Bloques 1 y 2, al menos título y criterio principal (tarea 2 del Plan).
- [ ] Ninguna dependencia apunta hacia abajo (orden 4).
- [ ] Los tipos de elemento siguen el orden del organismo, y el recorte se lee de abajo hacia arriba.

**Fuentes.**
- *The Scrum Guide*, Ken Schwaber y Jeff Sutherland, noviembre de 2020, licencia CC BY-SA 4.0: <https://scrumguides.org/scrum-guide.html>, consultada el 2026-12-09.
- La guía de estudio de Scrum del repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/Scrum-Guide/Estudio-Guide.md`, en `82b2fe1` (EJ-N7.2).
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.8-Backlog-Priorizado/` (EJ-N7.8); `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1); `01-Marco-De-Referencia/Marco-De-Referencia.md`, §2, §3, §4 y §9; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2.

<a id="t-n7-5-2"></a>
### T-N7.5.2 Refinamiento

Marca PPS: esencial (el refinamiento) · opcional (la definición de listo) · Escenarios: E7 · Ejemplos: EJ-N7.2 (E, ver [T-N7.5.1](#t-n7-5-1)), EJ-N7.8 (AC, ver [T-N7.5.1](#t-n7-5-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué es refinar un ítem, por qué es una actividad continua y no un paso al final del período, y cuándo un ítem está en condiciones de elegirse.

**Qué se necesita.** La lista ordenada de [T-N7.5.1](#t-n7-5-1).

En la lista del caso, nueve ítems traen criterios completos y veintiocho no: de los Bloques para abajo hay títulos, objetivos y propuestas. Eso no es un descuido. Detallar hoy un ítem que se va a hacer dentro de ochenta horas es trabajo que puede tirarse, porque para entonces se habrá aprendido algo que lo cambia. Lo que lleva un ítem de «sólo listado» a «se puede elegir» es el refinamiento: el equipo lo parte, le escribe criterios y lo estima, poco antes de necesitarlo. El Plan de Trabajo le pone horas: la preparación de cada Bloque. Esta sección muestra cómo se refina un ítem del caso y qué lugar tiene la definición de listo, que muchos equipos usan y la Scrum Guide no nombra.

#### 2. Definición

Un término de apoyo. El **tamaño** de un ítem es cuánto trabajo pide. En este proyecto se expresa en horas, porque el Plan cuenta en horas acumuladas ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->); expresarlo así y no en puntos es criterio de esta guía.

**¿Qué actividad continua agrega detalle, orden y tamaño a los ítems hasta que se pueden elegir?**

**Respuesta: el refinamiento del Product Backlog.**

Resuelve que los ítems de arriba estén listos cuando se los necesita, sin detallar de antemano los de abajo. La Scrum Guide lo define así: «Product Backlog refinement is the act of breaking down and further defining Product Backlog items into smaller more precise items. This is an ongoing activity to add details, such as a description, order, and size.» Es decir: partir los ítems y definirlos mejor, en ítems más chicos y precisos, como una actividad continua que les agrega descripción, orden y tamaño (traducción de esta guía). Y aclara quién estima: «The Developers who will be doing the work are responsible for the sizing.», los que van a hacer el trabajo. En el Plan, el refinamiento tiene horas propias. La tarea 2 dice: «Las historias del compromiso se redactan completas; las de los bloques de ampliación se listan priorizadas, con su título y su criterio principal, y se completan al empezar cada bloque»<!-- etapa 6: FPT:L566-L568 -->. Cada bloque empieza con cuatro horas de preparación, para «completar sus historias, ajustar el diseño» (§7)<!-- etapa 6: FPT:L871 -->. El Plan lo justifica con la Scrum Guide, que cita en su bibliografía: es lo que «corresponde a un plan incremental» (Anexo D.2)<!-- etapa 6: FPT:L1784-L1785; FPT:L2444 -->. **Qué no es:** un evento al final del período. El mapa del recorrido pone «Backlog Refinement» como el último paso, después de «Sprint Retrospective» (EJ-N7.1); la Scrum Guide dice que es «an ongoing activity», y no lo cuenta entre sus eventos, que son cinco: el Sprint, el Sprint Planning, el Daily Scrum, la Sprint Review y la Sprint Retrospective. Tampoco es reescribir toda la lista: se refina lo que se va a elegir pronto.

**¿Cuándo está un ítem en condiciones de entrar a un período?**

**Respuesta: cuando el equipo puede terminarlo dentro de un período; la Scrum Guide dice que entonces está «ready for selection», listo para elegirse.**

Resuelve que el período no empiece con trabajo que nadie entiende. La Scrum Guide lo dice así: «Product Backlog items that can be Done by the Scrum Team within one Sprint are deemed ready for selection in a Sprint Planning event. They usually acquire this degree of transparency after refining activities.» Es decir: un ítem que el equipo puede terminar dentro de un Sprint se considera listo para elegirse en el Sprint Planning, y suele llegar a ese punto después del refinamiento (traducción de esta guía). Algunos equipos escriben esa condición como una lista de control, la **definición de listo** (*Definition of Ready*, DoR). La Scrum Guide no la nombra: en su versión web, el texto exacto «Definition of Ready» aparece 0 veces, y «ready for selection», 1 (búsqueda en el código HTML de esa página; no se revisaron traducciones ni otras ediciones). Para la PPS es opcional: así la marca la ficha de esta unidad en el temario<!-- etapa 6: ART:L988, «DoR opcional» -->. EJ-N7.2 trae una, con la regla «Si una historia no cumple el DoR, no entra al Sprint Planning.». **Qué no es:** la definición de terminado. La misma guía de Lab-Documentos lo resume: «DoR = condiciones para *empezar* a construir. DoD = condiciones para *terminar* de construir.» La de terminado es obligatoria y la enseña [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->; la de listo, si se usa, es un acuerdo del equipo.

El artefacto que deja esta sección, un ítem refinado (con su descripción, sus criterios, su tamaño y sus dependencias), es lo que se elige para un período ([U-N7.6](#u-n7-6)) y lo que, una vez hecho, entra o no al incremento, que es la pregunta siguiente: ¿qué versión demostrable sale de este período? ([T-N7.5.3](#t-n7-5-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La columna «Refinamiento» de la lista del caso dice qué le falta a cada ítem y cuándo se completa | C3: el compromiso se refina en la tarea 2; el Bloque 1, en su preparación (61 a 64 h); el Bloque 2, en la suya (93 a 96 h); el Bloque 3 se vuelve historia si quedan horas; el horizonte no se estima: sus etapas no llevan «dotación ni duración» (Anexo A.5) |
| E1, E2 | HC-1 a HC-6 ya están refinadas: el caso trae sus criterios | C4: los valores del catálogo de superficie que usa HC-2 están en el caso, §5.2 |
| E3 | La corrección de la geometría desde QGIS (11) se refina en la preparación del Bloque 1, junto con la matriz de permisos de la cuenta de técnico | C3: Bloque 1 |
| E4 | HC-9 ya está refinada: su criterio pide levantar el sistema en otra computadora y repetir HC-1 a HC-4 | — |
| E5, E6 · No aplica | Son la extensión opcional `X`: no hay ítem que refinar en la lista de la tarea 4 | — |

En C1 hay diferencia. La línea B aclara las dudas de un ítem refinándolo, antes de elegirlo para un período. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6: RN8 §5, fila «Dudas» -->, que pone el refinamiento junto al paso de SDD (Spec Kit) que aclara las dudas de una spec, como analogía y no como equivalencia.

#### 4. Ejemplos concretos

**EJ-N7.8 (AC, ver [T-N7.5.1](#t-n7-5-1)).** Lo que usa esta sección es su columna «Refinamiento». Tiene un valor por lugar, y se lee de arriba abajo como una escalera de detalle:

| Filas | Lugar | «Refinamiento», literal |
| --- | --- | --- |
| 1 a 9 | Compromiso | Con criterios en el caso |
| 10 a 17 | Bloque 1 | Sólo listado: se completa en la preparación del Bloque 1 (61 a 64 h) |
| 18 a 25 | Bloque 2 | Sólo listado: se completa en la preparación del Bloque 2 (93 a 96 h) |
| 26 a 32 | Bloque 3 | Objetivo: se vuelve historia si quedan horas |
| 33 a 37 | Horizonte | Propuesta: la estima el plan siguiente |

El documento avisa algo más: la tarea 2 pide listar las historias de los Bloques «con su título y su criterio principal», y el ejemplo da sólo el título, porque el caso de estudio todavía no trae esas historias. Escribir el criterio principal de cada una queda como ejercicio.

**El paso del caso: refinar el ítem 15** (ILUSTRATIVO: la historia y su criterio son redacción de esta guía; el caso no da las historias de los Bloques). Así queda el ítem «Mapa web de consulta sobre OpenStreetMap» después de llevarlo al punto que pide la tarea 2, título y criterio principal:

```markdown
Ítem 15 · Bloque 1 · 2.º incremento · Depende de: 10

Título: Ver los tramos de una ruta sobre el mapa
Como persona de consulta, quiero ver los tramos de una ruta dibujados
sobre un mapa de OpenStreetMap, para ubicarlos en el camino.

Criterio principal:
- Dado un tramo de la ruta RN9999 con su geometría integrada,
  cuando abro el mapa de esa ruta,
  entonces veo el tramo dibujado sobre el mapa base.

Falta, para elegirlo en un período: los demás criterios y el tamaño en horas.
Se completa en la preparación del Bloque 1 (61 a 64 h).
```

Qué cambió: el ítem ya dice quién lo usa, para qué y cómo se comprueba lo principal, y su dependencia (10, la geometría) queda a la vista en el criterio. Qué le falta: el resto de los criterios y el tamaño, que estiman en la preparación del Bloque 1 quienes lo van a hacer. El tramo `RN9999` es un dato del [Caso de estudio, §3.1](#cde-datos-ejemplo)<!-- etapa 6 -->, ILUSTRATIVO como todos los del caso.

**EJ-N7.2 (E, ver [T-N7.5.1](#t-n7-5-1)).** Lo que usa esta sección: el «Paso 4 — Definir el DoR y el DoD», con sus dos listas y la «Diferencia clave»; y, en el «Ejemplo A — Sistema de turnos para una clínica», la nota que dice cuándo se escriben los criterios: «Los criterios de aceptación se elaboran durante el refinamiento, antes de que la US entre al sprint.». La lista de DoR del ejemplo pide, entre otros puntos, que la historia tenga criterios escritos, que esté «estimada en Story Points por el equipo» (los Story Points son una unidad relativa de esfuerzo) y que sus dependencias técnicas estén identificadas.

#### 5. Preguntas guía

- ¿Qué le falta al ítem 11 para poder elegirlo en un período, y cuándo se completa según el Plan?
  *Pista:* la columna «Refinamiento» de la fila 11 y la cita de la tarea 2 en el primer bloque de la parte 2.
- Un compañero propone una reunión de refinamiento después de la Retrospective, como en el mapa. ¿Qué le contestás con la Scrum Guide?
  *Pista:* el «qué no es» del primer bloque de la parte 2.
- ¿Conviene usar en el caso la DoR de EJ-N7.2 tal como está? ¿Qué punto no encaja con un plan que cuenta en horas?
  *Pista:* el término de apoyo «tamaño» de la parte 2, la lista de EJ-N7.2 en la parte 4 y la DoR comentada de la parte 7.
- Refiná el ítem 10, «Geometría de los tramos», hasta el punto que pide la tarea 2. ¿De qué historia del compromiso tomás la forma?
  *Pista:* el ítem 15 refinado de la parte 4 y la fila 2 de la lista de [T-N7.5.1](#t-n7-5-1).
- ¿Cuándo no aplica? El refinamiento, a un ítem que nadie va a elegir pronto, como los del horizonte: detallarlo hoy es trabajo que puede tirarse. La definición de listo, cuando el equipo es chico y refina el ítem con quien lo va a hacer: la conversación alcanza. Las dos cosas son criterio de esta guía.
  *Pista:* la fila E7 de la parte 3, para el horizonte; y la marca opcional del segundo bloque de la parte 2.

#### 6. Criterios de calidad

Los pares que no llevan fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «Backlog Refinement» como el último paso, después de la Retrospective (EJ-N7.1) | El ítem se refina cuando hace falta, y siempre antes de elegirlo para un período |
| Las 37 filas con criterios completos desde el primer día | Criterios completos arriba; título y criterio principal en los Bloques; nada más abajo |
| «Mapa» como ítem del Bloque 1 al empezar el bloque | «Ver los tramos de una ruta sobre el mapa», con rol, para qué y criterio principal |
| El tamaño lo pone quien ordena la lista | El tamaño lo estiman quienes van a hacer el trabajo |
| La DoR como trámite que frena todo ítem | La DoR, si se usa, como una lista corta que el equipo acordó |

**Antipatrones.** Esperar al Planning para leer por primera vez un ítem; refinar todo de una vez y no volver a tocarlo; confundir la definición de listo con la de terminado; estimar en puntos cuando el proyecto se planifica en horas, sin decir cómo se pasa de una medida a la otra.

**Puntos clave.**
- Refinar es partir un ítem, darle criterios y estimarlo, poco antes de necesitarlo.
- Es una actividad continua, no un evento: la Scrum Guide no lo cuenta entre sus cinco eventos.
- En el Plan, cada Bloque empieza con cuatro horas para completar sus historias.
- La definición de listo es opcional; la de terminado, no.

#### 7. Anexo

Este tema completa el campo «Refinamiento» de `Plantilla-Historia-De-Usuario.md` (se presenta en [T-N7.3.3](#t-n7-3-3)), con su pregunta: «¿Qué falta para poder elegirla en un período?». Y comenta una definición de listo para el caso, opcional, que es criterio de esta guía (sale de la DoR de EJ-N7.2, sin los puntos que no encajan con un plan por horas):

| Punto de la definición de listo | Pregunta que lo completa |
| --- | --- |
| Criterios escritos | ¿Tiene sus criterios «dado, cuando, entonces», y un compañero podría comprobarlos? |
| Tamaño en horas | ¿Lo estimaron quienes lo van a hacer, y cabe en el período? |
| Dependencias | ¿Está hecho todo lo de más arriba que necesita? |
| Lugar | ¿Está en el lugar del backlog que se está haciendo (compromiso o el Bloque en curso)? |

De la DoR de EJ-N7.2 quedan afuera los Story Points, porque el Plan cuenta en horas, y los wireframes (bocetos de pantalla). Lo segundo es criterio de esta guía, con una razón propia: en el caso, una historia se empieza por la regla de negocio y la interfaz de programación, y la pantalla llega al final (punto 3 del terminado, [T-N7.5.3](#t-n7-5-3)), así que el boceto no hace falta para empezar. Un equipo que diseñe la pantalla antes puede sumar el punto «wireframe, si el ítem tiene pantalla».

**Lista de verificación.**
- [ ] Cada ítem del compromiso tiene sus criterios antes de elegirse.
- [ ] Cada ítem de los Bloques 1 y 2 tiene, al menos, título y criterio principal.
- [ ] El tamaño lo estimó quien va a hacer el trabajo.
- [ ] El refinamiento de cada Bloque está en su preparación, no al final del período anterior.

**Fuentes.** Las de [T-N7.5.1](#t-n7-5-1): la Scrum Guide; la guía de estudio de Scrum de [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), en `82b2fe1` (EJ-N7.2); `Ejemplos/03-Tradicional/EJ-N7.8-Backlog-Priorizado/` (EJ-N7.8) y `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1), en este repositorio; y el `Caso-De-Estudio.md`, §3.1 y §5.2.

<a id="t-n7-5-3"></a>
### T-N7.5.3 Incremento y terminado

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.6 (AC, paso «Incremento»), EJ-N7.8 (AC, ver [T-N7.5.1](#t-n7-5-1)), EJ-N5.9 (AC, guía 2: ver [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué es un incremento, cuándo una historia entra en él, y cuáles son los tres incrementos del caso y qué se muestra en cada uno.

**Qué se necesita.** La lista de [T-N7.5.1](#t-n7-5-1). Los seis puntos de la definición de terminado los enseña la guía 2 ([T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->); aquí van en una tabla, para usarlos.

Al final de un período hay que mostrar algo. La tentación es mostrar lo que se avanzó: tareas hechas, pantallas a medio conectar, una base que «ya casi» anda. Scrum pide otra cosa: mostrar una versión del producto que se pueda usar, hecha sólo con lo que cumple la definición de terminado. Eso es el incremento. El Plan de Trabajo reparte la lista del caso en tres incrementos, y cada uno se muestra en un Encuentro. Esta sección enseña a decir qué entra y qué no, con la regla que lo decide.

#### 2. Definición

**¿Qué versión demostrable sale de este período?**

**Respuesta: el incremento: lo hecho que cumple la definición de terminado, sumado a todo lo anterior y en condiciones de usarse.**

Resuelve qué se muestra y qué se puede entregar. La Scrum Guide lo define así: «An Increment is a concrete stepping stone toward the Product Goal. Each Increment is additive to all prior Increments and thoroughly verified, ensuring that all Increments work together. In order to provide value, the Increment must be usable.» Es decir: un paso concreto hacia el Product Goal, que se suma a todos los anteriores, verificado a fondo para que todos funcionen juntos, y que tiene que poder usarse (traducción de esta guía). El Plan de Trabajo lo define con la misma fuente: «Versión del sistema demostrable al cierre de un período de desarrollo» (glosario del Plan)<!-- etapa 6: FPT:L2363; PG:L44 -->. **Qué no es:** la suma de las tareas hechas. La Scrum Guide lo dice sin rodeos: «Work cannot be considered part of an Increment unless it meets the Definition of Done.» Una historia con todas sus tareas por capa terminadas, pero sin revisar ni integrar, no es parte del incremento. Tampoco son las etapas I0 a I7 del caso: los tres incrementos del Plan «no son I0 a I7: el compromiso abarca I0 a I5, y los Bloques 1 y 2 son I6 e I7» ([Marco de referencia, §1](#mr-caso)<!-- etapa 6 -->). Y tampoco es un hito: a las 68 h el Plan pone uno, «geometría de tramos y elementos integrada», que se comprueba pero no es una versión que se muestre; el incremento de ese Bloque se demuestra a las 92 h ([T-N7.7.1](#t-n7-7-1))<!-- etapa 6: FPT:L877 -->.

**El terminado, en pocas líneas.** La definición de terminado es la de [Cómo leer esta guía, 0.5](#g3-como-leer-5): en este proyecto, los seis puntos del Plan (Anexo B), que están en la parte 4 y que enseña [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->. La Scrum Guide la ata al incremento: «The moment a Product Backlog item meets the Definition of Done, an Increment is born.» Y dice qué pasa con lo que no la cumple: «it cannot be released or even presented at the Sprint Review. Instead, it returns to the Product Backlog for future consideration.» Es decir, no se entrega ni se presenta en la revisión del período, y vuelve al Product Backlog (traducción de esta guía).

**¿Cuántas versiones demostrables promete el Plan para el caso, y qué trae cada una?**

**Respuesta: tres: la del compromiso, sin datos espaciales; la del Bloque 1; y la del Bloque 2.**

Resuelve qué se muestra en cada Encuentro. El Plan reparte la lista en «tres incrementos —el primero, sin datos espaciales, es el del compromiso; el segundo y el tercero son los Bloques 1 y 2—» (tarea 4)<!-- etapa 6: FPT:L616-L617 -->. El primero se muestra en el Encuentro 3, a las 51 h; el segundo, en el Encuentro de ampliación 1, a las 92 h; el tercero, en el de ampliación 2, a las 128 h (parte 4). **Qué no es:** los cinco lugares de la lista. El Bloque 3 y el horizonte no tienen incremento propio: lo que se logre del Bloque 3 «se reconoce y lo que no, queda para la Etapa 1» (§2.3), y el horizonte es de otros planes ([T-N7.5.1](#t-n7-5-1)). Leer cada incremento del Plan como un *Increment* de la Scrum Guide es una analogía parcial, y es criterio de esta guía: para la Scrum Guide, cada ítem que cumple el terminado ya hace nacer un incremento, y puede haber varios en un mismo Sprint; lo que el Plan llama «1.º incremento» es la suma que se muestra en el Encuentro 3, al cabo de varios períodos.

El artefacto que deja esta sección, la lista de qué historias entran al incremento y cuáles vuelven al backlog, es lo que se revisa en el Encuentro, que es la pregunta de [T-N7.6.5](#t-n7-6-5): ¿qué resultado dio el período y qué se adapta?

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La tabla de los tres incrementos: qué se muestra, en qué Encuentro y a cuántas horas | C3: el compromiso es el 1.º incremento; los Bloques 1 y 2, el 2.º y el 3.º; el Bloque 3, ninguno |
| E1, E2 | El tramo y el bacheo entran al 1.º incremento sólo cuando cada historia cumple los seis puntos; el Plan los integra a las 39 h y a las 45 h, antes del Encuentro 3 | C4: el tramo se muestra con su superficie |
| E3 | La edición desde QGIS con fecha y autor entra al 2.º incremento | C3: Bloque 1. El punto 5 del terminado vale también para lo que se escribe desde QGIS |
| E4 | El punto 4 del terminado pide que el sistema completo levante con contenedores desde cero: cada historia lo cumple, y HC-9 lo demuestra en otra computadora | — |
| E5, E6 · No aplica | Son la extensión opcional `X`: no entran en ninguno de los tres incrementos | — |

En C1 no cambia el terminado: es uno de los ejes que quedan fijos en las dos líneas, junto con el esqueleto, el entorno, el contrato de la API y los datos sintéticos ([Marco de referencia, §7](#mr-lineas)<!-- etapa 6 -->). Lo que cambia es el camino hasta él. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.6 (AC, paso «Incremento»).** El descenso vial de la línea B, del problema al compromiso validado, que se describe entero en [T-N7.2.1](#t-n7-2-1). Lo que usa esta sección es su paso 14. Demuestra la regla del incremento sobre la porción E1 → E2: una historia entra sólo cuando cumple los seis puntos del terminado. Precondiciones: el marco y las historias HC-1 a HC-9 del caso. Resultado esperado: saber, para cada historia, qué puntos hay que revisar antes de contarla dentro del incremento. Dónde: `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/Descenso-Vial.md`, «Paso 14 · Incremento», en este repositorio, con su `SALIDA.md`. La tabla del paso, con los seis puntos del Plan (Anexo B) por su nombre corto; el texto entero lo cita [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->:

| Punto del terminado (Plan, Anexo B) | ¿Se cumple? |
| --- | --- |
| 1. Criterios, demostrados ante un compañero | Se completa al demostrarla |
| 2. Regla en aplicación, con unitarias | Se completa al construirla |
| 3. API con prueba de integración; después, la pantalla | Se completa al construirla |
| 4. Revisada, integrada y levantada desde cero | Se completa al integrarla |
| 5. Fecha y autor en toda escritura | Se completa al construirla |
| 6. Documentación y registro de avance | Se completa al cerrarla |

En el punto 3, PostgreSQL es la base de datos del caso, y PostGIS, su extensión para datos geográficos. La columna de la derecha la llena el equipo, historia por historia. El ejemplo no la llena, porque la llenaría una porción construida: no se predice el estado de una historia que no se construyó.

**EJ-N7.8 (AC, ver [T-N7.5.1](#t-n7-5-1)).** Lo que usa esta sección es su tabla «Qué demuestra cada incremento». Las horas son acumuladas por practicante (Plan, §7):

| Incremento | Ítems | Se demuestra en | Qué se ve |
| --- | --- | --- | --- |
| 1.º | 1 a 9 (compromiso) | Encuentro 3, a las 51 h; HC-9, en el Encuentro 4, a las 60 h ([T-N7.6.1](#t-n7-6-1)) | «compromiso demostrado y validado por el tutor de la entidad (consulta de zonas y rutas; alta, modificación y consulta del tramo y del bacheo o daño de pavimento, sin geometría; un usuario de consulta no puede modificar; fecha y autor registrados desde la aplicación)» |
| 2.º | 10 a 17 (Bloque 1) | Encuentro de ampliación 1, a las 92 h | Bajas lógicas, señal horizontal, mapa, respaldo, edición desde QGIS con fecha y autor, y la cuenta de consulta con su prueba de acceso |
| 3.º | 18 a 25 (Bloque 2) | Encuentro de ampliación 2, a las 128 h (porción C: 132 h) | Los tipos tercero a sexto, el control de tipos del mapa, las capas publicadas de los elementos, el alta de tramos desde QGIS con ruta y código, su completado y la corrección del código, la capa de cruce y el archivo KMZ en QGIS, y el informe de la prueba exploratoria |

La fila del 1.º cita el Plan; las del 2.º y el 3.º lo siguen casi palabra por palabra. El Plan, §7, da el 3.º así: «tercer incremento demostrado (tipos tercero a sexto —señal vertical, banquina, alcantarilla y defensa—; control de tipos del mapa; capas publicadas de los elementos; alta de tramos desde QGIS con ruta y código, su completado y la corrección de código desde QGIS; capa de cruce y archivo KMZ en QGIS; informe de la prueba exploratoria)»<!-- etapa 6: FPT:L879 -->.

En la fila del 3.º, «C» es el practicante del perfil C (acceso y trazabilidad; [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->), que en el Plan tiene horas propias en ese bloque; no es la línea C. Con el 2.º y el 3.º incremento y su aceptación, a las 136 h (C: 140 h), la etapa base queda completa.

**EJ-N5.9 (AC, guía 2: ver [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->).** Los seis puntos aplicados a dos historias, con la evidencia que hay en el repositorio. Demuestra la evaluación de esta unidad, «los seis puntos sobre un ítem», hecha de verdad sobre HC-2 (el alta del tramo) y HC-5 (el alta del bacheo). Precondiciones: la matriz criterio → caso y la corrida de aceptación de la guía 2. Resultado: su `Definicion-De-Terminado.md` concluye que «Las dos historias quedan **aceptadas** y **no terminadas**»: qué falta, punto por punto, está en [8.4](#g3-pruebas-4). Por la regla de la parte 2, en ese paso del ejemplo ninguna de las dos entra todavía al incremento. Dónde: `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/Definicion-De-Terminado.md`, en este repositorio, en `00047e9`.

#### 5. Preguntas guía

- Una historia tiene sus tareas por capa hechas y sus pruebas unitarias en verde, pero nadie la revisó ni la integró a la rama principal. ¿Entra al incremento?
  *Pista:* el «qué no es» del primer bloque de la parte 2 y el punto 4 de la tabla de EJ-N7.6.
- ¿Qué se muestra en el Encuentro 3, y qué no?
  *Pista:* la fila del 1.º incremento en la tabla de EJ-N7.8 y el segundo bloque de la parte 2.
- En el Encuentro 3, una historia cumple todo salvo el punto 5. ¿Qué pasa con ella, y dónde queda?
  *Pista:* la segunda cita de la Scrum Guide en «El terminado, en pocas líneas».
- ¿Por qué el Bloque 3 no tiene incremento propio?
  *Pista:* el «qué no es» del segundo bloque de la parte 2.
- ¿Cuándo no aplica? Cuando el período no termina en una versión del sistema. En el Plan, los Encuentros 1 y 2 cierran con documentos, el catálogo validado y el diseño, y no con un incremento: el primero se muestra en el Encuentro 3.
  *Pista:* las columnas «Se demuestra en» de la tabla de EJ-N7.8 y el cronograma de [T-N7.7.2](#t-n7-7-2).

#### 6. Criterios de calidad

Los pares que no llevan fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «El 1.º incremento está: hicimos todas las tareas» | «Entran al 1.º incremento las historias que cumplen los seis puntos; las demás vuelven al backlog» |
| Mostrar en el Encuentro una pantalla sin su prueba de integración | Mostrar sólo lo que cumple el terminado: la pantalla, recién después de la prueba (punto 3) |
| «El 2.º incremento es I2» | «El 2.º incremento del Plan es el Bloque 1; I2 es la porción A del caso, el tramo» |
| Una tabla de terminado con «sí» en cada punto, sin evidencia | Cada punto con la evidencia que lo muestra, o «No se puede mostrar desde el repo», como en EJ-N5.9 |

**Antipatrones.** Contar como hecho lo que está «casi»; bajar el terminado para llegar al Encuentro; mostrar trabajo sin integrar «para que se vea el avance»; confundir los tres incrementos del Plan con las etapas I0 a I7 del caso.

**Puntos clave.**
- El incremento es lo hecho que cumple el terminado, sumado a lo anterior y usable.
- Una historia que no cumple el terminado no se presenta: vuelve al Product Backlog.
- El caso tiene tres incrementos: el compromiso (51 h), el Bloque 1 (92 h) y el Bloque 2 (128 h).
- La definición de terminado es de la guía 2 ([T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->); aquí se usa.

#### 7. Anexo

El artefacto es la tabla del paso 14 de EJ-N7.6, con una columna de evidencia: una fila por punto del terminado, para cada historia. Se comenta aquí:

| Campo | Pregunta que lo completa |
| --- | --- |
| Historia | ¿Qué historia, con su id, se está por contar dentro del incremento? |
| Punto 1 a 6 | ¿Lo cumple? Sí, no o parcial |
| Evidencia | ¿Qué se puede mostrar desde el repositorio para sostenerlo: una salida, un archivo, una revisión? Si no hay, se dice |
| Incremento | ¿Entra al incremento? Sólo si cumple los seis |
| Si no entra | ¿Qué le falta, y en qué lugar del backlog queda? |

El campo «Estado frente al terminado» de `Plantilla-Historia-De-Usuario.md` se completa en el capítulo 8 de esta guía ([Las pruebas en la línea tradicional, 8.4](#g3-pruebas-4)).

**Lista de verificación.**
- [ ] Cada historia que se cuenta dentro del incremento tiene los seis puntos revisados, con su evidencia.
- [ ] Lo que no cumple algún punto está de vuelta en el Product Backlog, con lo que le falta.
- [ ] El incremento que se muestra se nombra por su número del Plan (1.º, 2.º o 3.º), no por una etapa I0 a I7.
- [ ] El Bloque 3 y el horizonte no figuran como incremento.

**Fuentes.** Las de [T-N7.5.1](#t-n7-5-1) (la Scrum Guide y EJ-N7.8), más: `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/` (EJ-N7.6) y `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/` (EJ-N5.9), en este repositorio; y `01-Marco-De-Referencia/Marco-De-Referencia.md`, §1, §4 y §7.
