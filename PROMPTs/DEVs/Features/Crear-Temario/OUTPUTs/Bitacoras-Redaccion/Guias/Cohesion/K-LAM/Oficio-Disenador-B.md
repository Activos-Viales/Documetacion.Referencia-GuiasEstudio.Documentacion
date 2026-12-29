Método: oficio del diseñador de concepto B, «la obra» (carta 040 §3.1; fase 1501 de D41) · 2026-12-12 · diseñador B
Rutas: `LC/` = `CT/OUTPUTs/Laminas/LC-00-Conjunto/`; `CO/` = `CT/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/`. No leí los conceptos A y C.

# El oficio del diseñador B: la obra

**Lo que se hizo** va con archivo:L; **lo que propongo**, en cursiva.

## 1. Cómo encontré la metáfora

**Lo que se hizo.** El despacho fijó el ángulo: «la obra: la arquitectura como construcción» (carta 040:44). El lector es un desarrollador que recién empieza y trabaja en un proyecto vial (inventario §1). Conoce de memoria dos mundos. El primero es el de su oficio: capas, dependencias y pruebas. El segundo es el del organismo para el que trabaja: caminos, puentes y obra pública. La metáfora quedó en el cruce de los dos: «un edificio en corte que dos equipos levantan sobre el terreno del caso» (`LC/conceptos/Concepto-B.md:7`). Representa el conjunto por tres razones:
- **los tres focos son tres siluetas:** el edificio es A, y las dos grúas son B y C (Concepto-B.md:8-9, 14);
- **cada pieza tiene un papel físico:** Docker es un contenedor, Git el libro de obra, la CI el portón y el GIS el topógrafo (:15);
- **el método N10 es la forma de la obra:** cada piso y cada peldaño llevan su pregunta, y la respuesta sostiene el nivel siguiente (:16).

**Lo que propongo.**
- *Buscá la metáfora donde el lector ya tiene memoria física: su oficio y el dominio del caso. Si no la encontrás, quedate con la que los cruza.*
- *Una metáfora sirve si los focos del conjunto son sus siluetas mayores y si una relación estructural del contenido se vuelve física sin explicarla (acá, la dependencia como carga).*
- *Descartá la metáfora que obliga a rotular cada figura para entenderla, la que no tiene lugar natural para el caso y la que sugiere una competencia que el contenido no tiene.* Para el último caso, mi concepto puso las grúas de igual altura y una placa entre los ganchos que dice «el mismo edificio por dos métodos» (:157).

## 2. Mis recursos creativos

1. **La carga como regla.** Una relación abstracta del contenido se vuelve una ley física de la figura. Las flechas de carga son triángulos hacia abajo, y PdC-4 queda sellado sobre ellas (Concepto-B.md:8, 72, 103).
2. **Un equipo, una máquina.** Cada método de trabajo es una máquina que levanta lo mismo, y el mástil es su escalera de preguntas: 8 peldaños para el mapa-simple, 6 para la spec (:10, 32-33, 110-111).
3. **La placa colgada entre los dos.** Lo que comparten dos métodos cuelga entre sus ganchos: ID-2 y PdC-6 (:9, 71).
4. **Una pregunta por nivel.** Cada piso lleva su pregunta, literal de los núcleos (:112-120). La lámina enseña el método sin un cartel que lo explique.
5. **Lo transversal es andamio o montante.** Lo que atraviesa todas las capas se dibuja con un nivel por piso: las pruebas son el andamio y la IA es el montante con cable a trazos (:11, 34, 59, 63).
6. **Dos acometidas, un tablero.** Dos alternativas que dan lo mismo son dos alimentaciones a un solo tablero: el servidor Ollama local y la nube (:64).
7. **Lo viejo en gris.** Lo que se compara y se deja atrás va en gris, con una flecha hacia lo nuevo: el plano viejo de U-N1.9, «→ Clean» (:54).
8. **El objeto lleva su nombre real.** La metáfora nunca reemplaza el término técnico (:155).
9. **El dibujo arriba, las fichas abajo.** Las filas 1 a 7 son el dibujo y las 8 a 10 el tablero de fichas, para lo que no tiene cuerpo (:24, 37-39).
10. **El estado sin cifra.** Lo que no se sabe no se dibuja como si se supiera: etapas sin avance y guía 7 «por definir» (:76, 65, 160).
11. **Marcar la procedencia en el diseño.** Cada texto que no es literal lleva su marca, [ADAPTADA] o [FUERA DEL INV.], y lo que excede el inventario se le deja al jurado (:78, 121).
12. **Patrón además de color.** Cada par que colapsa en gris lleva un patrón propio, con el ΔL* medido (:96).

**Lo que tomó el jurado** (`LC/conceptos/Veredicto-y-Especificacion.md:26-28`): las preguntas literales (4), la viñeta AJ-7 completa (11), el patrón además del color (12) y las etapas sin avance (10). En la lámina se ven el carril B rayado y el C punteado (Veredicto:48) y «las siete etapas, sin avance» (`LC/LEEME.md:17`). Me puntuó 3 en «30 s», «legible» y «SVG»: «13 zonas», «denso», «grúas, camioneta» (Veredicto:10-14).

