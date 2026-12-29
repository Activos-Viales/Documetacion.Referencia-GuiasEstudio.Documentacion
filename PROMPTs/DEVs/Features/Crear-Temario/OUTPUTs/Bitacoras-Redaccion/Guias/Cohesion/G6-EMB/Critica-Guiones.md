# G6-EMB · Crítica de los guiones 1571 a 1574

dom 2026-12-13 16:30, crítico independiente, sólo lectura. `g71` a `g74` son `wf-g6emb2-1571.js` a `wf-g6emb5-1574.js`; `A/` es `Cohesion/armado/`. **1 P0, 10 P1 y 12 P2.**

**Lo que está bien.** Las 55 rutas que los guiones dan como existentes, existen (test -e). Lo que falta (`G6-EMB/1571/`, `Poster/`, `1573/`, `Laminas/LG-06E-Embeddings/` y EJ-N12.27) lo crea un agente anterior con ese mismo nombre. La firma de los turnos es la verdadera (`correr-con-turno.sh` L3; `Infra/db/esquema-historia.sql` L2245). No hay claves ni commits de agentes, y hay respaldo antes de editar. Dos agentes nunca escriben a la vez el mismo archivo (`Directory.Packages.props` y `U-N12.4.md` van en serie).

## P0

**1. La rama `construccion/2.2` no existe.** g71:L31 y g73:L36 mandan BLOQUEO si `branch --show-current` no la da. Hoy da `construccion/escritura` (5593d63); main es igual a origin/main (02be85b). Los agentes no pueden crearla, y no figura en Decisiones ni en el plan. Memoria, adaptador, corredor e integrador darían BLOQUEO y la cadena seguiría vacía. **Corrección:** la presidencia, antes de las 18:15, `git -C RG switch -c construccion/2.2 main`; y en g71, tras L70: `if (mem && mem.estado === 'BLOQUEO') { log('BLOQUEO DE CADENA: sin ejemplo; revisar la rama') }`, con ese dato en el return.

## P1

