# Despacho: póster de la base de conocimientos

Fecha: 2026-12-12 · Pieza: `Laminas-Poster-Con-Metafora` 1.0 (§2.1, §2.3, §3.5, §5.2)

**Pedido:** qué es la base, sus tres capas, sus clases de pieza, cómo se carga una y cómo se le aporta. **Quién lee:** un desarrollador o un agente que adopta la base. **Inventario:** README entero y CONTRIBUTING §1 a §3. **Referencia:** ninguna.

## Roles (§2.1)

- Presidencia (este despacho): inventario, ángulos y carta; no diseña ni vota.
- Tres diseñadores de concepto, a ciegas entre sí, uno por ángulo.
- Jurado: puntúa con los 8 criterios de §2.4 fijados antes del despacho (el 4 mide la forma propia del contenido, porque no hay referencia), elige e injerta.
- Compositor: definición, generador, verificador, PNG y `LEEME`.
- Revisor, que no compuso; quien aplica, que no revisó.

## Tres ángulos (§2.3)

1. **El grafo de paquetes**: mundo de quien lee. Red horizontal: la pieza es un paquete; «Dependencias» con `obligatoria`/`consulta` son sus aristas; el copiador, una instalación con cierre transitivo; `BASE-FIJADA.md`, un lockfile con SHA-256.
2. **La biblioteca en corte**: la obra. Corte vertical de un edificio: el núcleo neutral es el cimiento, los perfiles son salas por framework y los adaptadores, ventanillas por canal; la pieza es un volumen con signatura `Alias §N`; el índice, el catálogo.
3. **La ida y vuelta**: forma propia del contenido. Secuencia: se baja del índice a la cabecera, a la §0 y a la sección nombrada; el aporte sube por el borde (rama, modo, pre-push, pull request, compuerta, mantenedor); la pieza es una estación.

Prueba de distinción: los ejes son red, corte y secuencia; el tipo principal (la pieza) es paquete, volumen o estación. Cada uno puede ganar en otro criterio: el 5 (idioma del lector), el 8 (las capas y las dos clases sin carpeta) y el 4 (los pasos de carga y de aporte).

## Formato (§3.5 y §3.1.2)

Póster apaisado: se pide el conjunto entero «de un vistazo», sin orden único. La rectora es de territorio y la carga y el aporte van como zona del «cómo». Las medidas del caso (A2, 46 px) no se trasladan: el mínimo se recalcula para el formato que fije el jurado.

## Reglas comunes (§5.2, §3.8, §1.2)

- Artística y fiel: toda relación dibujada se cita del inventario.
- Nombres, campos y comandos literales, o marcados; el objeto lleva su nombre real.
- Sin cifras inventadas: once campos, tres capas, tres modos, once verificaciones; se cuentan en la fuente y el verificador repite la cuenta.
- Nada privado: la organización del repositorio y los nombres de secretos van a una lista fuera del archivo. Con la lista vacía, el control da rojo.
- Dibujo por código; el SVG no se edita a mano; no hay imágenes de terceros.
- El render lleva un tope de tiempo; si lo pasa, se informa «BLOQUEO: render».
- Recursos de todo concepto: 2, 9, 17, 20, 22 y 23. El color nunca es el único canal; texto 4,5:1.
- Cada ángulo es un punto de partida, no una jaula. Cada rol escribe sólo sus archivos.