## 3. Mi tabla de correspondencias

| Tipo de pieza | Figura |
| --- | --- |
| Guía de fundamentos (foco A) | el edificio en corte |
| Capa de esa guía (N2, N3, N4) | piso o ala |
| Guía de método (focos B y C) | grúa, con el mástil como escalera de preguntas |
| Guía que atraviesa las capas (pruebas) | andamio, un nivel por piso |
| Guía que da un servicio a la aplicación (IA) | instalación: sala de máquinas y montante |
| Guía de conceptos que alimenta otras (agentes) | taller, con dos puertas |
| Guía de trabajo en campo (móvil) | camioneta con antena tachada |
| Complemento de entorno | obrador: contenedores, libro de obra y portón |
| Complemento de mapas | topógrafo con su plano |
| Método | la forma de la obra y el cartel de obra |
| Caso | el terreno y el frente: camino y puente |
| Escenario | mojón numerado |
| Prueba de concepto | sello de inspección |
| Comparativo de partida | plano viejo en gris |
| Material práctico · stack · repo | acopio · materiales · legajo |
| Rutas · etapas · incrementos | directorio del ascensor · plan de obra · regla de avance |

**Lo que no entraba.**
- Las cifras, las siglas y las listas van al tablero de fichas (Concepto-B.md:37-40).
- Lo que no estaba en el inventario se marcó y se pasó a decisión del jurado, como AJ-7 (:78).
- Los ajustes de la 2.1 los repartí piso por piso, **sin un signo común** (:55-65). La lámina final les dio uno: el rombo «2.1» (Veredicto:47).
- *Propongo que todo tipo de pieza tenga una figura, aunque sea la ficha, y que lo nuevo de una versión lleve un solo signo.*

## 4. Cómo llevaría el ángulo a otro pedido

*La jugada inicial es siempre la misma: preguntar qué se construye, quién lo construye y sobre qué terreno.*
- **Técnico** (por ejemplo, la arquitectura de un servicio): las capas son los pisos y la regla de dependencia es la carga. Lo transversal (seguridad, observación) va como montante o como andamio.
- **Un proceso con personas** (por ejemplo, la incorporación de pasantes): cada rol es un oficio de obra y cada etapa, un nivel con su pregunta. Las entregas se sellan como inspecciones y lo que se rehace es la vuelta del mástil. Primero hago el inventario de roles, que serán las siluetas.
- **Un conjunto de documentos** (por ejemplo, un manual normativo): los documentos rectores son la estructura y los derivados se apoyan en ella. Los anexos van al legajo y las versiones viejas, al plano en gris. Primero hay que contar los tipos de documento: un tipo, una figura.

## 5. Lo que haría distinto

**Lo que pasó.**
- Mi grilla de 12 × 10 asignaba las 120 celdas (Concepto-B.md:26-40): no dejaba ningún lote libre.
- La lámina de A tampoco lo tenía. En la 2.1, «no queda lugar libre para una ciudad»: una G8 mínima medía 687 px (`CO/Laminas-D37.lc00.md:7`).
- La salida fue un tipo nuevo, la «ciudad satélite»: «una ciudad con su cuerpo propio que vive de otra» (`CO/Decisiones-Presidencia.md:131`, D40).
- La 2.2 existe: la fila 2.2 de `LC/LEEME.md:134`, A32 y A33 (L159-160) y `CO/Lam4.lc00.md:7`. Midieron 258,4 px libres junto a G5. La satélite quedó en una línea de 122 px, ID-2 bajó al tramo y G7 no se movió. En el recorte `LC/recortes/a22-satelite-y-camino.png` se ve la franja «8 · SDD en equipo» colgada de la 5 por un tramo corto.
- La revisión vio que las rutas como caja «se leen como una leyenda» (`LC/Revision.md:12`). Mi directorio del ascensor (Concepto-B.md:75) habría tenido el mismo problema.

**Lo que propongo.**
1. *Dejá un terreno de ampliación declarado:* entre el 10 % y el 15 % del lienzo en la zona que más puede crecer, rotulado en la especificación y no en el dibujo. La cifra es una propuesta [SIN MEDIR]: la fija el compositor con su maqueta. Yo lo habría puesto junto a la grúa C, que era la línea viva.
2. *Pedí a cada tipo de pieza su forma mínima de una línea,* para que lo nuevo entre sin cartel y sin temas, como entró la satélite.
3. *Extendé la metáfora por parentesco, no por agregado:* un tipo nuevo es una variante de una figura que ya existe, del mismo oficio. En la obra, la guía 8 sería una **grúa auxiliar** montada al pie de la grúa C, con su propio mástil corto y sin pluma propia: especializa a la 5 sin competir con ella [PROPUESTA, no dibujada].
4. *Los recorridos se dibujan, no se listan:* que el orden de lectura sea un camino trazado sobre las figuras.
5. *Medí el costo de cada figura antes de proponerla:* el jurado me bajó el «SVG» por las grúas y la camioneta (Veredicto:14). Una figura que pide muchos trazados tiene que ganarse el lugar.
