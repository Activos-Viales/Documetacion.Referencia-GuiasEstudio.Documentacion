# Guías de estudio 1 a 3 · versión preliminar

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

**Qué es.** Un recorte de las tres primeras guías de estudio del proyecto de activos viales: el sistema con el que un organismo vial registra sus caminos y lo que encuentra en ellos, para planificar su mantenimiento. Sirve para leer y comentar las guías en la reunión, antes de que se publiquen.

## Qué trae

| Archivo | Qué contiene |
| --- | --- |
| `Guia-1-Preliminar.md` | Guía 1 · Arquitectura .NET Clean: cómo leerla, su lámina, el índice de sus 41 capítulos, la apertura de cada uno y un capítulo entero, U-N1.1 |
| `Guia-2-Preliminar.md` | Guía 2 · Pruebas: lo mismo para sus 8 capítulos, con U-N5.1 entero |
| `Guia-3-Preliminar.md` | Guía 3 · Desarrollo tradicional: lo mismo para sus 8 capítulos, con U-N7.3 entero |
| `Caso-De-Estudio.md` | El caso de estudio, como anexo y sin cambios: las historias, el diccionario de datos, el catálogo y la matriz de permisos que usan las tres guías |
| `Plantilla-Historia-De-Usuario.md` | La plantilla de la guía 3 que usa U-N7.3, sin cambios |
| `Images/` | Las láminas de las tres guías |

**La apertura de un capítulo** dice qué es, para quién, qué deja (y cómo se comprueba), qué hay que saber antes y cuáles son sus temas. Se puede leer sola. **El capítulo entero** suma sus secciones, cada una con siete partes: resumen, definición, aplicación por escenario, ejemplos, preguntas guía, criterios de calidad y anexo. Van enteros U-N1.1 (qué le permite a un proyecto usar los tipos de otro), U-N5.1 (qué es una prueba y por qué depende de la capa) y U-N7.3 (de las necesidades de cada rol a las historias de usuario).

**Las marcas del texto.** ILUSTRATIVO es un dato inventado, que no sale de una fuente. SIN VERIFICAR es algo que todavía no se pudo comprobar, y dice qué faltó. A CONSTRUIR, suelto, es algo que todavía no existe.

**Los ejemplos.** Cada capítulo nombra sus ejemplos por su id (EJ-…) y por su carpeta en el repositorio de las guías, que todavía no está publicado: su código no viaja con esta versión. Los que vienen de un repositorio público llevan su enlace. Junto al id va su marca. (E): ya existía en un repositorio y se usa como está. (AC): se construye para la guía, y el texto dice si ya se corrió. Ext pendiente: es de un repositorio externo que todavía no lo publicó; lo que se dice de él queda SIN VERIFICAR. `SALIDA.md` es el registro de la corrida de cada ejemplo (órdenes, salida completa, imagen o SDK, fecha); está en su carpeta y tampoco viaja: cuando un texto la pide, los pasos del capítulo se siguen a mano.

## Qué falta

- El resto de los capítulos de las guías 1, 2 y 3, de los que aquí sólo va la apertura. Una sección que no está se nombra sin enlace: «T-… (en la guía completa)», o «(en la guía 5)» si es de otra pieza.
- Las guías 4 a 7: agentes, desarrollo guiado por especificaciones (SDD), la capa de IA de la aplicación y las aplicaciones móviles.
- Los dos complementos: Entorno, contenedores, Git e integración continua; y Mapas y GIS. Las guías 1, 2 y 3 los nombran como lectura previa en algunos capítulos.
- La integración: la misma porción del caso hecha con el desarrollo tradicional y con SDD, para compararlas.
- El marco de referencia, que define una sola vez los escenarios (E1 a E7), los contextos (C1 a C5) y las rutas de lectura. Cada guía de esta versión trae, después de su «Cómo leer», los «Términos del caso» que usan sus capítulos.

## Por dónde empezar: la ruta RL-1

RL-1 es la ruta del novato. En esta versión:
1. `Caso-De-Estudio.md`: el problema, sus etapas y sus historias.
2. `Guia-1-Preliminar.md`, en el orden de su índice.
3. `Guia-2-Preliminar.md`.
4. `Guia-3-Preliminar.md`.

Después siguen la guía 4 y la 5, si se va a trabajar con SDD. Cada guía empieza por «Cómo leer esta guía», que dice para quién es, qué deja, qué hay que saber antes y qué es la marca PPS: qué usa de ella la práctica profesional supervisada.
