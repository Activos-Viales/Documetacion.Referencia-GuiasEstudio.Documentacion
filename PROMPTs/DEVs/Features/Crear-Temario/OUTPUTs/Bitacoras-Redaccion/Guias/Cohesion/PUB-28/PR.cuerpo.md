## Qué se publica

La versión 0.7.1 de las guías de estudio, sobre el temario 2.5 (detalle en la entrada 0.7.1 del `CHANGELOG.md`). Las guías no cambian: se suma una prueba de concepto y se corrige el traspaso de ejemplo que ella probó.

- **PdC-9, continuar sin los autores** (`Integracion/Pruebas-De-Concepto/PdC-9-Continuar-Sin-Los-Autores/`). Un grupo que no construyó el sistema recibe la etiqueta `id1-i5` con el traspaso como única ayuda, lo levanta desde un clon limpio con PdC-1 (96 de 96; aceptación con 0 en rojo) y suma una pieza de I6, el primer criterio de HC-10 (`GET /api/capa`), con su prueba en rojo y después en verde, sin romper lo anterior. Cada pregunta que el traspaso no responde cuenta como falla: 13 preguntas, 5 por un dato que faltaba o estaba mal. Veredicto: pasa con fallas. En la carpeta, el informe, su `SALIDA.md` y la pieza como parche.
- **El traspaso de EJ-N7.14**, corregido con lo que encontró PdC-9: qué rutas son desde la raíz, la ruta del marco de referencia, I5 con 304 pruebas en verde y 5 ignoradas (309 en total), la corrida sobre la etiqueta tal cual, y las historias de I6 con su remisión a `01-Marco-De-Referencia/Caso-De-Estudio.md`, sección 3.3. Su `README.md` dice que se probó en PdC-9.
- **Marco de referencia:** las pruebas de concepto son nueve; PdC-9 prueba el traspaso de U-N7.8.

Los ejemplos usan roles, no nombres de personas.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: el material cita revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`62ce813`, 1 commit, 8 archivos):

- los nueve verificadores del material, en verde;
- el mensaje de commit, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- no hay imágenes nuevas ni cambiadas; el archivo mayor tiene 35,7 kB;
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.7.1 (temario 2.5);
- el texto agregado, el traspaso y la prueba de concepto: sin rutas personales, sin valores de variables de entorno, sin nombres de personas, y sólo enlaces a repositorios públicos.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
