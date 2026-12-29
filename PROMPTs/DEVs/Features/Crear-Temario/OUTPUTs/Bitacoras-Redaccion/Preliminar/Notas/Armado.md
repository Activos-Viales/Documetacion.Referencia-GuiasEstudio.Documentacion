# Fase 1161 · armado (rol 1)

2026-12-09. `./armar.sh` (bash, gawk, sed; sin red ni contenedores), salida 0; corrido dos veces, mismo resultado (sha256). `./armar.sh --comprobar` repite sólo los controles.

**Cómo arma.** Entrada del redactor, y en el orden de su índice cada bloque `## U-…` hasta el primer `###`; el capítulo entero (U-N1.1, U-N5.1, U-N7.3) va completo en su lugar, sin apertura repetida. Partidas: el 2.º `##` del archivo. H-1 y el anexo: título y su línea «**Qué …**». Rótulo debajo de cada `##` de capítulo. Láminas: los PNG de pantalla vigentes (LG-01 y LG-03 de la 1325; LG-02 2.0). Caso: copia, salvo sus 8 enlaces al marco.

**Enlaces.** Si el ancla está en otro documento de la preliminar, va a ese archivo (p. ej. `Caso-De-Estudio.md#cde-matriz`); si no, texto «… (en la guía completa: T-…)»; los del marco, «(en el marco de referencia)» o nada si ya lo nombra.

## Salida (recortada)

```
enlaces a texto: 655 (G1 438, G2 104, G3 105, Caso 8) · t- 464, mr- 137, u- 50, g3- 4
== 1. wc -m: G1 283632 · G2 105715 · G3 93585 · LEEME 3455 · Prueba 3993 · Caso 30478
== 2. rótulo: Guia-1 42 (esp. 42) · Guia-2 9 (9) · Guia-3 9 (9)
== 3. rotos: 0 · anclas repetidas: 0
== 4. bitácora (PC:L, ART L, K-, P-, PN-, AJ-, fase): ninguna
== 5. hosts: ninguno · IP privadas: ninguna · privados (IDEA, KB): ninguno
== 6. comentarios HTML fuera del código: 0
== 7. orden contra el índice: G1, G2, G3 igual
   temas ### = los del capítulo entero: G1, G2, G3 igual
== 8. láminas: las tres igual a Laminas/ (cmp)
== 9. secciones > 30.000: ninguna (máx. T-N7.3.3 21369; T-N5.1.4 20179)
== 10. guias- de la 1161: 0 contenedores, 0 volúmenes
```

## Prueba aislada de los controles

En una copia en el scratchpad (`PRELIMINAR_OUT=…`), una falla por control: un rótulo menos (8/9), `#t-n9-9-9` y `Nada.md` (2 rotos), un `<a id>` repetido (1), `PC:L345`, `K-I.1` y «fase 1161» (marcados), `i9dev` y `192.168.1.20`, `Lab-Ideas.Iniciales`, un comentario (1), un `##` fuera de orden (DISTINTO), un `###` de más (DISTINTO) y un PNG con un byte más (DISTINTA). Todos dieron la falla; lo mismo dentro de código en línea no se marcó. El control 9, con una sección de 30.538 caracteres: «(>30.000)». Primero el control de IP no veía `192.168.x.x`: corregido y vuelto a probar.

## Alcance de los controles

- 4 y 5 son listas de patrones: no ven `ART` sin `L` ni un privado con otro nombre (hallazgos 1 y 2).
- No se abrieron las URL externas: «roto» cubre anclas y archivos locales.
- Hallazgos para la 1163: `Notas/Preliminar.hallazgos.md`.
