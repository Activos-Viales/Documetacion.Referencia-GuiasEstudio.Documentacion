Método: revisión de lámina (carta 014, §3.2)
Fecha: 2026-12-08
Quién: revisor de la LG-05
Lámina revisada: versión 1.0 del compositor (`LG-05.def.json`, `LG-05-pantalla.png`, `LG-05.png`)

# Revisión de la LG-05 · Guía 5, Desarrollo con SDD: el mapa en dos niveles

## Qué se miró

- El PNG de pantalla entero y dos recortes del de impresión, hechos con la regla 5: `recortes/rev-bajada-vueltas.png` (banda, bajada, vueltas y Build) y `recortes/rev-leyenda-rotulo.png` (leyenda y rótulo).
- El verificador: `python3 Generadores/verificar_lg05.py` da **verde** en los doce controles (116 formas, 114 renglones, 20 trazos, 39 entradas de inventario).
- Contra qué se comparó: el concepto (`BR/Guias/05-Desarrollo-Con-SDD/Trazado.md` §6, L159-L215), `ART` §5.5.1 (L1067-L1106), la LG-03 (borrador del 2026-12-08) y LC-00 (2.1).

## Lo que está bien

- Están los 20 elementos del concepto, con su texto literal. Los pasos 0 a 4d siguen el orden de la tabla.
- **Prueba de los 30 segundos: pasa.** La pregunta que abre está en el cartel verde, arriba. La cabecera del nivel de porción la responde: «la spec es el artefacto del que se deriva el código y contra el que se lo verifica» (`ART` L1078, T-N8.0.1).
- No hay nada privado. Tampoco hay afirmaciones de más: la cabecera y «pieza de la guía 4» salen de `ART` §5.5.1 (L1069, L1079).
- La decisión D1, sumar la pastilla 5 «Funcionalidades descubiertas», se acepta. Repite la LG-03 sin cortes y en el mismo orden (entre «Épicas» y «Historia con criterios»).
- Familia: la paleta, la tipografía, el supratítulo, el cartel verde y el rótulo son los de LC-00.

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Dirección de la corrección |
| --- | --- | --- | --- | --- |
| H1 | P2 | **La bajada entra al ciclo por el lado equivocado.** La flecha baja de la pastilla 9 y entra en el extremo derecho del recuadro de la porción, justo sobre 4d, donde salen las dos vueltas. El ciclo se lee de izquierda a derecha, así que el ojo la sigue como si la porción entrara por «verificar». | `LG-05.def.json` L1600-L1612: conexión `BAJ`, puntos `P9-A.cx` → `CICLO.y0`. Recorte `rev-bajada-vueltas.png`: la flecha cae a la derecha, sobre «4d verificar». | Llevar la bajada hasta el comienzo del ciclo. Puede hacer un codo hacia la izquierda sobre la caja de la porción y entrar arriba del paso 1, o del 2. El paso 0 vale para todo el proyecto y no es de la porción. Si cruza las vueltas, que las cruce en un punto marcado, o que las vueltas suban más. |
| H2 | P2 | **Las hermanas no coinciden en de dónde sale la porción.** En la LG-03, la rama SDD sale de la pastilla 11, «Planning → Sprint Backlog», con el texto «Con SDD: cada historia elegida baja a una spec (guía 5)». En la LG-05 sale de la 9, «Período (Sprint)». Quien lee las dos ve dos puntos de salida distintos. | `LG-03.def.json` L1088 y LG-03 en pantalla (caja azul punteada junto a la pastilla 11). `LG-05.def.json` L1602: `"de": "P9-A"`. | Sin tocar las pastillas que fija el concepto (1, 2, 3, 4, 6 y 9): declararlo en el `LEEME.md` («Frente a la hermana LG-03») y llevarlo a la coordinación de trazados como cruce. Lo menos costoso es que la caja de la bajada nombre el Sprint Backlog: la cabecera de la banda ya dice «→ Sprint Goal y Sprint Backlog». |
| H3 | P2 | **Falta la marca de familia del SDD.** LC-00 y la LG-03 marcan lo SDD con puntos azules: la LG-03 tiene la entrada de leyenda «puntos azules = SDD (guía 5)» y LC-00 dibuja la caja de la guía 5 con borde punteado azul. La LG-05, que es toda SDD, no la usa, y el vínculo visual con sus hermanas se pierde. | LG-03 en pantalla, leyenda. LC-00 en pantalla, caja 5. En la LG-05 no aparece ningún estilo `sdd` (los estilos de trazo son `bajada`, `eje`, `ejeprod`, `liga` y `vuelta`). | Agregar al recuadro «Nivel de porción (guía 5)» un borde izquierdo punteado azul, o dárselo a la bajada, con el estilo `sdd` de LG-03 (L165, L245), y sumar la entrada a la leyenda. |
| H4 | P3 | **El artefacto del paso 1 no es el de `ART`.** La lámina dice «Notas de Research, con fuente». `ART` dice «Notas de una página, con fuente». El texto viene del Trazado, que dice tomar sus literales de `ART` §5.5.1. | `LG-05.def.json` L753. `ART` L1089. `Trazado.md` L172. En `Bitacoras/` no aparece «Notas de Research». | Usar el texto de `ART` («Notas de una página, con fuente»). Si se mantiene el del Trazado, declararlo como apartamiento en el `LEEME.md` y avisar al Trazado. |
| H5 | P3 | **A la leyenda le faltan dos entradas de la familia.** No está el cartel verde («la pregunta que abre»), que sí tienen la LG-03 y LC-00. La flecha de la leyenda es la de las vueltas, y las flechas finas entre pasos no tienen entrada. | Recorte `rev-leyenda-rotulo.png`. Definición L1576: «↺ vuelta a un paso anterior». | Sumar «cartel verde = la pregunta que abre» y «flecha fina = la respuesta lleva al paso siguiente» (el texto de la LG-03). Así se distingue de la vuelta, que es gruesa. |
| H6 | P3 | **La gramática «pregunta → artefacto» queda floja.** En la LG-03, cada pregunta se une a su pastilla con una flecha. En la LG-05, la pregunta y el artefacto quedan separados por cerca del 40 % de la caja en blanco, sin flecha. | Pantalla: las cajas de los pasos 0 a 4d, entre el texto de la pregunta y la pastilla negra. | Bajar la altura de las cajas y agregar una flecha corta de la pregunta a la pastilla. El alto que se gana sirve para darles aire a los carriles «Persona» y «Asistente». |

## Fuera de hallazgo

- Las dos vueltas salen de 4d. Coincide con el pie («Parte 2: paso 4d y las vueltas») y con `ART` L1096-L1097. No se cambia.
- La diferencia con los seis pasos de LC-00 (C1-C6) está declarada y le toca a la coordinación (Trazado §9.3, cruce 3).
- En los recortes del PNG de impresión, todo el texto se lee, incluso la leyenda y el rótulo, que son lo más chico.
