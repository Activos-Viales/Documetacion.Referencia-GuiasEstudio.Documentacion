Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T17:46-03:00
Quién: presidencia de la mesa

# Carta — el trazado de las siete guías y los dos complementos (fase 1138, etapa 0)

**Qué es el trazado.** Es la spec de cada guía: qué capítulos tiene, qué secciones lleva cada capítulo, qué ejemplos acompañan a cada sección y qué fuentes lee quien escriba. Quien pidió lo aprueba antes de que se escriba una línea (`PLAN` §6.1, etapa 0; `PLAN` §6.3: «el trazado es la spec de cada guía»). La etapa 2 escribe a partir de esto y no vuelve a decidir.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3. Además:
- `BR/` = `CT/OUTPUTs/Bitacoras-Redaccion/`;
- `MR` = `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`;
- `PL` = `BR/00-Forma/Plantilla-Capitulo.md`.

`ART` es ahora la **versión 2.1**, la que queda fija.

## 1. Las piezas que se trazan

Las nueve piezas, con su id, su núcleo y la carpeta de su trazado:

| Id | Pieza | Núcleos (`ART` §5) | Carpeta |
| --- | --- | --- | --- |
| G1 | Guía 1 · Arquitectura .NET Clean | U-N1.9, N1, N2, N3 y N4 (§5.1) | `BR/Guias/01-Arquitectura-NET-Clean/` |
| G2 | Guía 2 · Pruebas: unitarias, de integración y E2E | N5 (§5.2) | `BR/Guias/02-Pruebas/` |
| G3 | Guía 3 · Desarrollo tradicional | N7 (§5.3) | `BR/Guias/03-Desarrollo-Tradicional/` |
| G4 | Guía 4 · Agentes, orquestación, skills y memoria | N11 (§5.4) | `BR/Guias/04-Agentes/` |
| G5 | Guía 5 · Desarrollo con SDD | U-N8.0 y N8 (§5.5) | `BR/Guias/05-Desarrollo-Con-SDD/` |
| G6 | Guía 6 · Capa de IA y aplicaciones conversacionales | N12 (§5.6) | `BR/Guias/06-Capa-IA/` |
| G7 | Guía 7 · Aplicaciones móviles con UICascaron | N13 (§5.7) | `BR/Guias/07-Aplicaciones-Moviles-UICascaron/` |
| C-ENT | Complemento · Entorno, contenedores, Git y CI | N6 (§5.8.1) | `BR/Guias/Complemento-Entorno/` |
| C-MAP | Complemento · Mapas y GIS | N9 (§5.8.2) | `BR/Guias/Complemento-Mapas-Y-GIS/` |

## 2. Lo que leés

1. **En `ART` 2.1:**
   - la sección de tu pieza en §5, entera;
   - §0 (anclas y marcas), §2 (escenarios), §3.1 (método y versiones), §3.3 (producción y compuertas) y §4 (guías, dependencias, orden y rutas);
   - en §6, los ejemplos de tu pieza;
   - §7 (el caso), en lo que toque a tu pieza.
2. **`PLAN`:** §4 (guías, temas dueños y rutas), §5 (forma, lámina, plantillas, árbol y ejemplos) y §6.3 (orden).
3. **`MR` y `PL`,** enteros. Son los borradores 0.2 del marco y de la plantilla del capítulo.
4. **Los documentos de núcleo** de tu pieza, en `CT/OUTPUTs/Bitacoras/Nucleos/`, con sus enmiendas en `CT/OUTPUTs/Bitacoras/Enmiendas/` (ENM-A a ENM-F, en lo que toquen a tu pieza), y su documento de detalle en `CT/ARTIFACTs/Temas/`, si lo tiene.
5. **`REV`,** en lo que toque a tu pieza.

## 3. Los roles

### 3.1 Trazador (uno por pieza)

Desplegás las voces del trazado (`PLAN` §6.2): la voz técnica de la pieza, V-EDM (editor de desarrollo), V-ACA (contenidos académicos), UX (para la lámina) y V-NOV (el lector novato). Escribís `<carpeta>/Trazado.md`, de 12.000 a 30.000 caracteres; el de la guía 1 puede llegar a 50.000.

Lleva:
0. **Cabecera:** `Tipo` trazado · `Fecha` · `Pieza` · las secciones de `ART` que leíste. Después, el índice.
1. **La ficha de la guía:**
   - para quién es;
   - qué deja;
   - qué hay que saber antes, por guía y por unidad;
   - qué rutas de lectura la usan (RL-1 a RL-6);
   - qué escenarios toca.
