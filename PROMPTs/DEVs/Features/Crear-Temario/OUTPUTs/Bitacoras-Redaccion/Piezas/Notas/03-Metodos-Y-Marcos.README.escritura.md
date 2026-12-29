# 03-Metodos-Y-Marcos/README.md · escritura (fase 1160, unidad 3, escritor C)

**Caracteres** (`wc -m`): 7.637 en total. Por sección: cabecera 562; índice 268; §1 las tres líneas 3.063 (con el mermaid); §2 Clean frente al esquema clásico 1.653; §3 tradicional frente a SDD 1.453; §4 qué hay en la carpeta 633. Sin cómputo.

**Fuentes leídas.** `ART` §3.2; `MR` §7 y §9; `TR-G5` §1, §2, §5, §9.4 y §10; carta 028 §0; las aperturas de U-N1.2, U-N1.9, U-N7.2, U-N8.0 y U-N8.1; T-N8.1.3, parte 1; `RG/03-Metodos-Y-Marcos/` (EJ-N1.18 y EJ-N8.12 con sus `SALIDA.md`).

**Lo que `PL` no resolvió.** `PL` es la forma del capítulo; una pieza que resume y remite no tiene las siete partes. Se usó: título, párrafo «resume y remite», índice, una sección por comparación y la tabla de archivos. Las remisiones van por id con `<!-- etapa 6 -->` (`PL` §5.1); los 16 ids pasan `grep '^### <id>'` / `'^## <id>'` en `BR/Guias/*/U-*.md`.

**Decisiones técnicas (se avisan).**
1. **La línea C sigue a `TR-G5`/`RN8`, no a `ART` §3.2:** Spec Kit, un desarrollador con su agente, por funcionalidad, con los nombres de los pasos en inglés y su glosa (`TR-G5` §9.4); sin el puente al descenso de Scrum; B y C «lado a lado», contraste y no integración (carta 028 §0.1). Despacho, «El rediseño de la guía 5».
2. **El OK de la 1240 no consta** al escribir (20:30): `grep -n 1240 CT/OUTPUTs/Bitacoras/README.md` da sólo la L151 (la 1240 depende de la 1251) y ningún «Cierra la 1240». Por eso lo de la guía 5 lleva `<!-- etapa 6: guía 5 sin aprobar -->`.
3. **La guía de SDD en equipo no se nombra** (despacho: no entra en esta fase); queda una frase neutra: «Cómo trabaja un equipo entero con SDD no es tema de la guía 5».
4. **El README remite también a EJ-N8.18** (`02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`), como pide el despacho, y a EJ-N8.10 (A CONSTRUIR, sólo en su línea de estado).
5. **El enlace al marco (`#mr-lineas`)** lleva un comentario: la línea C de `MR` §7 todavía describe el ciclo del curso (MR-2 de `TR-G5` §10, pendiente). El README no lo repite.
6. **El enlace a `Preguntas-De-Consulta.md`** apunta al archivo de la unidad 2, escrito en paralelo: la cohesión comprueba que exista.

**V-NOV.** Marcó «regla de dependencia», «funcionalidad», «agente de código», «spec» y «artefacto»: van al glosario, y el README lo dice al final. Marcó «Product Goal», «backlog» y «Sprint» en la línea B: quedan dentro del descenso, con la remisión a la guía 3, que los enseña. Marcó las letras A, B y C: una frase avisa que no son los perfiles ni las porciones, con enlace a `MR` §4.

**Cotejo** (despacho, «Cotejo, al final», para `03-…`): Clean frente al esquema clásico (U-N1.9, EJ-N1.18) y tradicional frente a SDD (T-N8.1.1, EJ-N8.12): los dos, con su archivo existente en `RG/`. Nada BLOQUEO.
