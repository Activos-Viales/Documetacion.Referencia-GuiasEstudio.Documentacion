## Qué suma

**Modo: sumar** (CONTRIBUTING §2). Pieza nueva `Knowledges/Knowledge-Laminas-Poster-Con-Metafora.md`, alias `Laminas-Poster-Con-Metafora`, **versión 1.0**, `Compatible-con: Rule-Forma-De-Conocimiento.md 1.3`, Estado `Vigente`. Más el índice regenerado y una entrada en «[Sin publicar]» del CHANGELOG. Sin expediente: no cambia forma, estructura ni API (CONTRIBUTING §3.6).

La pieza caracteriza un estilo de creación de láminas y pósters: ante un pedido nuevo de representar un conjunto, se arma el mismo diseñador, con la misma inventiva y los mismos recursos creativos. §1 trae sus rasgos y 26 recursos con nombre; §2, la mesa que lo arma (tres ángulos a ciegas, jurado por criterios, especificación, composición, revisión y aplicación); §3, la metáfora rectora tomada del oficio de quien lee, la tabla de correspondencias con una figura por tipo de pieza, la regla de extensión, el estilo, los formatos y el dibujo por código con su verificador; §6, 29 criterios de aceptación. Depende de `Diseno-Por-Criterios` §2 y `Mesa-De-Expertos-A-Pedido` §2.1 y §3.1, sólo por consulta.

## Compuerta e índice (en la carpeta de la rama, sobre origin/main)

- `python3 -I tools/indice.py --check`: «Index-Knowledge.md al día».
- `python3 -I tools/compuerta/verificar.py --perfil publicador`: «OK: las once verificaciones pasan». Lista privada sha256 06cb1cd2…, 29 términos. [1] citas rotas obligatorias 0; [7] anclas sin encabezado 0; [8] oculto 0; [9] neutralidad: 0 líneas con vocabulario; [10] dependencias 0 fallas; [11] forma: 70 piezas en la forma de la base, 0 fallas. Lo que informa sin falla es ajeno a la pieza.
- El pre-push corrió el mismo perfil con el verificador de la rama base, en verde.
- La expresión de neutralidad de `tools/compuerta/neutralidad.txt` contra la pieza y la entrada del CHANGELOG: vacía.

## De dónde sale

Generalizada de un caso real en un destino privado: la mesa que diseñó un póster del conjunto de unas guías de estudio escribió su propio oficio (diseñadores de concepto, jurado, compositor), y de esas notas sale la pieza. No lleva rutas, hosts, sesiones, fases ni nombres de personas; el destino figura sólo como «un organismo vial». Lo que cita fuera de la base (WCAG 2.2, criterios 1.4.3 y 1.4.11, del W3C, y un artículo de diseño de mapas de transporte) está en la tabla «Fuentes» de §9, con cita literal, URL y estado F: las tres se abrieron y la cita coincide.

## Revisión independiente

Un revisor que no estuvo en la mesa ni en el ensayo: **APTA**, sin P0 ni P1. Sus 8 hallazgos (2 P2, 6 P3) se aplicaron todos, entre ellos: la tabla de elementos completa del jurado y el inventario armado pasan a `[obligatorio]` en §6, y el tamaño mínimo legible se calcula para cada formato (pt × ppp / 72) en vez de tomarse del caso. Pregunta fija de CONTRIBUTING §4: **no** le pide al agente nada fuera de su tarea ni amplía herramientas o permisos.

## Ensayo

Una mesa nueva, que no conocía el caso, usó la pieza para un pedido distinto. Un comparador independiente contrastó cómo trabajó contra la mesa de origen, punto por punto. Las faltas que encontró (la tabla con recorridos y lugares, el inventario armado, la frase de lo que se entiende en los primeros segundos, entre otras) se corrigieron en la pieza, sin rechazos, y pasaron a §6.

## Coordinación

Sin pull requests abiertos al abrir la rama. Hay un cambio programado sobre el CHANGELOG, el índice y dos piezas de las que ésta depende (sólo secciones que la pieza no consulta). Quien lo lleva no objetó y resuelve el choque del CHANGELOG si éste entra antes.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