2. **El índice de la guía,** tal como lo va a ver el lector: un capítulo por unidad y una sección por tema, en el orden de lectura. Va con sus ids y títulos (`PL`: «T-N1.1.2 Solución, proyecto, referencia») y una línea de qué responde cada capítulo. El orden respeta los prerrequisitos de `ART`.
3. **La tabla de capítulos.** Cada fila es un capítulo (la unidad), con:
   - sus secciones (los temas);
   - su marca PPS;
   - sus escenarios;
   - sus ejemplos, con id, estado y carpeta;
   - las fuentes que lee quien escriba, con ruta y sección;
   - el largo estimado en caracteres: unos 6.000 por sección, con un rango de 4.000 a 8.000, SIN MEDIR hasta el piloto.

   **Toda unidad y todo tema de tu pieza en `ART` aparece una sola vez,** y nada que no esté en `ART`. Los alias (por ejemplo, T-N4.8.1) remiten a su dueño.
4. **Las remisiones:** qué toma tu pieza de otras guías y lo resume en una o dos líneas, y qué otras guías toman de la tuya. Así no se duplica (`PLAN` §5.1).
5. **Las plantillas y los anexos de la pieza** (`PLAN` §5.3): cuáles, qué campos llevan y en qué capítulo se presentan. La guía 1 suma `Anexo-Mapeos-EF-Core.md`, y la 7 fija las suyas.
6. **El concepto de la lámina de la guía,** para que la fase de láminas la dibuje (`PLAN` §5.2):
   - la pregunta que abre el recorrido;
   - las preguntas en orden, con el artefacto que deja cada una, como el mapa-simple;
   - qué se ve primero;
   - las hermanas (la 1 con la 2, la 3 con la 5, la 6 a partir de la LD-01);
   - de 8 a 20 elementos con su texto exacto;
   - un boceto ASCII.
7. **El documento:**
   - el frontmatter con los campos de `PL`;
   - si conviene partirlo (la guía 1: ¿un documento por capa? Lo decide el piloto: el trazado deja la propuesta);
   - el largo total estimado.
8. **El orden de escritura** para la etapa 2: qué capítulos pueden ir en paralelo y cuáles esperan a otros, y qué de otra guía tiene que estar escrito antes.
9. **Lo pendiente:**
   - lo SIN VERIFICAR;
   - las preguntas abiertas de `ART` §10 que tocan la pieza;
   - lo que el piloto tiene que medir.

   En la guía 1, T-N1.10.8 espera la respuesta de quien pidió a P-ENM-D.2 (de qué entornos vienen los pasantes). Si no llegó, queda la regla: dos entornos con documentación oficial de su contenedor de inyección.
10. **El ajuste de `MR` y de `PL`:** lo que tu pieza necesita que cambie en el marco o en la plantilla, sin editarlos.

La última línea no vacía es `Sigue: refutación · refutador <Id>`.

### 3.2 Refutador (uno por pieza, a ciegas)

Leés el trazado de tu pieza y sus fuentes, sin el razonamiento del trazador. Atacás:
- **la cobertura:** toda unidad, tema y ejemplo de la pieza en `ART` 2.1 está una sola vez, y no hay nada inventado. Comprobalo con `grep -o 'U-N…\|T-N…\|EJ-N…'`, sobre `ART` y sobre el trazado, y con `comm`;
- **el orden:** que ningún capítulo dependa de uno posterior;
- **los dueños:** que no explique lo que es de otra guía;
- **el Plan:** que siga el árbol, las plantillas y las reglas de los ejemplos;
- **lo privado** en el texto para la guía;
- **lo que un novato no entendería** del índice;
- **la lámina:** si se entiende con sus preguntas.

Escribís `<carpeta>/Trazado.refutacion.md`, de 8.000 caracteres como máximo, con hasta 12 hallazgos. Cada uno lleva P0–P3, ancla, impacto y dirección. Tu texto final tiene 3 líneas como máximo.

### 3.3 Aplicador (uno por pieza)

Verificás cada hallazgo, y lo aplicás o lo rechazás con motivo, con Edit en `Trazado.md`. No rediseñás. Al final del trazado agregás un «Control de cambios»: 1.0 el trazador y 1.1 esta aplicación.

Escribís `<carpeta>/Trazado.aplicacion.md`, de 5.000 caracteres como máximo, con una tabla: hallazgo, verificación, decisión y cambio. Tu texto final tiene 3 líneas como máximo.

### 3.4 Coordinador (V-COO, uno, al final)

Leés los nueve trazados aplicados. Comprobás:
- que cada unidad y cada tema de `ART` 2.1 esté en un solo trazado (las 91 unidades y los 313 temas);
- que las remisiones entre guías sean recíprocas;
- que el orden entre guías sea el de `PLAN` §6.3;
- que las láminas hermanas se pidan lo mismo.

Escribís `BR/Guias/Coordinacion-Trazados.md`, de 8.000 caracteres como máximo:
- la tabla de cobertura por pieza;
- los cruces que no cierran, con la pieza a corregir;
- la lista de lo que quien pidió tiene que mirar al aprobar.

Su última línea no vacía es `Sigue: láminas en borrador (fase 1139) y aprobación de quien pidió (1140) · presidencia`. Tu texto final tiene 3 líneas como máximo.

## 4. Reglas propias

- Escribís sólo los archivos de tu rol. No tocás `ART`, `PLAN`, `MR`, `PL` ni el repo de guías.
- Sin cómputo.
