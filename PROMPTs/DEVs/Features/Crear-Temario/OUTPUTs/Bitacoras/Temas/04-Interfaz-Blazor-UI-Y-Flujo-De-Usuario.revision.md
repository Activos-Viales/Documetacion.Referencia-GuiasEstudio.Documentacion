# Revisión de fidelidad — 04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` (núcleo N4, «Interfaz Blazor, diseño UI y flujo de usuario»).
- **Mandato:** carta `evidencia/025` con su agregado de las 15:39 (tope de 42.000 caracteres, restituir lo fiel recortado). Fuentes: núcleo N4 1.1, `ART` §4.4, §5.4.1, §6, §7 y §9 (el artefacto está en la versión 1.3; la carta nombra la 1.2), y las filas de `COH` que nombran N4.
- **Caracteres (`wc -m`):** antes 29.989; después 41.047. **Restituí 11.058 caracteres**, de §1.2, §1.3, §1.4, §2, §3 (todas las unidades y H-1), §4, §6, §7 y §8.
- Esta revisión y aplicación en un solo agente es una adaptación de la presidencia (carta 025).

## 2. Completitud

Comparación por ID con `grep -oE` sobre el núcleo, el documento y `ART` §5.4.1:

| ID | Núcleo | Documento | `ART` §5.4.1 |
| --- | --- | --- | --- |
| U-N4.x | 8 | 8 | 8 |
| T-N4.x.y | 23 | 23 | 23 |
| EJ-N4.x | 18 | 18 | 18 (el artefacto abrevia «4.2, 4.4») |

No falta ningún ID. La ficha de hueco H-1 está (§3.9). Sin «Voces de la comisión», sin «Control de cambios», sin tablas de K internas y sin referencias a hallazgos H-… (H-1 es el ID de la ficha de hueco que define `ART`). El mermaid abre y cierra. Los diez nombres de hermanos existen en `ARTIFACTs/Temas/`.

## 3. Anclas abiertas

Abrí **94 anclas** con `sed -n`, `grep` y `ls`: `PC` (8), `PA` (6), `PM` (2), `DOC-UX` (28), `MU/` y `LE/` (21), `KB-PANEL` (10), `IDEA` (7), `IN/` (7), `E:11` y `E:04` (2), `RD`, `UXG`, `S:` (2), `001` (2) y `ARQ:L2424`. **Sostienen 92.** No sostienen:

1. `IN/Temario-Stack-Dot-NET.md:L244` para «Paginación»: L244 dice «Filtros y búsquedas»; «Paginación» está en L245. El error ya está en el núcleo. Lo corregí a L245.
2. El [E1] de H-1 decía que el grep «sólo la halla en este tema»: halla N4 y sus archivos de refutación y aplicación. Restituí la redacción del núcleo.

Además, §8.1 atribuía al §0 de `ART` siglas que no están en él (`RD`, `E:NN`, `R2`, y `TUS` con este sentido). Restituí las siglas propias del §0 del núcleo.

No reabrí las tres URL web (Microsoft Learn y W3C), porque la carta sólo permite comandos locales. Se trasladan como las abrió el núcleo.

## 4. Correcciones

| Qué | Dónde | Fuente |
| --- | --- | --- |
| Citas literales recortadas restituidas (L38, L381, L383, L384, L387; L415) | §3.2, §3.3, §3.7 | `DOC-UX`; núcleo §4 |
| Ancla de paginación L244 → L245 | T-N4.3.2 | [E1] `sed -n` |
| Tabla de capacidades y detalle de la capacidad 13 (`PC:L178`, `PA:L239` punto 5) | §1.2 | núcleo §1.2; `COH` P-8 |
| Actores de ampliación (`PA:L251-L252`); fuera de alcance completo | §1.3, §1.4 | núcleo §1.3–§1.4 |
| Tabla de la cadena de preguntas (10 filas) y cita `DOC-UX:L117` | §2 | núcleo §3 |
| Nivel y evaluación según N10 §5.4–§5.5 | §3 | núcleo §4 |
| Prerrequisitos con descripción; ID del tema 03 confirmados contra la 1.1 | §3.1, §3.2, §3.3, §3.5 | núcleo §4; `ART` P-9 |
| Detalle restituido: definición de Microsoft y K3, contraste AS-IS de SigmaVial, microcopy de `L82`, `Grid:L6`, `KB-PANEL:L1190`, `DOC-UX:L57`, `ConfirmAsync L176`, cita de `Tokens.css`, lista de origen de U-N4.6, `App.razor:L24`, `L117`, niveles WCAG y 3.3.1 completo, `DOC-UX:L314-L325`, `PM:L45`, SQLite, `ObservableObject`, GPS (L127) | §3 | núcleo §4, §7.3, §10 |
| Accesibilidad: búsqueda del Plan con sus tres coincidencias | §3.7 | núcleo §2, desacuerdo 4 |
| Ficha H-1 con escenarios, prerrequisitos y nivel | §3.9 | `ART` §5.4.1 |
| Detalle de ejemplos (`UnavailableState.razor`, ruta de Encuesta, `R2:L81`) | §4.1 | núcleo §5 |
| Incrementos completos: U-N4.1 en I1 antes de U-N3.3; U-N4.3 en I3; H-1 en I5; U-N4.8, EJ-N4.13 y EJ-N4.17 en X; diferencia abierta de I2 | §4.2 | `ART` §7 |
| Solapamientos S-3, S-12, S-13 y depósito tus | §6 | `COH`; `ART` §4.6 P-4 |
| K20: origen de U-N4.2 y U-N4.7; `UXG` como profundización | §7 | núcleo §7.2 |
| Siglas propias y lista de fuentes | §8.1 | núcleo §0 y §9 |

Las decisiones K-I.1, P-4, P-8, P-9 y H-1 ya estaban aplicadas. K-I.2 a K-I.5 y K-NI.1 no tocan N4. El tema piloto de §8 es T-N1.1.2, de otro núcleo.

## 5. Lo abierto

1. **Si el organismo exige WCAG.** El núcleo lo elevaba a la integración. Ni `COH` ni `ART` lo deciden. El documento sólo dice que ninguna fuente abierta lo pide.
2. **I2 con pantallas contra «sin pantalla» (`PC:L386`).** Está abierto en `ART` §7. Lo resuelve el coordinador antes de integrar I1 e I2. El documento lo declara.
3. Las URL web no se reabrieron en esta revisión (ver §3).

Sigue: constancia de la WF3b · presidencia
