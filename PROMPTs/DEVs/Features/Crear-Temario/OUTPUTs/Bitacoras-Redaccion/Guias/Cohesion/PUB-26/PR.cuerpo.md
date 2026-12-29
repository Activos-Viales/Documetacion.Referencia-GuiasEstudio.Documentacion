## Qué se publica

La versión 0.6.0 de las guías de estudio, escrita sobre el temario 2.4 (detalle en la entrada 0.6.0 del `CHANGELOG.md`):

- **T-N4.1.3, Interactive Server frente a WebAssembly: dónde corre el código y cómo llega a los datos.** Un tema de consulta en U-N4.1 de la guía 1, complementario: dónde corre el C# en cada modo (Interactive Server, Interactive WebAssembly, Auto y el prerenderizado) y cómo llega a los datos (EF Core con una fábrica de contextos en el servidor; una API desde el navegador; una interfaz con dos implementaciones en Auto); por qué el panel del caso pasa por la API aunque sea Interactive Server, y cómo se decide el modo leyendo un requisito. Lo que no es: EF Core dentro del navegador; trabajar sin conexión es la guía 7.
- **Ejemplo EJ-N4.22.** Corrido contra PostgreSQL 17.6 en contenedor, sin paquetes nuevos: una interfaz y dos implementaciones (`ConsultaDeTramosEnServidor` con `IDbContextFactory` y `ConsultaDeTramosEnCliente` con `HttpClient` contra un endpoint mínimo), una prueba que comprueba que devuelven lo mismo, y el error de EF Core por dos operaciones sobre un mismo `DbContext`, capturado textual en su `SALIDA.md`. Tres pruebas en verde. Quedan SIN VERIFICAR la conexión directa a la base desde el navegador y la página interactiva en un navegador.
- **Temario 2.4:** 101 unidades y 357 temas (suma T-N4.1.3). **Glosario:** Auto, fábrica de contextos, Interactive WebAssembly y sandbox. **Preguntas de consulta:** CON-15, «¿Cómo llega a la base una página que corre en el navegador?».
- **Láminas de la guía 1.** La LG-01 suma T-N4.1.3 y cuenta 128 temas; la LG-01E pasa a la 1.5 y remite a la hoja compañera **HC-01E, «Lo que se mapea fuera de las tablas»**, que se publica en la guía 1: las filas 14 y 15 del anexo de mapeos completas, con su configuración, lo que queda en la base, la consulta y el SQL.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`4aeeb59`, 39 archivos):

- los nueve verificadores del material, en verde;
- el mensaje de commit nuevo, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- las 6 imágenes agregadas o cambiadas (LG-01, LG-01E y HC-01E), abiertas una por una: sin equipos, direcciones, rutas, personas, claves ni servicios privados;
- los 39 archivos, ninguno de más de 50 MB;
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.6.0 (temario 2.4), y las líneas agregadas contra la misma lista: sólo enlazan repositorios públicos.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control y sin revisarlas antes. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
