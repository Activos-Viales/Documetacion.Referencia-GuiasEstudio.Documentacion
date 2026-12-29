# LG-06E · Contrato del pedido (pieza `Laminas-Poster-Con-Metafora` §5.1)

Mar 2026-12-15 13:20 (-03). Presidencia de la mesa del póster, decisión D50.5 (`Cohesion/Decisiones-Presidencia.md` L256): «el póster LG-06E (A2), la LG-06 en 2.3 con su paso 5 extendido y una proyección de seis hojas como máximo». El pedido es el de `G6-EMB/Plan-De-Fases.md` («El pedido del póster, para pegar»), con los parámetros de `K-LAM/Tool-Prompt-Pedir-Lamina-O-Poster.md` §2. La carta de la mesa está en `Carta.md`, en esta carpeta, y lleva el inventario armado entero (§1).

```text
Tema: Embeddings y búsqueda vectorial en .NET. El panorama de la guía 6 (Capa de IA), unidad U-N12.4
      «¿Qué sabe el modelo? La escalera de conocimiento», temas T-N12.4.3 a T-N12.4.5. Id: LG-06E
      (la segunda lámina de la guía 6, como LG-05E lo es de la 5).
Quién lee: un desarrollador .NET que ya conectó su aplicación a un modelo de chat y nunca armó una
      recuperación. Conoce de memoria una API con su base de datos. Lo mira de pie o proyectado, sin la
      guía abierta.
Formato: tres salidas.
      (1) Póster A2 apaisado, 7016 × 4961 px a 300 ppp; PNG de impresión de 7016 px y de pantalla de 2400 px.
      (2) La LG-06 (pizarra de la guía 6) en su versión 2.3: sólo crece su paso 5, sin mover lo aprobado
          (Diseno.md §5; pieza §3.3).
      (3) Proyección de 1920 × 1080: cuerpo de 40 px o más, una idea por hoja, 6 hojas como máximo.
Inventario: Carta.md §1 (6.1 a 6.9 con elemento, tipo, nombre literal y cuenta), armado desde Diseno.md §6
      y cotejado con el capítulo (06-Capa-IA/U-N12.4.md, T-N12.4.3 a T-N12.4.5), el ejemplo
      (EJ-N12.27, README.md y SALIDA.md) y 1571/Anclaje.md. Manda el capítulo; cada diferencia, anotada
      (Carta.md §1.10, Δ1 a Δ10).
Referencias de quien pide: de contenido, no de dibujo: la figura 8.1 «Ingesta y consulta de un RAG, con el
      filtro antes de comparar» de Dot-Net-Integration-AI-Layer-Guide 1.3.0 (revisión 9572a63, L1644-L1667;
      Carta.md §2); y la LG-06 vigente (2.2; copia de su PNG de pantalla en referencia/).
Restricciones: publicación pública; nada privado en lo que se dibuja ni en la definición y el generador que se
      publican; lista de términos privados fuera del archivo (variable LG06E_PRIVADOS, y LG06_PRIVADOS para la
      2.3, armadas en memoria desde el bloque V2 del despacho 1163, como verificar_todas.py); los proveedores
      con clave, SIN VERIFICAR; datos ILUSTRATIVOS; ninguna cifra de calidad; la cita de Anthropic, literal, con
      URL y fecha; dibujo por código (definición JSON → generador con la biblioteca estándar → verificador →
      Inkscape con tope de 60 s), sin imágenes externas ni SVG editado a mano; DejaVu Sans, Condensed y Mono;
      sin contenedores.
Criterios extra del jurado: «Los dos caminos». Mide si indexar y preguntar se ven como dos caminos que se juntan
      en el almacén, con el mismo modelo de embeddings en los dos. Un 5: quien mira señala dónde se encuentran
      el vector de la pregunta y el del fragmento. Un 2: una sola fila de flechas. Lo pasa un concepto malo que
      esconde la lista por términos: se lee junto con la cobertura del inventario. (Carta.md §4, criterio 9,
      con la nota Δ5 sobre «el almacén».)
Destino: G6-EMB/Poster/ (esta carpeta); la LG-06 2.3, en OUTPUTs/Laminas/LG-06-Capa-IA/.
Aceptación: están 6.1 a 6.9 con sus cuentas; los nombres de 6.5 y la fórmula de 6.6, literales; pasan los
      verificadores (el de la LG-06, con 35 temas); nada privado; y los criterios de la pieza, §6.
```

## Lo que se comprobó antes de despachar

| Qué | Cómo | Resultado |
| --- | --- | --- |
| Los cuatro parámetros obligatorios (`Tool-Prompt` §6) | Lectura del pedido | `tema`, `quien_lee`, `inventario` y `destino` están |
| Los nombres del inventario | Cotejo de `Diseno.md` §6 con el capítulo (L320-L976), el README y la `SALIDA.md` del ejemplo, y `1571/Anclaje.md` | Diez diferencias anotadas (Δ1 a Δ10, `Carta.md` §1.10); ningún P0; el único P1 del anclaje (la revisión de las citas al ejemplo) ya lo aplicó la presidencia el 14/12 21:17 y no se dibuja |
| «A CONSTRUIR» y SIN VERIFICAR | `1571/Conector.md`, `Corrida.md` e `Integracion.md` | Nada queda «A CONSTRUIR»: el conector corrió con la regla R0 (sin reemplazo). SIN VERIFICAR: Voyage AI y todo proveedor con clave; los vectores del modelo en el almacén; la fusión del conector con el modelo; los tiempos; el umbral de coseno (sin calibrar); dónde deja de alcanzar la memoria |
| La cita de Anthropic | Página abierta hoy, 2026-12-15 13:1x: https://platform.claude.com/docs/en/build-with-claude/embeddings | Dice, letra por letra: «Anthropic does not offer its own embedding model. One embeddings provider with a wide variety of models and capabilities is Voyage AI by MongoDB.» y «you should assess a variety of embeddings vendors to find the best fit for your specific use case». Coincide con el capítulo (L534) |
| Que el lienzo A2 se pueda renderizar y recortar (pieza §3.5) | SVG de prueba de 7016 × 4961 con texto de 46 px, en el scratchpad; Inkscape 1.4 con `timeout 60 taskset -c 23`; recorte con PIL | Impresión 7016 × 4961 en 1,9 s; pantalla 2400 × 1697 en 0,5 s; recorte sin error. Con contenido real, lo mide el compositor |
| El alto de la LG-06 | PNG vigente: 2400 × 10922 | El tope conocido es el del recorte, 32.000 px (pieza §3.5): margen amplio para el crecimiento del paso 5 |
</content>
</invoke>
