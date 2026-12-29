# U-N4.4 · Costura con EJ-N4.20 · Aplicación (fase 1215, pieza 6)

2026-12-09. Aplicador (carta 019 §2.5; despacho 1215, pieza 6; carta 026 §3). Edit sólo en el bloque de T-N4.4.6; el resto del capítulo, sin tocar. No pisa `U-N4.4.aplicacion.md` (1146).

**Hallazgos: 8 aplicados, 0 rechazados, 0 pendientes de corrida.**
- H1 (P1): los rótulos de «editar» y «⋮» van como plantilla del marcado (`aria-label="Editar el tramo @nombre"`, `@nombre` = código, L89); medido sólo el de «ver». Verificado en `AbmDeTramos.razor:L89-L112`.
- H2 (P2): pista bajo la pregunta del hueco de la baja (formato `*Pista:*` de U-N3.6). Las otras cuatro preguntas siguen sin pista: fuera del bloque, van a la costura 1234.
- H3 (P2): párrafo tras el paso 10: *menu button* como término buscable y el teclado del patrón. Abrí las dos páginas del W3C (2026-12-09): Menu Button («Enter: opens the menu and places focus on the first menu item») y Menu and Menubar (Escape: «Close the menu that contains focus and return focus to the element or context»). Así lo de Escape queda citado y no va SIN VERIFICAR; SIN VERIFICAR queda el comportamiento con teclado de EJ-N4.20, que no lo implementa (`grep` de `onkeydown`/`FocusAsync`/`Escape` en `src/`: sólo `Navegacion.razor` y un `EscapeDataString`). Fuentes: suma `APG-BOTON-MENU` y `APG-MENU`.
- H4 (P3): `hidden` va en el panel del menú, no en el botón (combinado con H1).
- H5 (P3): pegadas las dos líneas omitidas del paso 10 (`SALIDA.md` L617-L618).
- H6 (P3): `data-accion` explicado en la frase que presenta la prueba.
- H7 (P3): la base no la leen las pruebas del panel (el proyecto sólo tiene `[Category("Api")]` en `PanelConApiTests.cs`); el contenedor de la base se abre por `--network container:ej-pg`. La orden queda literal.
- H8 (P3): «no se construyó» sale; queda «(criterio de esta guía)».

**Largo (`wc -m`, de `<a id="t-n4-4-6">` al final del archivo):** T-N4.4.6, 15.756 → 17.334 (+1.578, 10,0 %), dentro de 11.000-26.000. Lo que suma enseña (el teclado del botón de menú, la pista, `data-accion`) o lo exige M5 (H1, H5); no se quitó nada. Marcas «ola 3» o «A CONSTRUIR» en la sección: 0. Las demás secciones del capítulo no cambian.

**Para la presidencia (sin aplicar, fuera del bloque):** la errata del despacho (las cuatro marcas estaban en T-N4.4.6), la «revisión pendiente» de U-N4.3 L30 frente a `73a6603`, y la fila 36 de TR §3 (ejemplos y escenarios): como dice la revisión.

Sin cómputo ni contenedores. Sin BLOQUEO.
