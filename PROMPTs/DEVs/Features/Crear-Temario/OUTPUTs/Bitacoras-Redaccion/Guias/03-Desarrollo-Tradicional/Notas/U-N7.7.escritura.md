# U-N7.7 · escritura (fase 1151, 2026-12-09)

Mesa de escritura del capítulo 6 de la guía 3. Voces de `TR` §0: V-AGI, V-EDM, V-ACA, UX y V-NOV.

**Caracteres (`wc -m`):** apertura 4.201 · T-N7.7.1 12.285 · T-N7.7.2 14.438 · T-N7.7.3 14.896 · total 45.820. Las tres secciones caen dentro de 11.000–26.000 (carta 026, l. 13); la apertura supera los ~1.500 del trazado porque lleva el ejemplo base (PL §4).

**Lo que `PL` no resolvió:**
- Un ejemplo que atraviesa el capítulo: se usó el «ejemplo base» de PL §4 (seis campos una vez) y cada sección dice qué parte del documento usa.
- SIN VERIFICAR del render, «una sola vez» (carta 026, l. 8): queda en la apertura; T-N7.7.2 no lo repite, y su lista pide anotar la versión de mermaid si el eje sale mal.
- «Con C» (despacho; N7: «con C no cambia nada, y se dice») frente a carta 026 l. 7: va como celda C1 en la fila E7, sin párrafo aparte. No se remitió a U-N8.0 porque no hay diferencia que contrastar.
- El Plan no está en «Fuentes» (sólo públicas, carta 019 §5): se cita por sección en el texto y con `<!-- etapa 6: FPT:L… -->`.

**V-NOV marcó:** «hora 39 de A» dibujada en el eje de B → párrafo propio en T-N7.7.3 (supone el mismo ritmo; R-1). «`8s` son horas» → explicado en las decisiones de forma y en el anexo. «Contraste» frente a «Encuentro» → segundo bloque de la parte 2 de T-N7.7.1. «Registro de avance», «mermaid», «mitigación» → términos de apoyo, al glosario común. Abrir un visor de mermaid → «se da por sabido»: deuda del temario.

**Comprobado por esta mesa:**
- Citas del Plan (`FPT` @ `fbc6653`, repo en `e8efd8c`) abiertas una por una: §2.5 L490-L504, tarea 4 L613-L633, §7 L819-L867, Anexo B L1555-L1564, D.1, D.2 L1868-L1878, D.4 L1946-L1956, F, I.
- Mapa: tesela `t10` abierta (antes C, vía R5): «No es trabajo.», «No tiene duración.», «no pertenece específicamente a Scrum».
- SG: `curl` 200, 34.943 bytes; `grep -oi` milestone 0, gantt 0, risk 4. Búsqueda de una palabra en un HTML: el texto dice «la palabra no aparece», no «no existe».
- SEBoK *Milestone* y *Risk* (v. 2.15) y mermaid *Gantt* (12.4.1): citas cotejadas con `curl` + `grep` del HTML.
- Verificaciones 3, 4 y 5 de `SALIDA.md` repetidas en el host: mismas salidas.

**Decisiones técnicas (se avisan):**
1. El texto pega las salidas de `SALIDA.md`, no las de mi repetición.
2. La orden de la verificación 5 se escribe `python3 -I - Plan-Por-Horas-Porcion-B.md < simular.py` (más fácil de reproducir que pegar en la entrada; probada).
3. Errores del contraejemplo repartidos: 2 → T-N7.7.1, 1 → T-N7.7.2, 3 → T-N7.7.3.

**Para la presidencia:**
- `SALIDA.md` no registra la versión de Python; la del host es 3.13.5 (9/12).
- El ejemplo no tiene revisión en `RG/` hasta el commit de cierre: «Dónde» va sin revisión.
- `axisFormat %s` no está en la tabla de formatos de mermaid 12.4.1 (sí en un ejemplo): riesgo para la captura de la 1165.

Sin BLOQUEO. Sin contenedores.
