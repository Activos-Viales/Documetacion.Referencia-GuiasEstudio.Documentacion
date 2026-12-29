# Verificación final · fase 1160 (piezas transversales)

Fecha: 2026-12-09. Sin cómputo. Rutas relativas a `BR/Piezas/`.

**1. Las tres unidades con sus notas: CONFORME.**
- Mapa: `02-…/README.md` (20.269 c), `Estoy-Aca-Que-Aplico.md` (23.697), `Mapa-Simple.md` (9.192).
- Rutas y consultas: `Rutas-De-Lectura.md` (27.033), `Preguntas-De-Consulta.md` (11.690).
- Métodos y anexos: `03-…/README.md` (8.173), `Anexos/Glosario.md` (73.244), `Anexos/Listas-De-Verificacion/` (README y listas de las guías 2 y 5).
- Los 8 archivos tienen nota de escritura, de revisión y de aplicación en `Notas/` (24 notas).

**2. Resumen y remisión por id: CONFORME.**
- Ids extraídos de las piezas: 228 T- y 86 U-. Cada T- tiene su `### <id>` en `BR/Guias/*/U-*.md` (0 ausentes). 85 de los 86 U- tienen su archivo de capítulo. El que falta, U-N13.8, figura en su trazado y lleva `<!-- etapa 6: sin escribir -->` en las 3 menciones.
- No hay código: sólo 3 diagramas mermaid de navegación (rutas, escenarios, líneas A/B/C).
- El glosario tiene 419 entradas, cada una de una línea (≤415 c) con su remisión al dueño. Las que no tienen oración en su guía van como «pendiente de su guía» en las notas.
- El glosario pasa de 30.000 caracteres. Su aplicador ya lo señaló a la presidencia (H6, sin recortar): se repite aquí como aviso, no como observación.

**3. Sin Mapa-En-Dos-Niveles ni los recorridos viejos: CONFORME.**
- `grep` de «dos niveles», «Dos-Niveles» y EJ-N8.11: 0 coincidencias.
- Recorridos viejos (`ART` L1555 y L1557): CON-5 → T-N8.0.2 aparece 0 veces. CON-7 ya no pasa por T-N8.0.4.
- Recorridos de hoy: CON-5 → T-N8.1.3; CON-7 → U-N11.2 y U-N11.3, y T-N8.0.5 remite (los del despacho).
- T-N8.0.4 sólo aparece en `Listas-De-Verificacion/Guia-5-SDD.md`, como lista de su tema, sin relación con CON-7.

**4. Nada de la bitácora, de los hosts ni de los repos privados: CONFORME.**
- Hosts, rutas locales, tokens, `PV/`, `IA.Knowledge.Base`, HDCM y Notions: 0 coincidencias.
- Fases, turnos, `workspace-dev`, ids K-/P-/AJ- y anclas `L…` fuera de `<!-- etapa 6 -->`: 0. Todas las anclas `L…` (PA, PC, DEV, PLAN) están dentro de comentarios de etapa 6.
- Menor, para la 1163: `02-…/README.md` L190 trae, dentro de `<!-- etapa 6 -->`, una nota que nombra «AJ» y «la bitácora» como errata de LC-00. Es un comentario de trabajo y la cohesión lo tiene que quitar antes de `RG/`.

**Veredicto:** CONFORME en los 4 puntos. Avisos para la cohesión: el largo del glosario y el comentario de L190.
