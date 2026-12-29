# Preguntas-De-Consulta.md · revisión (fase 1160, unidad 2)

Fecha: 2026-12-09. Voces: revisor de la especialidad (didáctica y método, que no escribió), V-EDL, V-NOV. Sin cómputo. Umbral PROPUESTA (PP-2): no aprueba ni rechaza.

**Lo que contrasté.** `ART` §8 (L1540-L1558); `DEV:L34`, `L81`, `L83`, `L125` (abiertas); `TR-G5` L113 y L62; `TR-G4` L140; el despacho («Las unidades», punto 2); el «Qué se aprende» y el «Qué se necesita» de cada sección del recorrido; las tres tablas de `RG/` que se citan «para tener a mano» y sus `SALIDA.md`; la decisión 2 del `despacho-1153` (OK de la 1240, 10:55).

**Ids:** los 25, con `grep '^#\{2,3\} <id>'` en `BR/Guias/*/U-*.md`, están todos escritos. Los enlaces a `RG/` existen: `../03-…/Historia-Clase-Capa-Pregunta.md`, `../03-…/Tradicional-Frente-A-SDD.md` y `Mapa-De-La-Estructura-SDD.md#4-ubicarse-qué-paso-aplico` (su §4, L71, es la tabla de T-N8.0.3), cada uno con su `SALIDA.md`.

**Literales:** CON-1, CON-2 y CON-4 a CON-7, textuales (`DEV:L83`, `L34`). CON-8 lleva PARÁFRASIS y cita `DEV:L125` textual. «No hay CON-3», como `ART`. Los recorridos de CON-4 a CON-7 y de CON-2 con SDD siguen `TR-G5` L113 y `TR-G4` L140, como manda el despacho. P-5 sin respuesta: sin «Preguntas reales», bien.

**R2: cada recorrido, hasta su sección.** CON-1: T-N1.5.1 y T-N1.5.2 responden con `AltaDeTramoCommand`/`Handler` y sus puertos (`grep`: 15 y 11 apariciones en U-N1.5). CON-2: T-N1.9.4 L761-L765 cita la pregunta y la responde. CON-4: T-N8.0.1 y T-N8.1.1, con la tabla B ↔ C en su parte 4. CON-5: T-N8.1.3 da el orden, los pasos obligatorios y los opcionales, y las vueltas. CON-6: T-N8.0.3 da las dos preguntas y la tabla. CON-7: responde, con el reparo del punto 4. «Para tener a mano» no es recorrido agregado: son resúmenes de la misma sección dueña. Se acepta.

## Hallazgos

1. **P1 · L54-L61 (CON-2, el orden).** §1 (L17) dice «cada paso supone el anterior», pero los pasos 2 y 3 (T-N1.9.3 y T-N1.9.4) piden lo que traen los pasos 4 y 5. El «Qué se necesita» de T-N1.9.3 pide «la entidad `Tramo` de U-N1.4 y el caso de uso del alta de U-N1.5», más la apertura T-N1.9.1 y T-N1.9.2. T-N1.9.4 pide «el código de EJ-N1.13 (U-N1.5)». `ART` L421: el cierre del comparativo va «después de U-N1.5». `ART` §8 los lista con comas, sin orden: la tabla numerada impone uno que no es. **Dirección:** reordenar así: 1 U-N7.4 · 2 U-N1.2 (T-N1.2.1) · 3 U-N1.4 y U-N1.5 (T-N1.5.1) · 4 T-N1.9.3, con la apertura T-N1.9.1 y T-N1.9.2 antes si falta · 5 T-N1.9.4 · 6 U-N1.6 · 7 T-N5.1.4. Lo que cada paso te deja no cambia.

2. **P2 · L105-L111 (CON-8, el mismo choque).** U-N1.9 → U-N1.4 → U-N1.5, pero el cierre de U-N1.9 («su cierre da las preguntas que ubican cada clase») pide U-N1.4 y U-N1.5 (ver 1). **Dirección:** 1 la apertura de U-N1.9 (T-N1.9.1 y T-N1.9.2) · 2 U-N1.4 · 3 U-N1.5 · 4 el cierre de U-N1.9 (T-N1.9.3 y T-N1.9.4). Son los mismos ids de `ART` §8, en el orden de lectura de la guía 1.

3. **P2 · L40-L46 y L81-L84 (CON-1 y CON-4: qué piden antes).** CON-5, CON-6 y CON-7 dicen «Antes pide…», pero CON-1 y CON-4 no. T-N1.5.1 pide U-N1.3 y U-N1.4; T-N1.5.2 pide T-N1.3.1. CON-1 sólo da U-N1.2 («hace falta saber dónde está esa capa»). T-N8.0.1 pide T-N11.2.1 («qué es un agente de código»). La regla de §1 («volvé a su “Qué se necesita”») lo salva, pero queda dispar. **Dirección:** una línea en cada uno: CON-1, «Antes pide U-N1.3 (inversión e inyección) y U-N1.4»; CON-4, «Antes pide T-N11.2.1».

4. **P2 · L100 (CON-7, U-N11.2: qué te llevás).** Lo que se escribe («quién decide el paso siguiente… y cuándo conviene pasarle una parte del trabajo a otro agente») es la parte que decide si hace falta un agente. La que responde «¿Cómo construyo…?» es T-N11.2.2: «escribir ese agente una vez, en un archivo» (U-N11.2.md, «Qué se aprende»). Es justo el conjunto malo de R2: el texto nombra el agente y no dice dónde se construye. **Dirección:** nombrar T-N11.2.2 en el paso 1, con «el agente definido, escrito en un archivo». Lo mismo en el paso 2 de U-N11.3, con lo que deja: un `SKILL.md` que pasa el verificador y el `CLAUDE.md`. **Descubre, no establece (para la 1163):** como dice la nota del escritor, U-N11.4, «Frameworks para construir agentes con código», también responde a la letra. El recorrido lo fija el despacho y no se suma sin decisión de la presidencia.

## V-EDL y V-NOV

- Voseo y registro parejos; las cursivas de *command* y *handler*, bien. Las tablas son legibles: cada celda «Qué te llevás» trae un verbo y un artefacto.
- V-NOV: «puertos» (L48) aparece antes de que el paso 3 lo explique como «interfaces…»; con el reorden del punto 3 queda cubierto. Sin otros tropiezos.

## G1, G3, G4

- **G1:** índice con anclas bien formadas (slug de GitHub, también la de `C#`), ids de `ART` o de `TR-G5` 2.3, sin anclas de la bitácora fuera de `<!-- etapa 6 -->`, sin hosts ni fuentes privadas nombradas. El encargo va como «el encargo… no está publicado».
- **G3:** fuera de los puntos 1 a 3, los recorridos coinciden con `ART` §8, `TR-G5` y `TR-G4`.
- **G4 (lectura crítica):** con el reorden del punto 1, el novato llega al final de CON-2 con la tabla historia → clase → capa del alta del tramo, que es lo que §1 promete.

**Largo:** 10.762 (`wc -m`). Sin alarma.
