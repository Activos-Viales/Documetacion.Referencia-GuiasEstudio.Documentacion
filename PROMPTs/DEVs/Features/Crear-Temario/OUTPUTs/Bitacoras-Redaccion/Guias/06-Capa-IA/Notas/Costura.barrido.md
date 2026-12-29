Método: barrido, sin cómputo (carta 039 §3; despacho 1328), 10 capítulos y el frontmatter · 2026-12-09 21:3x

# Costura · barrido de la guía 6

**Veredicto: OBSERVADA.** Las remisiones y el frontmatter están bien, y los cinco grupos dan CONFORME. Quedan 2 «pendiente de corrida» en BLOQUEO y un comentario para el commit. No se editó ningún capítulo.

## 1. Remisiones por id
Lo revisé con un script que salta los bloques de código (``` y ~~~).
- Hay 47 anclas, ninguna repetida.
- Hay 913 enlaces `](#…)`: 683 son internos y 230 van a otras guías o al marco. Ninguno está roto, y los 230 llevan `<!-- etapa 6 -->`. Los `mr-*` y `cde-*` existen en `01-Marco-De-Referencia/`.
- Revisé los 142 ids `U-`, `T-` y `EJ-` en prosa, y todos existen. EJ-N12.3, .4, .6, .7 y .17 aparecen en `ART` sólo como rango («12.1 a 12.17», L1426). T-N12.5.1 y T-N12.5.4 son ids retirados y declarados (U-N12.5 L104).

## 2. Frontmatter
`00-Frontmatter.md` existe. Sus 69 `traces` coinciden con los 42 encabezados `U-`/`T-` y los 27 `EJ-N12.*` escritos, sin sobrantes ni faltantes, en el orden de lectura (U-N12.9 después de .2). `confidence` coincide con `RG/…/EJ-N12.2-SALIDA.md` («no medido»).
- **A la cohesión:** `related` nombra `Guias/Complemento-Entorno-Contenedores-Git-CI/`, que no existe: la carpeta es `Complemento-Entorno/`, y ese nombre es su `doc_id`. El mismo nombre está en los frontmatters de las guías 2, 3 y 5 y de Mapas. Hay que alinearlo en todos a la vez, y por eso no lo toqué.

## 3. Alarma de largo (carta 026, L13)
Medí 33 secciones `###` (`wc -m`, sin cortar en `####`). La mediana es 29.555, el P10 15.055 y el P90 48.589. Ninguna baja de 11.000.
- **Más de 40.000 (5):** T-N12.5.2 63.960, T-N12.9.2 59.758, T-N12.5.3 53.673, T-N12.3.4 40.964, T-N12.9.1 40.797.
- **De 30.000 a 40.000 (9):** T-N12.8.1 38.304, T-N12.3.5 34.919, T-N12.6.3 34.741, T-N12.9.5 33.586, T-N12.1.1 33.161, T-N12.1.2 32.803, T-N12.8.2 32.803, T-N12.9.3 31.714, T-N12.6.4 30.916.
- **En el borde (26.000 a 30.000):** T-N12.2.2 29.970, T-N12.1.3 29.645, T-N12.7.1 29.555, T-N12.7.4 28.906, T-N12.2.3 27.281.
- **Cinco definiciones o más** (`**Respuesta` en la parte 2): T-N12.2.3 (6), T-N12.2.2 (5) y T-N12.2.4 (5).
- La lista «Para la 1163» de `Pendientes-Presidencia-G6.md` no trae T-N12.5.2, T-N12.5.3 ni T-N12.3.5. Esta lista la reemplaza.

## 4. Lo que queda en el texto (presidencia y commit)
- **2 «pendiente de corrida» en BLOQUEO:** U-N12.1 L147 (H12, turnos 1455 y 1480) y L1300 (H3, turno 1480). L1300 pide la red de `servidor-local` (`ollama`, `nginx`), y esas imágenes no están en la carta 039: se decide. Las dos van a `Cohesion/Corridas-Pendientes.md`.
- **Comentario con el número de fase:** U-N12.8 L32 («va el commit de cierre de la 1328»). Va con el commit, junto con el H3 de U-N12.9: la revisión de «Dónde» y «Fuentes» que citan EJ-N12.24/.I y EJ-N12.26 es la del commit de la 1328, no `5550b64` (G6-d y G6-e).
- **Para no perder:** el arreglo del H1 de U-N12.9 está sólo en el scratchpad del ejecutor de G6-e (`g6e-1328/foco.patch`). Conviene guardarlo antes de la próxima corrida.
- No queda ningún «A CONSTRUIR», `etapa 6: pendiente` sin turno, «revisión pendiente» ni `<rev>`.

## 5. A la cohesión
- **Paráfrasis entre capítulos:** comparé tramos de 12 palabras, y sólo se repite lo que la cabecera trae por diseño (U-N12.2 L10 ↔ U-N12.9 L10; U-N12.5 L8 ↔ U-N12.7 L8 ↔ U-N12.8 L10). Hay tres casos de texto, no de cabecera:
  - la cita de los términos del proveedor, «Human reviewers may read…», en U-N12.3 L639 y U-N12.7 L361;
  - «cita lo que registró el ejemplo y no lo volvió a correr», en U-N12.6 L273 y U-N12.7 L570;
  - la presentación de `AIL`, en U-N12.1 L83 y U-N12.8 L102.
- **Un solo cambio:**
  - E1 en «Para quién» y en las cabeceras de .1 y .4 (decisión 1 de la 1154);
  - la orden con modelo de EJ-N12.23: README (`dotnet run`) frente a U-N12.6 L759 (`bash`), las dos SIN VERIFICAR;
  - el `<summary>` de `QuitarAprobacionesYaResueltas` (H12 de U-N12.5);
  - T-N12.3.5 y .6 con fecha de consulta propia en «Fuentes»;
  - el catálogo `RG/Ejemplos/README.md` no tiene filas EJ-N12: le faltan `EJ-N12.2-SALIDA.md`, `EJ-N12.5-a-7-SALIDA.md`, EJ-N12.10 y EJ-N12.15;
  - las pruebas de EJ-N12.25 por nombre en el ADR 0004: el control 5 de `verificar.sh` no reconoce los casos con parámetros (G6-d).
- **Erratas a la 2.1.3:**
  - ya están en `ERR`: T-N12.3.5 (título) y T-N12.3.6 (nuevo), L9, L10 y L69;
  - faltan en `ERR`: el dueño de MCP (`TR` §9, hallazgo 2: `ART:L1048` frente a `ART:L1171`) y el tercer ancho de EJ-N12.26 (`TR` §9, hallazgo 4).
- **Propuestas de G4:** la guía 6 no las tiene. Las de los grupos de esta guía son las de arriba.
