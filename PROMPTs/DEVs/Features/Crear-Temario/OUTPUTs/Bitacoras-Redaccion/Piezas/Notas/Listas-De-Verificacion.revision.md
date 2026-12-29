# Anexos/Listas-De-Verificacion/ · revisión (fase 1160, unidad 3)

Fecha: 2026-12-09. Voces: revisor de la especialidad, que no escribió; V-EDL; V-NOV. Sin cómputo. Umbral PROPUESTA (PP-2): no aprueba ni rechaza.

**Lo que contrasté.** `TR-G2` §5 (L148); `TR-G5` §5 (L223: «La guía 5 no tiene anexo; sus listas van a `Anexos/Listas-De-Verificacion/`»); los dos archivos de listas, contra el bloque «**Lista de verificación**» de cada tema de U-N5.1 a U-N5.8 y de U-N8.0 a U-N8.4; el Profile, L49 («Anexos: plantillas comentadas, listas de verificación y glosario»).

**Verificado sin hallazgo:**
- **Copia fiel.** Comparé las casillas una por una, ya sin los comentarios, con un guion que corta cada tema en su encabezado `### T-…` (en la guía 5, el código de ejemplo trae `###` adentro). Guía 2: 24 listas y 124 casillas, 0 diferencias. Guía 5: 19 listas y 101 casillas, 0 diferencias. Las cifras coinciden con la nota de escritura.
- **Orden.** Sigue el de los capítulos: T-N5.5.4 va antes que T-N5.5.2, y en U-N8.0, U-N8.1, U-N8.3 y U-N8.4 se respeta el orden de lectura, no el numérico.
- **Ids.** Los 43, con `grep`, están todos.
- **Qué guías mandan listas.** Están bien leídas la guía 2 y la guía 5, más la excepción del complemento de Mapas (`TR-C-MAP` §5). Tomar las 24 listas de la guía 2 es un superconjunto de lo que pide `TR-G2` L148 («G1 de cada caso, la del plan de una página»), y la nota lo declara.
- **Sigla quitada.** Del encabezado de T-N5.5.4 se quitó la sigla «sobre `E2G`, Anexo C.3». Lo declara la nota y no toca ninguna casilla.
- **Barrido.** Fuera de comentarios no hay bitácora, hosts, fuentes privadas ni `ART` L…. «`TC-`» es el prefijo de los casos de prueba de la guía 2 y no es de bitácora. «Fase» aparece dos veces, y en las dos se refiere a las fases de `tasks.md`.
- **Marca «guía 5 sin aprobar».** Corresponde: no consta el cierre de la 1240.
- **Largo.** `README.md` 1.040, `Guia-2-Pruebas.md` 14.333 y `Guia-5-SDD.md` 10.884 (`wc -m`).

## Hallazgos

1. **P3 · `README.md`, «Las listas se copian de las guías sin cambiarlas».** Vale para las casillas. El encabezado de T-N5.5.4, en cambio, sí cambió: se le quitó la sigla de la fuente. **Dirección:** «Las casillas se copian sin cambiarlas; los encabezados pierden sólo las siglas de fuentes, que fuera del tema no se explican».

2. **P3 · Para la cohesión: las copias envejecen.** Si una guía cambia su lista, esta copia queda vieja, y el README lo avisa. La guía 5 sigue sin aprobar. **Dirección:** que la 1163 vuelva a copiar las listas desde los capítulos finales y repita la comparación casilla por casilla de esta revisión: cortar por `### T-`, tomar el último bloque «**Lista de verificación**» del tema y comparar sin los comentarios. Esperado: 0 diferencias.

3. **P3 · V-NOV, una casilla fuera de su tema.** Cada lista abre con su tema y su remisión, y eso alcanza. Hay casillas de la guía 5 que nombran pasos en inglés («`specify version`», «`## Clarifications`»); el glosario los cubre a través de su sección. **Dirección:** ninguna en esta fase. Si la cohesión suma enlaces al glosario, que sea sólo en el README de la carpeta y no casilla por casilla, para no tocar las copias.

## G1, G3, G4

- **G1:** cada lista tiene su título con el id entre paréntesis, su ancla propia `…-lista` (que no choca con la del tema) y su remisión.
- **G3:** la copia es exacta (0 diferencias).
- **G4:** las listas son de consulta, no de identificación, y no se aplica.
