# Costura G3-a · ejecutor (fase 1328, 2026-12-09 20:2x-20:3x)

Capítulos: 00-Como-Leer, U-N7.1 a U-N7.5. Los cuatro ejemplos son documentos: se verificaron con bash, awk, GNU grep y python3 en el host, como la corrida original (`env -i`). **Sin contenedores y sin turno**; `docker ps --filter name=guias-`: sólo contenedores de G2, no míos.

| Pendiente | Estado |
| --- | --- |
| U-N7.3 H2: casillas 62 y 66 de `Plantillas/Plantilla-Historia-De-Usuario.md` | hecho: las dos llevan la excepción del capítulo (HC-7 y HC-9; HC-8 y HC-9) |
| U-N7.3 H3: `SALIDA.md` de EJ-N7.7, «los otros pasos no cambian» | hecho, con corrida: fuera del repo, el paso 8 da «0 carpeta(s)» en A y en B |
| U-N7.3 H4: registrar la corrida de la historia vaga | hecho: nueva sección de `SALIDA.md`, «Una historia vaga». Confirma el texto: los pasos 4 y 6 no marcan y el 5 da `HC-2: usuario`. El capítulo remite a ella |
| U-N7.2 H4: paso 1 de EJ-N7.6, §2.1 → §1 | hecho (`FPT:L90`, §1). «Fuentes» del documento: §1 en lugar de §2.1 |
| U-N7.2 H1: paso 3 de EJ-N7.6 | hecho: el Plan lo escribe como actividad, y la forma corta lo lee como estado («el módulo … de la etapa base, completo»). Se sincronizó el capítulo (L338) |
| EJ-N7.6 `SALIDA.md` y su sha256 | rehecha con las mismas fuentes: sólo cambian el sha (`9ba8b9d2…`) y `wc` (20.016); siguen 26 de 36 citas. Capítulo L18: `9ba8b9d2…` |
| U-N7.4 H3: t6 a t8 sin «Está hecha cuando»; t8 sin remisión | hecho en `TAREAS-HC-2.md`: columna en el cierre; t8 → T-N7.7.2 (EJ-N7.10). Guion de `SALIDA.md`: awk del paso 5 `7:5`, paso 6 con t6 a t8, paso 9 con EJ-N7.10 y `0[123]`. V5 8 de 8 y V8, 11 ejemplos |
| U-N7.4 H4: t7, «integrarla en una rama corta» | hecho: cada tarea, en su rama corta con revisión (T-N6.1.2); t7 comprueba el arranque desde cero. Capítulo: bloque de la sección 3 recopiado; el tramo de los pasos 4 y 5 coincide con la salida nueva |
| U-N7.5 H1: criterio principal en EJ-N7.8 | hecho como etiqueta, sin tocar la tabla: el punto 4 del `README.md` y la fila 4 de `SALIDA.md` dicen que falta y que es el ejercicio de T-N7.5.2 |
| U-N7.5 H3: lo que falta del 3.º incremento | hecho sin renumerar: los ítems 18, 24 y 25 suman el completado, las capas publicadas y la capa de cruce con KMZ. La fila del 3.º sigue al Plan (L879). Capítulo: copias y el párrafo «resume» |
| U-N7.5 H4: «Depende de» sólo con números | hecho: filas 1, 2, 13, 16, 33 y 37. Lo que no es un ítem pasó al párrafo de antes de la lista. Falla C en `SALIDA.md`: con «Bloque 3» en la fila 20, las cuatro órdenes dan rc 0, y la orden nueva, rc 1. Capítulo: el párrafo «Lo que la orden 4 no ve» |
| U-N7.5 H10: revisión | EJ-N7.1 (`7cbcc15`): U-N7.1 L242 y U-N7.5. EJ-N7.6 y EJ-N7.8 cambian ahora: la presidencia pone el hash al hacer el commit. |
| U-N7.1 (aplicación): el PNG del mapa | hecho como en H10 |
| Mermaid de T-N7.3.1 | queda SIN VERIFICAR hasta la 1165 (decisión 3) |
| 00-Como-Leer | no había nada que correr |

**No hecho, con motivo:**
- `README.md` de EJ-N7.5 («secciones 1 a 3», U-N7.2 H5): no está en la lista, y el capítulo lo presenta como variante.
- §2.1 en ese mismo `README.md`: queda. `FPT:L133` (§2.1) también trata el reemplazo.

**Para el revisor:** U-N7.3 L32 sigue diciendo «El Product Goal del caso, iniciar el módulo…». Después del H1 conviene alinearlo. Lo ve el revisor o la cohesión; yo no lo toqué.

Largos: U-N7.1 46.313 · U-N7.2 44.127 · U-N7.3 62.515 · U-N7.4 51.973 · U-N7.5 57.395. Ninguna sección pasa de 30.000.
