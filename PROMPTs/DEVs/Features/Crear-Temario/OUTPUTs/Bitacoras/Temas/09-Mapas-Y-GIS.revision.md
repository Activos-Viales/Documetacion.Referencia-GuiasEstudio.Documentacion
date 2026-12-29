# Revisión de fidelidad — 09-Mapas-Y-GIS.md (N9, «Mapas y GIS»)

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/09-Mapas-Y-GIS.md`, escrito por el redactor con la carta `evidencia/020`.
- **Mandato:** carta `evidencia/025`, con el agregado de la presidencia de las 15:39 (largo admitido 42.000; restituir lo fiel recortado).
- **Fuentes cotejadas:** núcleo N9 1.1 (`CT/OUTPUTs/Bitacoras/Nucleos/09-Mapas-Y-GIS.md`); `ART` §4.3, §4.4, §5.4.4, §6, §7, §8 y §9 (correcciones); filas de `COH` que nombran N9 (§2.1, §3, §5 S-11 a S-13, §6 K-I.5, §7 P-4 y P-11).
- **Caracteres (`wc -m`):** antes 29.955; después 41.966. **Restituidos: 12.011**, de §0, §1, §2, §3 (las cinco unidades), §4, §5, §6, §7 y §8.

## 2. Completitud

Comparación por ID con `grep -oE` y `diff` entre el documento y el núcleo: **sin diferencias**.

| Clase | Documento | Núcleo | `ART` §5.4.4 / §6 |
| --- | --- | --- | --- |
| Unidades U-N9.x | 5 | 5 | 5 |
| Temas T-N9.x.y | 23 | 23 | 23 |
| Ejemplos EJ-N9.x | 11 (1 a 10 e I) | 11 | 11 (§6: «EJ-N9.1 a 9.10 y 9.I») |

Forma: secciones 0 a 8 con índice; mermaid con apertura y cierre (2 cercas); sin «Voces de la comisión», «Control de cambios», tablas de K ni hallazgos H-…. Tras la corrección, los hermanos se nombran completos y existen los diez en `CT/ARTIFACTs/Temas/`. El largo queda en 41.966, dentro de 42.000.

## 3. Anclas abiertas

Se abrieron con `sed -n` y `grep -n` **84 anclas**, repartidas entre §1 y §8: `P:indexes/01` (11), `02` (11), `05` (8), `00` (1); `PLAN` (21); `IDEA` (11); `MAP` (13); `S:` (3); `N4` (2); `IN/Temario-Stack-Dot-NET.md` (1); `001` (1); `LD/…/Zalando-y-otras.md` (1). **Sostienen 82. No sostienen 2:**

- `N4:L71` y `N4:L203`, que el núcleo citó para la frase «El componente de mapa Leaflet …: N9» y para «Integración con mapas» / «manipular el DOM que Blazor administra». En N4 1.1 esas líneas hablan de escenarios (L71) y de un asistente de pasos (L203). Las citas existen, pero en otras líneas: L78, L242 y L246.

Las URL externas (`NPG-NTS`, `PGIS-GEO`, `LF-GJ`, `LF-REF`) no se reabrieron: el revisor no tiene red. Se conservan las citas del núcleo, que las abrió el 2026-12-06.

## 4. Correcciones

| # | Qué | Dónde | Fuente |
| --- | --- | --- | --- |
| 1 | Anclas de N4 corregidas a `N4:L78`, `L242`, `L246` | §1 «Qué queda fuera»; T-N9.4.7; §8 | `grep -n` sobre N4 1.1 |
| 2 | Marca SIN VERIFICAR agregada por el redactor en T-N9.4.2 («hasta abrir su referencia»), que el núcleo no pone ahí; se restituye el texto del núcleo y la marca queda en T-N9.4.7 | T-N9.4.2 | N9 §4.4; `ART` K-I.5 |
| 3 | Prerrequisitos de U-N9.3 («para la práctica», U-N6.2) y de U-N9.4 («para la construcción», U-N4.6 explícita) | §3.3, §3.4 | `ART` §5.4.4 y §4.3 |
| 4 | T-N9.3.2: frase de `ART` sobre lo que se lee en T3, y la pregunta citada de T-N2.2.2 | §3.3 | `ART` §5.4.4 y §5 |
| 5 | T-N9.3.4: SIN VERIFICAR y A CONSTRUIR, cada uno con su motivo | §3.3 | N9 §4.3; `ART` §5.4.4, P-11 |
| 6 | Capacidades 5, 13, 15 y 16; tabla de escenarios y contextos (C2 y C3 con ancla); citas de los practicantes A y C; «Qué queda fuera» completo | §1 | N9 §1.2–§1.4 |
| 7 | Cadena de preguntas con sus columnas concepto y artefacto | §2 | N9 §3.2 |
| 8 | Contenidos, contrastes AS-IS, citas completas y guías recortadas, en los 23 temas | §3 | N9 §4.1–§4.5 |
| 9 | Metodología de U-N9.1 con el reemplazo de dominio de `MAP` y el enlace roto de las imágenes | §3.1 | N9 §4.1, §7.1 |
| 10 | Contraste de las tres fuentes de mapas (Plan, idea, SigmaVial) | §3.5 | N9 §7.2 |
| 11 | Tabla de ejemplos con tipo, estado y aporte al caso | §4 | N9 §5; `COH` P-11 |
| 12 | Anclas `ART` §4.3 y §7 en lo escalonado y en los incrementos; flecha N3 → N9 con su ancla | §4, §5, §6 | `ART`; `COH` §2 |
| 13 | P-4 (el caso esencial va sin E5) y el SRC como dato del organismo | §7 | `COH` §7; N9 §6 |
| 14 | Tabla de fuentes, que faltaba, aunque el título de §8 la anunciaba | §8 | N9 §9 |
| 15 | Siglas `S:` (ruta completa), `LD/`, `N2`, `MAPA`, `COH`, `ART` y `001` | §0 | N9 encabezado; `ART` §0 |
| 16 | Hermanos `02-…`, `04-…` y `06-…` escritos con su nombre completo | §6 | carta 025 §2.5 |

Decisiones de la integración verificadas: K-I.5 (Leaflet 1.9.4) aplicada; K-I.1 a K-I.4 y K-NI.1 no tocan a N9; las correcciones de §9 no nombran a N9; las unidades están en I0, I6 (en el orden U-N9.3 → U-N4.6 → U-N9.4) e I7; el piloto de §8 no es de N9. Las cuatro diferencias que declaró el redactor se confirman contra `ART`.

## 5. Lo abierto

- **Anclas de N4 en el núcleo.** El núcleo N9 1.1 sigue citando `N4:L71` y `L203`, que no sostienen la cita en N4 1.1. El documento ya las corrigió; corregir el núcleo no es de esta carta.
- **Nota de la diferencia de anclas en §8.** No se agregó: el documento queda a 34 caracteres del tope. La corrección consta en este informe.
- **SRC, funciones de PostGIS y librería .NET para KMZ:** siguen como ILUSTRATIVO, A CONSTRUIR y SIN VERIFICAR, como deciden `ART` y el núcleo. Las resuelve la segunda instancia.

Sigue: constancia de la WF3b · presidencia
