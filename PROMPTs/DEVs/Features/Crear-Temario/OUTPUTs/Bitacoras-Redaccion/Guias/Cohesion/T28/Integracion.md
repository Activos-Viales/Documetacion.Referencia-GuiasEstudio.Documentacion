# Integración de Resumenes/Primera-Entrevista.md (0.7.3)

Al empezar: rama construccion/2.11 · HEAD 446fd0e · status --porcelain vacío (el resumen ya estaba en HEAD) · 2026-12-28 21:06.

## 1. Correcciones (Cotejo: P0 0 · P1 5 · P2 6; todas aplicadas)
- P1 L66-67: fuera «si la revisión no llega… se hace igual»; el envío anticipado, como propuesta.
- P1 L62: frase nueva: el Plan separa reunión de arranque y primera entrevista; juntarlas es propuesta, a preguntar a los tutores.
- P1 L50-55: suma el informe de traspaso y el estudio de factibilidad sin la prueba exploratoria.
- P1 L119-130: «las principales filas» y filas 39, 41 y 44.
- P1 L80/156-170: el guion pasa a `01-escuchar/guion-E01.md`, en la tabla y en el árbol.
- P2: «por la vía de la aplicación» (L54); «bacheo o daño de pavimento» (L53 y L57); «el organismo o la facultad» (L37); «Somos los practicantes» (L90) y el reparto «para cuando los tres empiezan juntos» (L134); marco con #mr-glosario (L32).
- P2 L125: «sesión guiada» pasa a «demostración guiada», no a «visita guiada» como sugería el cotejo: es una muestra del SAER, no un recorrido.

## 2. Forma
Sin frontmatter, como las Presentaciones; ningún verificador lo pide (V1-V9 en verde).

## 3-4. README y CHANGELOG
README: 0.7.3 vigente y 0.7.2 a las anteriores; árbol con `Resumenes/` después de `Presentaciones/`; en §1 una viñeta con el enlace. CHANGELOG: sección cl-0-7-3 con dos viñetas (el resumen y el README).

## 5. Verificación
- armar.py: 0; no cambia lo publicado.
- correr_todo.py: V1 a V9 VERDE; V1 0 (12 por excepción), V2 0.
- probar.py: PASA; carpeta borrada.
- Enlaces relativos del resumen, README y CHANGELOG: 0 rotos (archivo y ancla); rutas /vm/ o /home/: 0.
- control-rg sobre la lista (diff) y sobre copias enteras: RECUENTO {} sin avisos.
- Palabras de bitácora en el resumen: 0.
- armar.py otra vez: status y diff idénticos (3 archivos M).
- Lista: T28/lista.txt. Sin commit.

## Rojos
0.

## Observación (fuera del encargo)
README §1 todavía dice «el temario, versión 2.4»; la vigente es 2.5. Anterior a este cambio; no lo toqué.
