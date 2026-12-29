# U-N7.3: notas de la mesa de escritura (fase 1151, 2026-12-09)

Voces (TR §0): V-AGI (técnica), V-EDM, V-ACA, UX y V-NOV. Sin contenedores ni turno.

**Caracteres (`wc -m`, con comentarios).** Apertura 3.114 · T-N7.3.1 12.305 · T-N7.3.2 11.491 · T-N7.3.3 19.751 · T-N7.3.4 11.935 · total 58.596. Plantilla 4.579. Las cuatro están en el rango 11.000–26.000 (carta 026, l. 13). T-N7.3.3 es la más larga: lleva HC-2 entera y `verificar.sh` entero (l. 1 y 3).

**Verificado hoy.**
- `SG`: HTML (200, 34.943 bytes); «epic», «user stor» y «acceptance criteria»: 0 apariciones en el texto completo, sin distinguir mayúsculas (carta 019 §6). Las citas salen del HTML.
- `AA`: tres páginas bajadas con `curl`; citas tomadas del HTML, no del extractor.
- Plan: `FPT:L528-L533`, `L566-L567`, `L2344`, `L2360`; `PA:L239`, `L384`; `PC:L158-L164`; `PG:L67-L69`.
- `CE1` en `82b2fe1`: N7 da `L56` y `L85-L92`; hoy son `L60` y `L89-L91`. Las anclas van en comentarios; el texto cita por sección.
- Citas «…» contra sus fuentes con un script: no aparecen sólo los rótulos, los ejemplos malos propios y el objetivo ILUSTRATIVO.

**Lo que `PL` no resolvió.**
- Ningún ejemplo de documento trae la orden de las comparaciones de lectura. En T-N7.3.1, la comparación EJ-N7.6 ↔ EJ-N7.7 va como lectura, sin orden ni salida, porque ninguna `SALIDA.md` la registra.
- `verificar.sh` vive sólo dentro de `SALIDA.md`. Lo pegué entero como archivo de apoyo (l. 3), y la ruta del caso como `01-Marco-De-Referencia/Caso-De-Estudio.md`, su destino en `RG/`, que hoy no existe (`SALIDA.md` dice `<ruta>`).

**V-NOV marcó y quedó.** Capacidad, período, entrevista, guion, perfil, funcionalidad, requisito, beneficio y caso borde quedan definidos como términos de apoyo. También van glosados MVP, MAUI, QGIS, SDD, PPS e «iteración». Las siglas E, C e I se remiten al marco en la apertura. «Como organismo» (HC-7 y HC-8) va como borde discutido, con pregunta guía.

**Decisiones técnicas (se avisan).**
1. La plantilla tiene 12 campos, como EJ-N7.7, y no los 9 de TR §5: rol, acción y beneficio van separados, y se suma «Escenario, contexto y etapa». Va en `Plantillas/`, según la decisión 1.
2. Épicas: alineadas. EJ-N7.6 y EJ-N7.7 dan la misma, red vial e inventario (HC-1 a HC-6), con HC-7, HC-8 y HC-9 sin épica. Diferencia menor: sólo EJ-N7.6 usa el id «ÉP-1». No toqué los ejemplos.
3. Lo que escribe el lector es «una historia con su ficha»: HC-2 entera (l. 1).
4. Criterio de esta guía: no fijar un número de criterios (`EG` y `CE1` piden 3), sino uno por regla.
5. Criterio de esta guía: la revisión del criterio sin sistema, en I0.
6. «Con C» compara y remite a [U-N8.1], como en U-N7.1 y U-N7.6.
7. Las fuentes de la parte 7 son sólo las públicas: el Plan se cita en el texto y no va en «Fuentes».

**Pendiente de corrida:** el render del `mermaid` de T-N7.3.1 y su validez sin `mmdc` (SIN VERIFICAR); `verificar.sh` en macOS.
