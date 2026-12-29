# U-N4.4 · Costura con EJ-N4.20 · Revisión (fase 1215, pieza 6)

2026-12-09. Mesa de revisión (carta 019 §2.4; despacho 1215, pieza 6; carta 026 §3). Voces: revisor .NET/Blazor que no escribió, V-EDL, V-NOV. Se leyó el bloque de T-N4.4.6 (L1780-L1965) con su contexto. No pisa `U-N4.4.revision.md` (1146).

**Contraste hecho.** `SALIDA.md` de EJ-N4.20, pasos 4, 7, 8 y 10: las cuatro salidas pegadas coinciden al carácter. El fragmento de la prueba es igual a `AbmDeTramosTests.cs:L88-L97`. `L186` («Cancelar» deshabilitado), `AbmDeTramos.razor:L97-L112`, `L101`, `L106` y `L242`, y `TramoResponse.cs`: verificados. Revisión `73a6603` = `git log` de la carpeta. `grep -i "ola 3"` sobre U-N4.4: 0. Sin fuentes privadas ni hosts. `LE/` es público en `VIS`. Largo: 15.756 (`wc -m`), dentro de 11.000-26.000. SIN VERIFICAR aparece una sola vez por afirmación (regla 8).

**G1:** pasa (cabecera por §5.1, mismo ejemplo en dos secciones; siete partes; E1 a E7). **G2:** pasa, salvo H1. **G4 (lectura crítica, PROPUESTA, PP-2):** las dos preguntas del bloque discriminan. El concepto oculto del segundo, el menú de acciones de desborde, no tiene nombre buscable para el novato (ver H3).

## Hallazgos

**H1 · P1 · L1845, «cada uno con su rótulo accesible («Editar el tramo RN99990020», «Más acciones del tramo RN99990020»)».** Esos dos textos no salen de ninguna corrida. La prueba mide sólo el de «ver» (`Ver el tramo RN99990020`), y los otros dos se dedujeron de la plantilla (`aria-label="Editar el tramo @nombre"`, `AbmDeTramos.razor:L100` y `L106`). Roza el P0 (salida predicha). No llega porque no se presentan como salida de una corrida. *Dirección:* escribir la plantilla del código (`aria-label="Editar el tramo @nombre"`, con `@nombre` = el código del tramo, L89) y dejar como medido sólo el de «ver». Otra salida es marcar los otros dos SIN VERIFICAR. No hace falta una corrida nueva.

**H2 · P2 · L1920, la pregunta «el hueco de la baja», sin pista (carta 026 §3.10).** La costura cambió su respuesta: ahora está en la parte 2 (el segundo bloque) y en el párrafo de L1905. *Dirección:* sumar debajo «*Pista:* el segundo bloque de la parte 2 y lo que dice la baja rechazada de EJ-N4.20 en la parte 4.», sin dar la respuesta. Las otras cuatro preguntas tampoco tienen pista, pero están fuera del bloque: van a la costura 1234 (carta 026 §2.2).

**H3 · P2 · L1845, `role="menuitem"` enseñado sin el comportamiento de teclado.** La sección muestra el menú «⋮» con `role="menu"`/`menuitem` y `aria-haspopup` como modelo. El patrón público dice: «Enter: opens the menu and places focus on the first menu item» (WAI-ARIA APG, *Menu Button Pattern*, https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/, consultada el 2026-12-09). EJ-N4.20 no mueve el foco ni atiende teclas en el menú de la fila (`grep` de `onkeydown`/`FocusAsync`: sólo en `Navegacion.razor`), y ninguna corrida lo probó. *Dirección:* sumar una o dos frases en la parte 4: el patrón pide llevar el foco al primer ítem y cerrar con Escape (lo de Escape está en el *Menu Pattern*, no abierto: SIN VERIFICAR). EJ-N4.20 no lo hace y queda SIN VERIFICAR con teclado. Sumar la APG a «Fuentes». Sirve también para el G4: se puede nombrar una vez el «botón de menú» (*menu button*), que es el término buscable. No pide corrida.

**H4 · P3 · L1845, «con `role="menuitem"` y el atributo `hidden` mientras el menú está cerrado».** `hidden` está en el panel (`.row-menu__panel`, L110), no en el botón: así lo afirma la prueba. *Dirección:* «… un botón con `role="menuitem"` dentro del panel del menú, que lleva `hidden` mientras está cerrado».

**H5 · P3 · L1888-L1892, el tramo del paso 10.** Entre el nombre del archivo y la fila de encabezados se quitaron dos líneas (`cuenta: 23 tramos · página 3 de 3` y `título: Tramos de la red`) sin marca. *Dirección:* poner `…` en su lugar, o pegarlas: son dos líneas.

**H6 · P3 · L1847 y L1863, `data-accion` (V-NOV).** No se explica en todo el capítulo, y el novato no sabe que es un atributo propio. *Dirección:* sumar una frase: «un atributo `data-` que el ejemplo pone en cada acción para que la prueba la encuentre sin depender del texto ni del estilo».

**H7 · P3 · L1871, «con la base del ejemplo abierta».** Las pruebas del panel no usan la base: el paso 3 las corre con `Category!=Base`, 54 del panel. La base se abre porque el contenedor del SDK se une a su red (`--network container:ej-pg`). *Dirección:* decir eso en media frase, para que el lector no crea que la prueba lee la base. La orden queda literal (regla 11).

**H8 · P3 · L1905, «es criterio de esta guía y no se construyó».** «No se construyó» es la historia del ejemplo (carta 026 §3.8). *Dirección:* «… la API tendría que publicar el dato (criterio de esta guía)».

## Para la presidencia (fuera del bloque, no se aplica aquí)

- Errata del despacho: las cuatro marcas estaban todas en T-N4.4.6, ninguna en .4.3 ni .4.4. Coinciden el ejecutor y la escritura, y lo verifiqué.
- U-N4.3 L30 dice «revisión pendiente del commit que versione la carpeta», y U-N4.4 cita `73a6603`. Va a la cohesión (1234).
- TR §3, fila 36: la columna de ejemplos de U-N4.4 no lista EJ-N4.20 (sí lo lista en fuentes), y los escenarios dicen E2 mientras la sección dice E1 y E2. Va a la errata del trazado.

**Medida.** Antes de la revisión: 15.756. Si se aplica todo, se suman unos 700 caracteres (≈ 4,5 %, menos del 10 %): H3 y H2 enseñan, y H1 cumple M5. No se quita nada.
