Método: mesa de escritura (carta 019 §2.3; despacho 1151; carta 026 §3) · 2026-12-09 14:4x · voces V-AGI (técnica), V-ACA, V-EDM, V-NOV

# Capítulo 8 (G3-Pruebas) · Escritura

**Caracteres (`wc -m`).** Apertura 2.859 · 8.1 3.815 · 8.2 3.235 · 8.3 3.243 · 8.4 3.407 · archivo 16.559. Por encima de los 2.000 del trazado y por debajo de los 11.000 de 026 §3 (13), por diseño (decisión 8): forma de PL §11.3, sin las siete partes y sin código.

**Lo que `PL` 0.4 no resolvió (§11.3).**
- Anclas de 8.1 a 8.4: `g3-pruebas-1` a `-4` (criterio de esta mesa; no son ids del temario).
- Cada sección: línea de cabecera (marca del tema que aplica, escenarios, ejemplos), «Resumen», «Aplicación a la porción», «Dónde se aprende» y «Fuentes» al pie, sin `####`.
- Sin preguntas guía (no hay parte 5); sumé «Para comprobarlo», una pregunta con su *Pista* por sección (026 §3, 10). Ninguna manda reproducir: no hay órdenes que copiar (026 §3, 11).

**V-NOV marcó y quedó.** Perfil B frente a línea B (8.3, con remisión a MR §4); PostGIS, Domain y Application (8.1); «dobles de los puertos» (8.2); aceptada frente a terminada (8.4); `TC-` (8.1); I4 con enlace al marco.

**Decisiones técnicas (se avisan).**
1. Hilo: HC-2 (EJ-N7.7 y EJ-N7.9); HC-5, como ejercicio. Los dos campos de la plantilla que TR §5 deja al capítulo 8 se llenan para HC-2 con el informe y la lista de terminado de EJ-N5.9 (`8c097dc`), sin predecir nada.
2. «Vista en rojo» de los casos nuevos de HC-2 (TC-203, 206, 207): SIN VERIFICAR. Ausencia buscada en `SALIDA.md` de EJ-N5.9 (pasos 3 a 5 y salida completa), con `grep` de «TC-203|TC203|TC-206|TC-207» y de su falla: sólo aparecen en verde. El rojo capturado es TC-502 (HC-5, falla C).
3. EJ-N7.8 y EJ-N7.10 no están en la lista del despacho para el cap. 8: van por remisión, una línea cada uno (alcance del plan; aceptación a las 46–49 h, antes del Encuentro 3).
4. Una sola línea «Con C», en la apertura, como contraste sin bajada a spec (decisión 5), con la tabla B5 (`ENM-A`; `ART` §5.2.1) y U-N8.1 por id.
5. Plan de Trabajo con cita textual y ancla en `<!-- etapa 6 -->`, cotejada en `FPT` @ `fbc6653`: L757-L759 (aceptación y usabilidad), L765 (responsables), L1555-L1567 (terminado).
6. t5 sirve «Los seis, vistos por la persona de carga» (EJ-N7.9); el texto dice que la aceptación los demostró en capas de abajo.

**Para la presidencia.**
(a) EJ-N7.7, 7.8, 7.9 y 7.10 sin commit: su «Dónde» va sin revisión (`<!-- etapa 6: revisión al confirmar -->`).
(b) Tensión, a la revisión o a la cohesión: el riesgo R-2 de EJ-N7.10 pasa «la prueba de usabilidad» al Bloque 1 si hay atraso. La plantilla del plan dice que lo que pide el Plan no se excluye, y la tarea 8 pide la usabilidad breve en el compromiso. No la toqué.
(c) T-N5.8.2 y U-N8.1 todavía no están escritas: van por id, marcadas para la etapa 6.
(d) `Plantilla-Historia-De-Usuario.md` no estaba a las 14:4x: los nombres de los campos son los de TR §5 y los de la ficha de EJ-N7.7.
(e) Sin mermaid ni corridas pendientes.