**2. Las filas del temario salen rotas** (g71:L112, «con el texto de Diseno.md §2»). `Diseno.md` L36-L37 las da en la forma publicada, con enlace; ART las lleva sin enlace (L1244) y lo agrega `A/temario.py` (L176). Además su limpieza (L42) corta la sigla AIL junto con «1.3»: esa expresión, probada con `grep -oP` sobre el comienzo de la fila, se lleva la sigla y « 1.3». En el README público queda «(.0: §8.1, …», y `RESTO_VISIBLE` (L62) no lo ve. **Corrección:** «en la forma de las filas de ART (sin enlace: lo pone temario.py) y con la versión fuera del alcance de la sigla: "(la sigla, coma, versión 1.3.0: §8.1, …)"». En g73:L67: «leés las dos filas nuevas del README: dicen "1.3.0" entero, sin restos».

**3. Etiquetas de turno en un compose que se publica.** g71:L32 ofrece «en los labels de cada servicio», y `almacen/compose.yaml` (L80) vive en RG: quedaría `infra.dueno=workspace-dev-9d`. **Corrección:** «en un compose de RG, sólo con un override fuera del repo; nunca en el archivo publicado».

**4. Un servicio lanzado con `correr-con-turno.sh` y `-d` queda sin turno.** El guion corre `docker run --rm` en primer plano y cierra el turno al salir (L58-L59 y L76). El almacén del probador (g71:L39) es «un contenedor suelto» para L32. **Corrección** en L32: «un servicio que queda encendido (almacén, motor) va por pedir_turno_perfil con sus etiquetas, nunca por correr-con-turno.sh con -d».

**5. El servidor local no admite «un nombre de proyecto propio»** (g71:L98). Su compose fija `name: guias-ia`, `container_name`, las redes, el volumen `guias-ia-modelos` y el puerto 11435, y L100 manda `down -v`. Hoy i9dev no tiene nada con esos nombres. **Corrección:** «ese compose fija los nombres `guias-ia-*` y el puerto: antes comprobás que no existan; si existen, el paso 4 es BLOQUEO y no usás ni borrás lo ajeno; el SDK entra por `--network guias-ia-publica` (SALIDA.md de EJ-N12.25, L214)».

**6. `traces` sin los temas nuevos: V6 en rojo.** `V6_mapa.py` (L9-L10) pide cada id de ART en los `traces` de su guía. `00-Frontmatter.md` L14-L19 termina en T-N12.4.3, y g73:L50 sólo habla de «cuentas». **Corrección** en L50: «en `traces`, T-N12.4.4, T-N12.4.5 y EJ-N12.27».

**7. El verificador de la LG-06 2.3 se rompe si la 1573 toca el trazado.** `verificar_lg06.py` L160-L168 cuenta la §2 de `Trazado.md` más lo que suma el capítulo. g72:L48 pide «35, nuevos sólo 4.4 y 4.5»; g73:L50 deja abierto llevar los temas al trazado, y entonces «nuevos» da vacío. **Corrección:** g72:L48, «valen estén en el trazado o los sume el capítulo, como hoy T-N12.3.6»; g73:L50, «en Trazado.md, sólo la línea de cobertura (L138)».

**8. La cita de la LG-06E no está donde se manda buscar** (g73:L51). En la guía 5 el bloque lo genera `A/armar.py` (L279-L297): en sus fuentes, grep sólo da Trazado y Notas. En la 6, `PIEZAS` lleva `True` (L54) y `seccion_lamina` devuelve vacío (L276). **Corrección:** «a mano, en `00-Como-Leer.md` §0.1, debajo de la LG-06, con la forma de `RG/Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md` L62-L66; sólo si existe `Poster/LG-06E/LG-06E.svg`: si no, ni se cita ni se instala (L66), y se declara».

**9. La cadena sigue cuando no debería.** (a) g72:L54-L55: sin despacho no hay `Contrato.md` ni `Carta.md`, y diseñadores, jurado y compositor siguen sin inventario. Cambio: con `!desp`, saltar conceptos, jurado y composición, como L74 ya hace con el jurado; la LG-06 2.3 sigue. (b) g71:L115: si el integrador da null o BLOQUEO no hay aviso, y la 1572 arranca sin temas. Cambio: `if (!integ || integ.estado === 'BLOQUEO') log('BLOQUEO DE CADENA: los temas no están en U-N12.4.md')`.

**10. El póster se compone antes de aplicar el anclaje.** g71:L126 deja los P0 y P1 «a otra fase» (g73:L43), y la 1572 dibuja en el medio con «manda el capítulo» (g72:L30). **Corrección:** g72:L38 y L44 suman «leés `1571/Anclaje.md`: un nombre o un número con P0 o P1 va como dice su dirección, anotado»; g74:L43, «y contra el capítulo final».

**11. El generador y la definición de la LG-06E se publican, y el compositor no lo sabe** (g72:L79; el «nada privado» de L32 es «en lo que se dibuja»). `A/laminas_rg.py` los lleva a `tools/laminas/` y da BLOQUEO con jerga (L16-L18 y L49-L58). **Corrección** en L79: «los comentarios del generador y la definición van sin palabras de la bitácora (los datos de la mesa, sólo en claves `fuentes`); `RAIZ` como en `lg05e.py`; la variable es `LG06E_PRIVADOS`, con comas, como la arma `verificar_todas.py` L76».

## El tamaño

Estimación propia, con los pisos de la presidencia (control ~25; con código, 35 a 50).

| Fase | Agentes (plan) | Presidencia | Crítico | Por qué |
| --- | --- | --- | --- | --- |
| 1571 | 8 (7) | 375 | 430 a 460 | memoria ~90 (solución, corpus, oro, nueve clases, pruebas y rojos): partirla en núcleo y pruebas; adaptador ~65; corredor ~60 |
| 1572 | 9 (8) | 360 | ~400 | el compositor hace póster y proyección (~85): la proyección, a otro agente y a la vez |
| 1573 | 4, más el corrector | 140 | 150 a 185 | el corrector es probable: primera instalación de la LG-06E y los puntos 6 a 8 |
| 1574 | 2 | 110 | 110 a 130 | sube si las 20 citas se abren en la web; una hora es justa |

## P2

- **Fetch de más:** 9572a63 ya está en el clon (`cat-file -t` da commit). Quitar el `fetch` de g71:L30, g72:L39 y g74:L33: dos redactores a la vez chocan en el candado.
- **EJ-N12.7 no tiene código en RG** (g71:L46): sólo `EJ-N12.5-a-7-SALIDA.md`; el código es de Lab-Documentos (`Trazado.md` L128).
- **`Ejemplos/README.md` no tiene ninguna fila EJ-N12** (grep N12 da 0): g73:L68 pide «la forma de sus vecinas».
- **Nombres:** el plan dice `Revision.md`; g74 escribe `Revision-Texto.md` y `Revision-Ejemplo-Laminas.md`.
- **Cuentas:** el CHANGELOG del diseño dice «siete términos» y el glosario suma nueve (g73:L52). Falta la Fecha de ART (g71:L112), que `temario.py` publica (L147).
- **Regla del conector:** g71:L83 suma PgVector siempre; con R3 va Qdrant 1.0.1 y con R4, ninguno. Si el probador da null y `Conector.md` existe, vale el archivo (L71).
- **Cola del turno:** L32 dice «esperás», sin decir cómo (sleep está bloqueado): dar la consulta de estado y `promover_cola`.
- **Render:** `render.sh` usa `taskset -c 23` y no tiene la LG-06E en su tabla; el póster y la LG-06 se renderizan a la vez.
- **Dos copias de la LG-06E** al instalar: que mande la de `Laminas/` (g73:L85 y g74:L43).
- **Sin revisor en la 1572** no hay `Aplicacion.md`, que g73:L65 y L78 leen.
- **Menores:** falta `mkdir -p` en g73:L59; g74:L42 no dice si la falla provocada cuenta como reintento; los diseñadores miran el PNG de la LG-06 (g72:L60) mientras se regenera.
