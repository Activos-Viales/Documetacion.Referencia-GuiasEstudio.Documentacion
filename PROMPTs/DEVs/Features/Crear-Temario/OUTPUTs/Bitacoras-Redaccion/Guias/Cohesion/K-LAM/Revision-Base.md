# Revisión independiente del aporte (CONTRIBUTING §4)

Fecha: 2026-12-12 · Pieza: `Laminas-Poster-Con-Metafora` 1.0 (616 líneas) · Revisor que no estuvo en la mesa ni en el ensayo.

## Veredicto: **APTA**, con observaciones

No hay P0 ni P1. Los dos P2 conviene corregirlos antes del PR. Las dos piezas de las que depende (`Diseno-Por-Criterios` 1.2 y `Mesa-De-Expertos-A-Pedido` 3.3) no se contradicen con ésta.

## Compuerta (sobre una copia de origin/main, con la pieza adentro y el índice regenerado)

- `--perfil publicador`: **verde**, «las once verificaciones pasan». Usó la lista privada: 29 términos, sha256 06cb1cd2…; 0 aciertos en 324 archivos. [9] neutralidad: 0 líneas. [10] dependencias y [11] forma: 0 fallas. Lo que informó (sin falla) es ajeno a la pieza. No hizo falta correr `--perfil nucleo` aparte.
- `grep … neutralidad.txt | grep -nP -f - <pieza>`: vacío (rc=1).
- Copia borrada al terminar.

## Lo que se comprobó sin hallazgo

- **Forma:** once campos en orden; Estado `Vigente`; `Compatible-con: Rule-Forma-De-Conocimiento.md 1.3` (la regla está en 1.3); alias ASCII de 27 caracteres, igual al nombre del archivo; §0 a §10 sin omisiones; Mapa de carga; 27 ítems de §6, todos con nivel y forma de verificación; «Origen» = `generalizado de un destino privado`; «Dependencias» cubre las tres remisiones del cuerpo.
- **Privacidad:** sin rutas, hosts, IP, sesiones, fases, cartas ni expedientes. El destino figura como «un organismo vial».
- **Fuentes W3C:** las dos citas de WCAG 2.2 (1.4.3 y 1.4.11) se abrieron hoy y coinciden con el texto literal.
- **Fidelidad (seis afirmaciones):** 1) 30/29/27 y «lectura rápida, valor artístico»: Veredicto L17 y L23. 2) gris: 19 niveles no alcanzaron y 51 sí (101/133 contra 82): Aplicacion H2. 3) 6,39 y 3,17: Oficio-Compositor L14, Aplicacion L19. 4) satélite con 126, 687, 258, 122, 36 y 604–659 px: Oficio-Compositor L58, LEEME L159-160. 5) 65 + 6 + 5 = 76: Revision L44, Aplicacion L22. 6) «uno se amplió… otro se apartó»: **parcial** (hallazgo 5). También se comprobaron 17–27 % (version-1.1/LEEME L79), la cita octilineal (Concepto-A L78, L143-144), «200 ejemplos; 117» (LEEME L34) y la reserva del 8 al 15 % (Oficio-Jurado L42; A L79; B L81).
- **Pregunta fija de §4:** **no**. La pieza no actúa fuera ni amplía herramientas ni permisos: §8 deja la publicación y los permisos al espacio que la adopta. Despachar agentes y buscar en la web son parte de su tarea.

## Hallazgos

| # | Nivel | Dónde | Hallazgo | Arreglo |
| --- | --- | --- | --- | --- |
| 1 | P2 | §6 L554-557; §2.2 L143; §2.5 L237 | Tres faltas del ensayo (Comparación 4, 5 y 7: inventario sin armar, falta la frase de los 30 s, el jurado delega la tabla de elementos) entraron en §6 sólo como `[recomendado]`, y el inventario armado no tiene ítem. Una mesa que repita el ensayo igual cumple. El motivo de Correccion.md («no deja sin conformidad a quien la declaraba») no vale para una 1.0 que nadie adoptó todavía | Pasar a `[obligatorio]` la tabla de elementos completa del jurado. Sumar un `[obligatorio]` `[enumerable]`: la carta trae el inventario armado (elemento, tipo, nombre literal, cuenta) en secciones numeradas |
| 2 | P2 | §6 L542; §3.4 L393-395 | El ensayo copió los 46 px del A2 (Comparación §2, criterio 3), y §6 sólo pide «un mínimo». Lo que no se traslada (§3.8) no tiene control | Un `[obligatorio]`: el mínimo se calcula para el formato elegido (pt × ppp / 72), con la cuenta escrita, y no se toma del caso |
| 3 | P3 | §6 L535 | «Una figura por tipo» se pide a cada concepto pero no a la especificación después de los injertos. El ensayo falló ahí («papeleta» para tres tipos; Comparación 3) | Extender el ítem al veredicto y a la especificación |
| 4 | P3 | §10 L616 | Dice «23 recursos» y §1.2 trae 26 | Corregir la fila antes de fusionar. Se queda en 1.0, porque es la primera emisión y no hace falta subir a 1.1 |
| 5 | P3 | §2.8 L284 | Aplicacion L33: se ampliaron H3 y H9, y en H6 y H14 se eligió una opción (H14 con apartamiento). La pieza dice «uno se amplió» | «Dos se ampliaron (uno porque el control nuevo encontró el defecto en otra guía) y uno se aplicó con apartamiento medido» |
| 6 | P3 | §3.1 L302-304 | Repite con otras palabras la regla de hechos de `Diseno-Por-Criterios` §2, paso 1 («dos o más fuentes», etiquetas), que ya es una dependencia | Citar `Diseno-Por-Criterios` §2 y dejar sólo lo propio: «una convención es estilo, no garantía de lectura» |
| 7 | P3 | §2.4 L191 | «Hacia 2:» es ambiguo: no dice qué se puntuó 2 ni quién lo hizo | Escribir qué fue (H5, P2 de la revisión) o el puntaje del jurado |
| 8 | P3 | §2.4 L209 | «El mapa sumó 30» se lee contra los ocho criterios de la tabla, pero la suma fue sobre siete (el 8 nació después; Veredicto L6-17) | Agregar «sobre los siete criterios de entonces» |

El Tool-Prompt en borrador queda fuera de este aporte, como pide el encargo.
