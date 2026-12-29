# Pedir una lámina o un póster — el pedido con sus parámetros, para que la mesa de láminas con metáfora lo diseñe

**Alias:** Pedir-Lamina-O-Poster
**Naturaleza:** propio
**Tema:** El pedido de una lámina, un póster o una pizarra que reúna un conjunto con una metáfora, con sus parámetros (tema, quién lee, formato, inventario, referencias y restricciones) y el resultado que entrega la mesa
**Consumidor:** quien pide una lámina o un póster de un conjunto y quien lo recibe y arma la mesa que lo diseña
**Condicion-de-carga:** cuando alguien pide una lámina, un póster o una pizarra de un conjunto y hay que convertir el pedido en la carta de la mesa: §2 para los parámetros, §5 para el pedido completo
**Hereda-de:** —
**Sustituye:** —
**Compatible-con:** Rule-Forma-De-Conocimiento.md 1.3
**Versión:** 1.0
**Estado:** Vigente
**Fecha:** 2026-12-12

---

## 0. Propósito y alcance

Convierte un pedido corto («una lámina que reúna todos los temas») en el pedido completo que necesita la mesa
de `Laminas-Poster-Con-Metafora` §2, para que el diseñador que esa pieza arma trabaje igual en cada pedido. No
repite el oficio: lo carga. Queda afuera cómo se diseña, que vive en `Laminas-Poster-Con-Metafora`.

No se omite ninguna sección.

## 1. Identidad del artefacto

Un procedimiento invocable: una tabla de parámetros y un resultado declarado. La fórmula con que un harness lo
invoca no es parte de la pieza.

## 2. Estructura: los parámetros

| Parámetro | Descripción | Obligatorio | Por omisión |
| --- | --- | --- | --- |
| `tema` | Qué conjunto se representa (temas, piezas, un proceso) | sí | — |
| `quien_lee` | Quién va a leer la lámina: su oficio y lo que conoce de memoria. De acá sale la metáfora rectora | sí | — |
| `inventario` | Todo lo que la lámina representa, con nombres literales, cuentas y tipos de pieza; una lista o un archivo | sí | — |
| `formato` | Póster, pizarra o proyección | no | Lo propone cada concepto y lo fija el jurado (`Laminas-Poster-Con-Metafora` §3.5) |
| `referencias` | Imágenes o documentos que trae quien pide; uno de ellos da el tercer ángulo | no | Ninguna: el tercer ángulo sale de la forma propia del contenido |
| `restricciones` | Dónde se publica (público o privado), términos privados (fuera del archivo), tipografía, herramientas disponibles, tope de tiempo del render | no | Publicación pública; nada privado; dibujo por código con la biblioteca estándar; sin imágenes externas |
| `criterios_extra` | Criterios que se suman al jurado, cada uno con qué mide, un ejemplo de 5 y de 2 y qué concepto malo lo pasa | no | Los ocho de `Laminas-Poster-Con-Metafora` §2.4 |
| `destino` | La carpeta donde la mesa escribe | sí | — |

## 3. Contrato de uso

- Un parámetro obligatorio que falta se pide a quien pide antes de despachar; un hecho que se puede buscar en la
  fuente no se pregunta.
- El `inventario` manda: lo que no está en él no se dibuja como si estuviera.
- Los `criterios_extra` se fijan antes del despacho de los conceptos.

## 4. Decisiones ya tomadas

| Decisión | Criterio |
| --- | --- |
| El pedido es una pieza aparte del oficio | Quien pide cambia los parámetros en cada pedido; el oficio, no |
| `quien_lee` es obligatorio | Sin él no hay metáfora rectora (`Laminas-Poster-Con-Metafora` §3.1) |

## 5. Esqueletos de referencia

```text
tema: <…>
quien_lee: <…>
inventario: <lista o archivo>
formato: <póster | pizarra | proyección | lo propone el concepto>
referencias: <… | ninguna>
restricciones: <…>
criterios_extra: <… | ninguno>
destino: <carpeta>
```

**Resultado declarado:** en `destino`, tres conceptos, el veredicto con la especificación, la definición, el
generador, el verificador, los PNG de impresión y de pantalla, el `LEEME` con apartamientos, la revisión y la
aplicación con su control de cambios.

## 6. Criterios de aceptación

- [ ] `[obligatorio]` `[enumerable]` El pedido trae `tema`, `quien_lee`, `inventario` y `destino`.
- [ ] `[obligatorio]` `[enumerable]` La carta que sale del pedido carga `Laminas-Poster-Con-Metafora` por su alias.
- [ ] `[obligatorio]` `[enumerable]` El resultado trae cada archivo del resultado declarado de §5.

## 7. Anti-patrones

| Anti-patrón | Por qué |
| --- | --- |
| Despachar sin `quien_lee` | La metáfora sale del tema y no del lector |
| Un inventario resumido de memoria | La lámina afirma lo que la fuente no dice |

## 8. Conformidad

Esta pieza es consultiva: se adopta declarando conformidad con su §6, en la versión 1.0, y se aplica a su
`Consumidor`. La precedencia frente a un framework la declara su perfil.

## 9. Trazabilidad

| | |
| --- | --- |
| **Índice** | `Index-Knowledge.md`, en la carpeta de conocimientos de la base |
| **Hermanos** | `Laminas-Poster-Con-Metafora` |
| **Consumidor** | El de la cabecera |
| **Artefacto de referencia** | Ninguno |
| **Origen** | `generalizado de un destino privado` · El pedido de un póster de un conjunto de guías de estudio, con los parámetros que la mesa que lo diseñó necesitó juntar antes de despachar |

**Dependencias:**

| Alias | Secciones | Uso |
| --- | --- | --- |
| `Laminas-Poster-Con-Metafora` | §2, §2.4, §3.1 y §3.5 | obligatoria |

## 10. Control de cambios

| Versión | Fecha | Cambios |
| --- | --- | --- |
| 1.0 | 2026-12-12 | Borrador inicial, fuera del aporte de `Laminas-Poster-Con-Metafora`. |
