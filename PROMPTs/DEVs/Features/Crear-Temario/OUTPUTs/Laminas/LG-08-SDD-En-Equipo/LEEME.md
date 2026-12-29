# LG-08 1.2 · Guía 8, SDD en equipo: el recorrido de un requerimiento (pizarra)

**Borrador para la revisión de quien pidió.** Los ids de la guía 8 (EQ-n, U-N14.k y T-N14.k.j) son propuesta hasta su OK al trazado (carta 038, decisiones 2 y 9). Nada de esta carpeta está publicado ni confirmado.

## Índice

1. [Qué es](#qué-es)
2. [Molde](#molde)
3. [Zonas](#zonas)
4. [Cobertura](#cobertura)
5. [Cómo se genera](#cómo-se-genera)
6. [Verificación](#verificación)
7. [Decisiones](#decisiones)
8. [Control de cambios](#control-de-cambios)

## Qué es

Es la pizarra «SDD en equipo: el recorrido de un requerimiento»: cómo un pedido que llega a un equipo se vuelve un issue, el issue una spec con su dueño, y la spec un cambio revisado y fusionado. Son ocho pasos (EQ-1 a EQ-8), con lo que deja cada uno y quién lo hace: la persona, su agente o GitHub. Una zona marca lo que es convención de la guía (★) y otra, lo que no se sabe.

La pide la carta 038 §3.4 (fase 1239), **en el molde de la serie SDD**, para ponerla al lado de la LG-05E y la LG-05, que no se editan. El concepto es la §6 de `GE/Trazado.md` (1.1): de ahí salen el título, la pregunta que abre, la frase del arco, los pasos con su pregunta exacta, las ramas, la vuelta, las dos zonas, las notas, las remisiones y el rótulo.

- **Archivos:**
  - `LG-08.def.json`: la definición, fuente única. Cada bloque lleva su `ancla` a la fuente, que no se dibuja;
  - `LG-08.svg`: generado;
  - `LG-08-pantalla.png`: 2.400 × 5.341 px, a escala 1:1;
  - `LG-08.png`: impresión, 3.600 × 8.012 px (1,5×, como la LG-05E);
  - `recortes/`: lo que se miró al componer (`comp-tramo-1` a `-4`, `comp-entera`, `comp-caso-eq1` y `comp-caja-eq5`);
  - `Generadores/lg08.py` y `Generadores/verificar_lg08.py`: copias adaptadas de `lg05e.py` y `verificar_lg05e.py` (LG-05E 1.3).
- **Fuentes:**
  - `GE/Trazado.md` (`GE` = `BR/Guias/08-SDD-En-Equipo/`): la §6, el concepto; la §3, lo que es y lo que no es cada tema, con sus claves; la §2, los ids y los nombres de unidades y temas; la §4, las remisiones. El verificador lee la §2 y la §6 cada vez que corre;
  - la investigación del SDD (`IS` = `BR/Guias/05-Desarrollo-Con-SDD/Notas/Investigacion-SDD/`, fase 1250): `Sintesis.md` §1 y §3, y el catálogo de claves, `Fuentes.md` y `Busquedas.md`, que el verificador lee cada vez;
  - el caso de estudio, `BR/01-Marco-De-Referencia/Caso-De-Estudio.md`: la historia HC-5 (el alta de un bacheo, E2) y las etapas I2 e I3 (E1 y E2);
  - `LAM/LG-05E-SDD-Estandar/LG-05E.def.json`: las columnas, la paleta y los estilos, copiados. El verificador la lee y no la toca.
- **Lo que no se abrió.** No se abrió el clon de Spec Kit ni ninguna página web para esta hoja: no hay fuentes nuevas. Las citas son de segunda mano, por las notas de `IS`, que su refutador cotejó (R-B20), como dice la ficha del trazado. Por eso la hoja no reproduce citas literales en inglés: dice qué muestra cada fuente y deja la clave en el ancla.
- **Lo privado:** la hoja no nombra infraestructura propia, y el verificador da rojo si no recibe la lista de términos (control 10).

## Molde

Lo que pide la carta 018 §1, con lo que fija el trazado §6:

| # | Pide | Dónde |
| --- | --- | --- |
| 1 | La frase del arco | «Cómo un pedido que llega a un equipo se vuelve un issue, el issue una spec con su dueño, y la spec un cambio revisado y fusionado: varias personas, cada una con su agente, sobre el mismo repositorio.» Debajo, la pregunta que abre, «Cómo se lee» y el aviso de borrador |
| 2 | Lo que se ve primero | «Quién pone qué» (T-N14.1.1), donde la LG-05E tiene el mapa de la estructura: tres estratos, «Spec Kit: los artefactos», «GitHub: la gestión» y «El equipo: las decisiones» (con borde). A la derecha, «Los tres niveles de reparto: la spec, la historia, la tarea» (T-N14.1.2) |
| 3 | Un descenso vertical por pasos | EQ-1 a EQ-8, en el orden de la tabla de la §6. A la izquierda, «Paso n: nombre», el id, la unidad y la «Pregunta que responde», con el texto exacto del trazado. En el centro, la caja gris monoespaciada de lo que deja. A la derecha, el caso |
| 4 | Los conceptos, dentro de su paso | 11 conceptos con «qué es» y «No es:», cada uno con su id `T-N14.k.j` |
| 5 | Ramas | «¿Qué clase de pedido es?» (EQ-2, cuatro salidas) y «¿Qué dio la evaluación?» (EQ-3, tres), apiladas |
| 6 | Notas al costado | Las cuatro de la §6: la vista previa, con fecha; `Closes #n`; el plan pago, y «Agente» frente a Copilot. Además, la de los tres niveles (hasta la 1.0, también «El caso: A CONSTRUIR» en EQ-3; desde la 1.1, el caso es un ejemplo) |
| 7 | Malo frente a bueno | En EQ-1: el pedido en una línea frente al issue con problema, casos de uso y criterios |
| 8 | Lo que contiene cada artefacto | La lista de cada caja y, debajo, «Persona:», «Agente:» y la línea nueva, «GitHub:». Sólo van las que nombra la columna «Quién» de la §6 |
| 9 | Los ciclos que se realimentan | V1, ↺: «Si cambia un requisito con el trabajo en curso, primero la spec», del PR a la spec |
| 10 | Remisiones | → guía 5 y LG-05E (el ciclo, en los pasos 4 y 5), → Entorno (la rama, el PR básico y la CI), → guía 3 y → guía 4 |
| 11 | Las dos zonas de la carta 038 §3.4 | Al pie de los pasos: «★ Convención de esta guía» (T-N14.5.1) y «Lo que no se sabe» (T-N14.7.2 y T-N14.1.3) |

El estilo es el de la LG-05E: la misma paleta y los mismos estilos, copiados de `LG-05E.def.json` (fondo blanco, tinta `#111111`, cajas `#EBEBEB`, notas `#F2F2F2`, DejaVu Sans y DejaVu Sans Mono). Ningún texto mide menos de 22 px.

## Zonas

Las columnas son las de la LG-05E: izquierda, de 40 a 880; centro, de 920 a 1.400; carriles de la vuelta, en x 1.428 y 1.462; derecha, de 1.500 a 2.360. «Quién pone qué» y la zona de cierre usan dos columnas propias: de 40 a 1.220 y de 1.280 a 2.360. El lienzo mide 2.400 px de ancho, lo que mide el ciclo de la LG-05E sin su columna del árbol.

| Zona | y (px) | Qué muestra |
| --- | --- | --- |
| Cabecera | 40 – 377 | Título, arco, la pregunta que abre, «Cómo se lee» y el aviso de borrador |
| Quién pone qué | 377 – 879 | Los tres estratos (T-N14.1.1), la nota del agente y Copilot, y los tres niveles de reparto (T-N14.1.2) |
| Bajada | 879 – 973 | «La flecha sigue el camino más largo […]» |
| Paso 1 · EQ-1 | 973 – 1.652 | El pedido entra como issue; malo frente a bueno, con HC-5; la vista previa |
| Paso 2 · EQ-2 | 1.652 – 2.226 | Clasificar; la rama de las cuatro clases |
| Paso 3 · EQ-3 | 2.226 – 2.730 | Evaluar con `assess` (opcional); la rama del veredicto; el caso, A CONSTRUIR |
| Paso 4 · EQ-4 ★ | 2.730 – 3.191 | La spec, con su dueño y su rama; la tabla del reparto de E1 y E2; llega la vuelta ↺ |
| Paso 5 · EQ-5 | 3.191 – 3.557 | Plan y tareas; los issues de tarea, sólo si se reparten |
| Paso 6 · EQ-6 | 3.557 – 4.032 | El PR; `Closes #n` y su límite; sale la vuelta ↺ |
| Paso 7 · EQ-7 | 4.032 – 4.398 | La revisión: Comment, Approve o Request changes |
| Paso 8 · EQ-8 | 4.398 – 4.792 | La fusión; el aviso del plan pago |
| Cierre | 4.792 – 5.134 | «★ Convención de esta guía», «Lo que no se sabe» y las remisiones |
| Pie y rótulo | 5.134 – 5.341 (1.1: 43 px más abajo) | Fuentes y glosas. El rótulo dice «LG-08 1.2 · pizarra · 2026-12-12» (la forma del trazado §6, con la versión y la fecha de la definición) |

## Cobertura

Están los **8 pasos** de la tabla de la §6 del trazado, cada uno una sola vez, en su orden, con su nombre y su pregunta. Lleva «(opcional)» el que la tabla marca así (EQ-3) y ★ el que la tabla marca así (EQ-4). El verificador no copia la lista: la lee de la §6 cada vez que corre. Si el trazado cambia, la hoja da rojo hasta que se la ponga al día.

**Los temas.** De los 23 de la §2 del trazado, la hoja dibuja 14: T-N14.1.1 y T-N14.1.2 (arriba); T-N14.3.2, T-N14.4.1, T-N14.4.2, T-N14.3.3, T-N14.5.1, T-N14.5.3 y T-N14.6.1 a T-N14.6.4 (en los pasos), y T-N14.7.2 y T-N14.1.3 (en «Lo que no se sabe»). T-N14.4.3 y T-N14.2.2 están sólo en las anclas (la vuelta y la nota del agente). **No están en la hoja:** T-N14.2.1, T-N14.2.3 y T-N14.2.4 (las piezas de GitHub y cómo se llevan), T-N14.3.1 y T-N14.3.4 (relevar y quién valida la spec), T-N14.5.2 (matices y contras) y T-N14.7.1 (costos y datos). La §6 no los pide.

**Los 30 textos de la §6** que van entre «» están todos en la hoja, y el control 14 los busca uno por uno.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg08.py                     # LG-08.def.json -> LG-08.svg
LG08_PRIVADOS="<términos,separados,por,comas>" python3 Generadores/verificar_lg08.py   # sale con 1 si algo falla
timeout 120 taskset -c 23 inkscape LG-08.svg --export-type=png --export-filename=LG-08-pantalla.png --export-width=2400
timeout 180 taskset -c 23 inkscape LG-08.svg --export-type=png --export-filename=LG-08.png --export-width=3600
```

**La lista de términos privados no se escribe en ningún archivo:** llega por la variable, y sin ella el verificador da rojo. Otras variables, para las pruebas: `LG08_TRAZADO`, `LG08_IS` (la carpeta de la investigación) y `LG08_HERMANA` (la definición de la LG-05E).

- **Toda corrección va en `LG-08.def.json`.** Hay cabecera, mapa, bajada, pasos, vueltas, cierre y pie.
- **El generador** es `lg05e.py` copiado y adaptado:
  - la caja de artefacto suma la línea «GitHub:» (`github`); «Agente:» pasa a la clave `agente`. Sólo se dibujan las líneas que la definición trae;
  - la cabeza del paso lleva la unidad (`unidad`) donde la LG-05E lleva la parte;
  - la rama admite `apilada`: las salidas, una debajo de la otra, con un tronco a la izquierda;
  - la tabla admite `marca` y `fuente`, como el ejemplo;
  - después de los pasos va la zona de cierre (`cierre`), que se dibuja con `zona_mapa`;
  - la cadena arranca en `bajada.entrada` (el issue de entrada), y el generador corta si no es así;
  - salen el árbol del proyecto, la zona de contraste y la banda de producto;
  - la tabla de anchos suma ★, ↺ y ², con el ancho del `hmtx` de los TTF instalados.
- **Tiempos de render:** 1,2 s la de pantalla y 2,0 s la de impresión. No hubo «BLOQUEO: render».

## Verificación

`verificar_lg08.py` importa el generador y verifica la misma maquetación que se dibuja. Tiene dieciocho controles. Del 3 al 9 son los de la LG-05E, copiados; el 9 suma la tabla del caso. Los demás son de esta lámina.

1. **Cobertura:** los pasos son los de la tabla de la §6, en su orden y sin sobrantes, con su nombre, su número, su pregunta exacta, «(opcional)» y ★. Lo que la tabla pone entre acentos graves en «Lo que deja» está en la caja. La caja lleva «Persona:», «Agente:» y «GitHub:» si y sólo si la columna «Quién» los nombra.
2. **Molde:** el de la serie, más «Quién pone qué» con sus tres estratos, los tres niveles de reparto, la vuelta ↺ y al menos una caja con «GitHub:». Cada paso lleva su caso a la derecha, o su «A CONSTRUIR».
3. Texto dentro de su columna o caja, y dentro del lienzo.
4. Ningún bloque ni renglón pisa a otro.
5. Las flechas unen ids que existen y tocan sus cajas; ninguna atraviesa una caja ajena. La cadena arranca en el issue de entrada.
6. Contraste WCAG ≥ 4,5:1.
7. Ningún texto mide menos de 22 px.
8. Ninguna línea cruza un renglón.
9. Todo ejemplo sin fuente, y la tabla del caso, llevan «ILUSTRATIVO».
10. **Lo privado.** IP, rutas de máquina y URL, siempre; además, los términos de `LG08_PRIVADOS`. **Si la variable está vacía, da rojo:** sin la lista el control no corrió, y no se da por pasado. Mira lo que se dibuja, todas las cadenas de la definición (anclas y `meta` incluidas) y los archivos de la carpeta: este `LEEME.md`, el SVG y los dos generadores.
11. El rótulo es el de la §6 del trazado, con el id, la versión y la fecha de `meta`.
12. **Las reglas de la carta 038 §2:** ningún otro gestor (regla 4); la zona de la convención dice que no la prescriben Spec Kit ni GitHub y que no está probada con un equipo, y ningún bloque dice que alguien la prescribe o la recomienda (regla 3); ninguna ausencia dice «no existe» (regla 2); «Scrum» va sólo con «sin probar» o «hipótesis», o en una remisión (regla 5); la vista previa lleva su fecha (regla 4).
13. **Ids de tema:** cada concepto lleva un id `T-N14.k.j` de la §2 del trazado; cada id tiene, en algún concepto, el título que le da la §2; los temas que la §6 pone en un paso están en ese paso, y la unidad del paso es la de su primer tema, con su nombre.
14. **Los textos de la §6:** cada texto entre «» de la §6 (desde «La pregunta que abre» hasta el rótulo, sin la tabla) está en la hoja.
15. **Claves:** cada bloque lleva su ancla; cada clave que nombra un ancla está en `IS/Fuentes.md` o en `IS/Busquedas.md`; cada bloque de contenido nombra una clave, un tema o la §6.
16. **Lo que no se sabe:** la zona está, con su título, y cada línea dice «no aparece» o «sin probar».
17. **El molde de la serie SDD:** las columnas, la paleta, los márgenes y cada estilo son los de `LG-05E.def.json`.
18. El SVG de la carpeta es el que sale de la definición.

**Resultado (1.0): verde** en los dieciocho controles, con 18 términos privados pasados por la variable: 61 formas, 298 renglones, 43 trazos, 63 bloques, 11 conceptos, 8 conexiones (7 de la cadena y la vuelta) y un contraste mínimo de 8,86:1. Leyó 30 textos de la §6, 23 temas y 7 unidades de la §2, y 42 claves citadas, todas en el catálogo (202 claves). Miró 4 archivos de la carpeta.

**Con la lista vacía da rojo.** Sin la variable, y con la variable sólo con comas y espacios: «10 privado: LG08_PRIVADOS está vacía: sin la lista de términos el control no corrió, y no se da por pasado». Sale con 1 las dos veces.

**Prueba aislada de cada control (R4).** Se rompió la definición de a una cosa por vez, en una copia (`--def`), 37 veces. El verificador dio rojo en el control esperado las 37. La 1.0 sin romper da verde.

| Qué se rompió | Control que dio rojo |
| --- | --- |
| Se quitó EQ-5 · EQ-3 sin «(opcional)» · otra pregunta en EQ-1 · «GitHub:» de más en la caja de EQ-2 · la caja de EQ-3 sin «kill» · EQ-4 sin ★ | 1 |
| Se quitó el estrato de GitHub | 2 y 14 |
| Sin la vuelta · EQ-7 sin el caso a la derecha | 2 |
| Una palabra más ancha que su caja | 3, 4 y 8 |
| El gris del texto, a `#AAAAAA` | 6 y 17 |
| El cuerpo, a 18 px | 7 y 17 |
| Un texto en el eje central | 8 |
| Un ejemplo sin marca · la tabla del caso sin marca | 9 |
| Una IP en una cita · un término privado en una nota · un término privado en un ancla, que no se dibuja | 10 |
| El rótulo con otra fecha | 11 y 14 |
| Otro gestor en una nota · «no existe» en un concepto · «Spec Kit recomienda una spec por persona» · «Scrum» en un concepto | 12 |
| La zona de la convención sin sus dos avisos · la vista previa sin fecha | 12 y 14 |
| Un id de tema inventado · un concepto sin id · EQ-6 con la unidad de EQ-5 · EQ-6 sin T-N14.6.2 · T-N14.6.3 con otro título | 13 |
| La rama «Idea a evaluar», al paso 5 | 14 |
| Una clave inventada en un ancla · un bloque sin ancla · un ancla sin clave, tema ni §6 | 15 |
| «Lo que no se sabe», afirmado («no hay ninguno») | 14 y 16 |
| La columna izquierda, más angosta | 17 |
| La cadena arranca en la spec | el generador corta: «la cadena tiene que arrancar en el issue de entrada» |

**Prueba aislada en una copia de la carpeta** (con `LG08_TRAZADO`, `LG08_IS` y `LG08_HERMANA` apuntando a los originales): la copia sin romper da verde, y seis roturas, de a una, dan rojo.

| Qué se rompió en la copia | Control que dio rojo |
| --- | --- |
| Un término privado al final del `LEEME.md` · un término privado en un comentario de `lg08.py` · una ruta de máquina en el `LEEME.md` | 10, con el archivo y la línea |
| El SVG, editado a mano («Paso 6: El pull request») · sin el SVG | 18 |
| Un término privado metido a mano en el SVG | 10 y 18 |

**Los anchos, medidos (R4).** El ancho que estima el generador se comparó con el que da Inkscape (`--query-all`, con un id por renglón): 298 renglones de 298. La razón entre el ancho real y el estimado va de 0,869 a 0,969; ningún renglón mide más de lo estimado, y la diferencia va de 3,0 a 72,4 px de sobra. Los cinco renglones con ★, ↺ o ² dan de 0,958 a 0,966. La medida vale para esta definición y estas fuentes instaladas: si cambian los textos o los TTF, se repite.

**Lo que el verificador no ve (R2).**
- **El 10 no sabe si la lista es la buena.** Sólo sabe si llegó vacía: una lista corta o equivocada pasa. Por eso imprime cuántos términos recibió. Tampoco mira los PNG, que salen del SVG, ni `recortes/`.
- **El 14 mira que estén los textos de la §6, no que no haya otros.** Los textos propios del constructor (D12) sólo pasan por el 15, y el 15 mira que la clave exista, no que la fuente diga eso. Lo revisa una persona contra `IS`.
- **El 1 mira que la línea «Persona:», «Agente:» o «GitHub:» esté o no esté,** no lo que dice.
- **El 12 busca palabras** («prescri…», «recomiend…», «no existe», los nombres de otros gestores): una prescripción dicha con otras palabras pasa.
- **El 17 ata la hoja a la LG-05E.** Si la LG-05E cambia un estilo, esta da rojo hasta ponerse al día. Es a propósito.
- **El 5 no se rompió aparte acá:** es el de la LG-05E, copiado, con su prueba allá.

## Decisiones

Las tomó el constructor para este borrador; las revisa quien pidió.

| # | Qué | Decisión | Motivo |
| --- | --- | --- | --- |
| D1 | Qué es un paso | Una fila de la tabla de la §6, con su id (EQ-1 a EQ-8); «Paso n» = EQ-n | Carta 038 §3.4 y trazado §6 |
| D2 | El ancho | 2.400 px, sin columna a la derecha | Es el ancho del ciclo de la LG-05E: lado a lado, los pasos quedan a la misma escala |
| D3 | Quién, en la caja | Sólo las líneas que nombra la columna «Quién». La frase de los mantenedores (EQ-3) va como concepto, con id T-N14.4.1, y no en la caja | No son la persona, el agente ni GitHub del equipo que lee |
| D4 | Las ramas | Apiladas, a la derecha del paso | Cuatro salidas no entran lado a lado en 860 px con cuerpo de 22 |
| D5 | La cadena | Pasa por los ocho pasos, el opcional incluido, como la LG-05E con los suyos. La bajada dice que es el camino más largo y que las ramas dicen quién sale antes | El molde pide una cadena. **Riesgo:** puede leerse como «todo pedido pasa por assess» |
| D6 | La vuelta ↺ | Sale de la caja del PR (EQ-6) y llega a la de la spec (EQ-4) | La §6 da el texto y no los extremos. «Con el trabajo en curso» es después de las tareas y antes de fusionar |
| D7 | Malo frente a bueno | En EQ-1, con HC-5 | La §6 no lo lista; lo pide el molde (carta 018 §1), y EJ-N14.3 prevé «su versión mala: el pedido en una línea» |
| D8 | El caso de EQ-3 | Sin idea ni veredicto: «A CONSTRUIR», hasta la corrida de EJ-N14.4 | La §6 dice «cuando esté corrida»; no se escribe una salida sin su corrida (M5) |
| D9 | Las personas del caso | Ana (E1) y Bruno (E2), los issues #12 y #15, y las ramas `001-tramo-superficie` y `002-bacheo-catalogo`: inventados, con «ILUSTRATIVO» | La §6 pide personas inventadas. Los números seguidos suponen que la numeración no choca, que es lo que va a medir EJ-N14.6 (b) |
| D10 | Los tres niveles | Una tabla que dice dónde muestra cada nivel cada fuente, sin la cita en inglés | Las citas son de segunda mano y no se releyeron en su fuente |
| D11 | «Scrum», «backlog» y «Sprint» | En el estrato de Spec Kit (lo que no trae), en «Lo que no se sabe» y en la remisión a la guía 3 | Carta 038 §2, regla 5; T-N14.1.1 |
| D12 | Textos propios del constructor | La bajada; «En cada caja, quién hace el paso […]»; el aviso de borrador; el texto de los tres estratos; la tabla de los niveles; el título de la zona de cierre; los rótulos de los casos y las glosas del pie | La §6 no los da. Salen de la §3 del trazado y de `IS/Sintesis.md` §1, con su ancla |
| D13 | ★, ↺ y ² | Con su ancho real (1.836, 1.716 y 821 de 2.048; 897 el ² en negrita) | No estaban en la tabla heredada, que les daba 1.300: menos de lo que miden ★ y ↺ |

**Lo que queda para la revisión y la coordinación:**
- **El OK de quien pidió al trazado** (fase 1349). Si cambia un id, un nombre o un texto de la §6, la hoja da rojo en el 1, el 13 o el 14 hasta ponerla al día.
- **P-9** («estándar» o «de referencia»): la hoja no usa ninguna de las dos palabras.
- **El caso de EQ-3,** cuando corra EJ-N14.4.
- **Las citas,** de segunda mano (arriba, «Lo que no se abrió»).
- **Una observación para quien mantenga la LG-05E,** que acá no se tocó: su tabla de anchos tampoco trae ↺, y lo cuenta 1.300 de 2.048 cuando mide 1.716. Son unos 5 px por renglón a 23 px, que su margen del 3 % cubre en los renglones largos.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 (borrador) | 2026-12-09 | constructor de la lámina (carta 038 §3.4; fase 1239) | La hoja, desde la §6 del trazado 1.1: ocho pasos, «Quién pone qué», dos ramas, la vuelta, las dos zonas y el caso. Generador y verificador copiados de la LG-05E 1.3 y adaptados; dieciocho controles; rojo con la lista de términos vacía |
| 1.1 | 2026-12-12 | compositor de las marcas (D45) | EQ-3: la nota «El caso: A CONSTRUIR» pasa a la forma de los otros casos, un ejemplo ILUSTRATIVO: la idea dudosa y el veredicto de la corrida de EJ-N14.4 (needs-clarification), tomados de su `SALIDA.md` §4 y §6 y de T-N14.3.3. Rótulo «LG-08 1.1 · pizarra · borrador · 2026-12-12». En el verificador, el control 11 toma la forma del rótulo del trazado §6 con la versión y la fecha de la definición, y el 14 deja el rótulo al 11 (el trazado no se toca). Verde en los diecinueve controles y en el de las marcas. El lienzo pasa de 5.417 a 5.460 px de alto |
| 1.2 | 2026-12-12 | arreglos antes de publicar (D52) | El título lleva el nombre de la guía: «Guía 8 · SDD en equipo: el recorrido de un requerimiento» (decía «C en equipo»). La lámina deja de ser borrador: el rótulo pasa a «LG-08 1.2 · pizarra · 2026-12-12» y el aviso de la cabecera queda en «El caso es ILUSTRATIVO, con personas inventadas.». En el verificador, el control 11 espera el rótulo sin «borrador» (el del trazado se lee sin esa palabra; el trazado no se toca); probado con el rótulo viejo plantado en una copia: rojo. En el generador, el nombre en su comentario. Verde en los diecinueve controles |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. La nota de entrada pierde «son propuesta, hasta el OK de quien pidió» (el OK llegó: carta 037, decisión 12). El verificador toma el rótulo del trazado §6 sin «para la revisión de quien pidió»; el trazado no se tocó.

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D8: «Lo que no se sabe» sigue a U-N14.1 («En lo leído, un solo analista trata SDD dentro de Scrum»), y EQ-8 suma que el ruleset deja afuera los PR contra la rama de la spec (U-N14.6). El control 14 lo comprueba contra el capítulo. El rótulo no cambia, porque lo fija el trazado. SVG y PNG regenerados.

## Fase 1400 (D34: sin el trazado)

2026-12-10, armador de láminas del retrabajo. El pie cita «la guía 8 (U-N14.1 a U-N14.7)». Las 50 anclas: «Trazado §6…» → «guía 8, «La lámina de la guía»» (con su EQ-k, rama, vuelta o zona); las de §4 → el tema de la guía 8 que remite (T-N14.3.2, T-N14.5.3, T-N14.6.2, T-N14.6.4). El control 15 acepta «La lámina de la guía» en lugar de «Trazado §6». Cambia el SVG en el pie (mismo alto). La versión no sube. El verificador suma un control: ni la definición (sus valores; una ruta a `Trazado.md` es metadato que el armado poda) ni el SVG citan el trazado. Fallas plantadas en copias, en rojo; con la lista vacía, rojo.
