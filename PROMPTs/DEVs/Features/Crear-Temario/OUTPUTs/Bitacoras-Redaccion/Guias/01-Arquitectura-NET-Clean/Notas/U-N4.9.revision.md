# U-N4.9 · Revisión (fase 1146, cap. 28)

2026-12-09 · mesa de revisión (carta 019 §2.4; despacho 1146). Voces: revisor Blazor que no escribió, V-EDL y V-NOV. G4, lectura crítica, umbral PROPUESTA (PP-2).

**Cotejo.** Abrí hoy *Blazor navigation* y *render modes* (10.0, 2026-12-02) y *Fly-out Menus* del W3C (13/4/2026): citas literales, igual que `PA:L239` y `PC:L178` y `L231`. Los 14 bloques de código son idénticos a `RG/` (script) y las salidas están en `SALIDA.md`. Sin P0.

## Hallazgos

1. **P1 · L187, L1092, L1523 · «únicos archivos con colores» y un hueco en R2.** `ReconnectModal.razor.css`, de la plantilla, tiene `white`, `rgba(…)` y `#6b9ed2`. `Ningun_color_literal…` revisa sólo `*.razor` y `panel.css`, y no ve los colores con nombre. Una `ListaDeTramos.razor.css` con `h2{color:#c00}` se sirve (L125) y pasa las tres pruebas. **Dirección:** corregir L187 y decir que la plantilla trae esa excepción. Extender las pruebas a `*.razor.css`, salvo el de la reconexión, y a los colores con nombre. Pendiente de corrida.
2. **P1 · L69-L71, L387, L613, L622, L662 · apertura por foco.** El W3C dice «Submenus should not open when using the tab key», y que el submenú se cierra «when the focus leaves the submenu». En EJ-N4.19, `SalidaDeSecciones` sólo baja la bandera: al salir con Tab, la lista queda abierta y puede convivir con la del menú de usuario. Aun así, la parte 6, los puntos clave y la lista de verificación la dan como buena. **Dirección:** adoptar la propuesta de la escritura (decisión 1): abrir por activación, cerrar con Escape y al salir el foco, y conservar «nunca sólo por hover». La fuente oficial pública prevalece sobre la privada que siguió el temario: va errata a `ART` T-N4.9.1 y a `ENM-E` E1. Pendiente de corrida.
3. **P1 · L708, L1058, L23 · «al navegar» se da por medido.** Lo midió bUnit, con un `NavigationManager` de prueba. Microsoft Learn (*navigation*, «Enhanced navigation…») dice que `LocationChanged` en la navegación mejorada se invoca «typically» y que «app logic not rely on invoking a location changing handler, as there's no guarantee». De eso dependen `AlNavegar` (L356) y el ítem activo del `NavLink` interactivo después de navegar. **Dirección:** sumarlo a los SIN VERIFICAR de la apertura y de T-N4.9.2 con esa cita. Lo medido es el estado inicial del prerender (curl).
4. **P2 · L1614 · las páginas de error.** El capítulo dice que «no llevan el cascarón completo», pero `NotFound.razor` usa `@layout MainLayout` y las cuatro zonas, y `Error.razor` lleva miga (ejecución, decisión 6). **Dirección:** sacarlas o decir que aquí sí lo llevan.
5. **P2 · L107, L423, L1121 · M4 incompleto.** Faltan archivos escritos a mano sin los que no compila lo que se muestra: `_Imports.razor` (`@using Tramos.Contracts` y `Tramos.Panel.Datos`), los dos `.csproj` (referencia a Contracts, `RootNamespace`, `BlazorDisableThrowNavigationException`; cinco paquetes), `Fuentes.cs` y `DatosDeEjemplo.cs`. A L423 le falta NUnit3TestAdapter 5.0.0. Para bUnit, NUnit y Mvc.Testing, el props remite al temario, no a una fuente oficial (G2). **Dirección:** completos los cortos; los demás, listados con su ruta.
6. **P2 · L59-L63 · G4: pregunta 1 de T-N4.9.1.** No discrimina. El menú lateral tampoco cambia, y está en el mismo archivo. El «qué no es» excluye la cabecera y la miga, pero no al vecino que confunde. Además, se aparta de `ART`: «¿Qué queda a la vista en todas las pantallas del panel, y desde dónde cambia la persona de sección o de tema?». **Dirección:** retomar la de `ART`; vecinos: menú lateral y layout.
7. **P2 · L1092-L1094, L1621, L1625 · R2 sin el foco.** `ART` (U-N4.9, R2) suma dos condiciones, ningún color literal y el foco visible. El capítulo pone como tercera «ninguna clase sin definir» y deja el foco sólo SIN VERIFICAR. Un `outline: none` pasa las tres pruebas: es el antipatrón de L1625. **Dirección:** una prueba estática (`:focus-visible` presente y ningún `outline: none|0`), o decir que son cuatro condiciones y que una no tiene prueba. Pendiente de corrida.
8. **P3 · L8, L13, L22, L77, L89, L1105 · enlaces a N3 sin marca.** La guía 1 sale en cuatro documentos (`PL` §2), y U-N4.1 marca sus enlaces a N1 y N3. **Dirección:** `<!-- etapa 6 -->` en U-N3.3, U-N3.1 y T-N3.1.5.
9. **P3 · L965 · recorte.** El capítulo dice que la salida está «recortada a 240 caracteres por línea, como en `SALIDA.md`», pero `SALIDA.md` trae las líneas enteras (L306-L307: 281 y 397 caracteres), y el capítulo corta en unos 260. **Dirección:** «recortada aquí; entera en `SALIDA.md`, paso 5».
10. **P3 · L63, L45, L100, L1068, L1114 · precisión.** La prueba pide seis rutas (inicio, cuatro secciones y un detalle), no «seis secciones». Las cabeceras dicen E1, E2, pero la tabla da aporte en E4. **Dirección:** decir «seis rutas» y unificar E4.
11. **P3 · L83, L672 · V-EDL y R3.** L83: un párrafo de ~2.300 caracteres con cuatro ideas; MDN, SIN VERIFICAR. **Dirección:** partirlo en tres (atributo y tokens; `tema.js` y orden; navegación mejorada). Para MDN, que la presidencia abra la página o sacar la cita.
12. **P3 · L10, L21 · DoD 4 y revisión.** «El sistema levanta desde cero» se iguala a un `dotnet run` en el SDK, que no es E4. La revisión de `RG/` sigue pendiente del commit. **Dirección:** «ejercita "integrada"; el arranque desde cero llega con U-N6.5».

## G1 y G2

G1 pasa (bloques de §4, ejemplo base con seis campos, siete partes, siete filas por M8, ids de `ART`; mermaid legible, sin validador), salvo 6, 8 y 10. G2 queda con 1, 3, 5, 7 y 12; ILUSTRATIVO marcado, sin hosts ni datos reales.

## G4 (lectura crítica, PROPUESTA)

T-N4.9.1: las preguntas 2 a 5 discriminan; la 1 la pasa «el layout» (hallazgo 6). T-N4.9.2: discrimina; sin «y cómo llega a otra» de `ART`, la pasa la miga. T-N4.9.3: discrimina (vecinos: el layout y la hoja aislada).

## V-NOV

Se pierde en `WebApplicationFactory` y AngleSharp (L802), sin definir, y en L83 y L89. El largo (101 k; 44 k sin código) viene de M4: no se recorta (carta 019 §5).
