# LG-01E 1.3 · Guía 1: Mapeos de EF Core (póster)

## Índice

1. [Qué es](#qué-es)
2. [Archivos](#archivos)
3. [Cómo se genera](#cómo-se-genera)
4. [Verificación](#verificación)
5. [Control de cambios](#control-de-cambios)

## Qué es

Es el póster «Mapeos de EF Core», la tabla del anexo de mapeos de la guía 1 dibujada para buscar: cada fila con su línea de configuración, lo que queda en la base y su tema dueño. Un pórtico de autopista con cuatro paneles, uno por lo que se necesita (que la base rechace un repetido, que rechace una referencia a algo que no existe, guardar un tipo de C# con otra forma, ocultar filas sin borrarlas), un carril por panel y un poste por fila; las filas 1 y 3 cuelgan del panel blanco «por el caso», la 13 va aparte porque no es un mapeo, y las 14 y 15, «leer lo que calcula la base, con una función», entran en el tramo en obra con su caso y su dueño. Arriba a la derecha, el tablero lleva por caso o por ejemplo vial al carril de cada fila. Sirve para buscar, no para enseñar: cada fila remite a su dueño, como el anexo.

Es una lámina de extensión de la guía 1, al lado de la LG-01 (la pizarra), como la LG-05E y la LG-06E.

Formato: A2 apaisado, 7016 × 4961 px a 300 ppp, margen 60, fondo `#FBFAF6`. Letra mínima 46 px (11 pt × 300 / 72 = 45,8); en el PNG de pantalla son unos 16 px: se lee con zoom. Código a 64 px (62 en tres postes). DejaVu Sans, Condensed y Mono.

## Archivos

| Archivo | Qué es |
| --- | --- |
| `LG-01E.def.json` | La definición, fuente única: lienzo, niveles, paleta, zonas, pórtico, carriles, los casos (configuración, base, sello y notas), fichas, tramo en obra, leyenda y rótulo. La procedencia va sólo en las claves `fuentes` |
| `Generadores/lg01e.py` | El generador: lee la definición y escribe el SVG con la biblioteca estándar. En el repositorio de las guías está en `tools/laminas/LG-01E/` |
| `Generadores/verificar_lg01e.py` | El verificador (32 controles); importa el generador: lo que se dibuja es lo que se verifica |
| `LG-01E.svg` | El dibujo. Nunca se edita a mano |
| `LG-01E.png` · `LG-01E-pantalla.png` | Impresión, 7016 × 4961; pantalla, 2400 × 1697 |
| `recortes/` | Recortes del PNG de impresión, para mirar de cerca: la grilla de 3 × 3 (`comp-*`) y las zonas que cambiaron en cada versión |

## Cómo se genera

Toda corrección va en la definición. Desde la carpeta de la lámina:

```bash
python3 Generadores/lg01e.py                       # escribe LG-01E.svg
timeout 60 inkscape LG-01E.svg --export-type=png --export-filename=LG-01E-pantalla.png --export-width=2400
timeout 90 inkscape LG-01E.svg --export-type=png --export-filename=LG-01E.png --export-width=7016
LG01E_PRIVADOS=<términos separados por comas> python3 Generadores/verificar_lg01e.py \
    --inventario <tabla de los 13 casos> --anexo <anexo publicado> --png LG-01E.png
```

El `--anexo` es `Guias/01-Arquitectura-NET-Clean/Anexo-Mapeos-EF-Core.md`, tal como se publica. Los anchos de carácter salen de la tabla `hmtx` de DejaVu (la misma de la LG-06E), con un margen del 3 %.

## Verificación

`verificar_lg01e.py` da **VERDE · 32 controles** con `--inventario`, `--anexo` y `--png`. Los controles, en su docstring:
1. inventario: 13 casos, con caso, ejemplo vial, configuración, base y dueño literales contra la tabla;
2. código: cada renglón entero, de 60 a 66 px, subcadena de su celda;
3. las «Lxxx» de la tabla, presentes en su poste;
4. necesidades: cuatro paneles literales; cada poste en el carril de su necesidad; la letra de cada celda del tablero;
5. 23505 sólo en las filas 2, 8 y 9, y 23503 sólo en la 5 y la 6;
6. la 13 fuera de todo carril, y el filtro de la 12 fuera de la base;
7. cada caso nombra su dueño;
8. a 13. texto dentro de su caja y del lienzo; zonas; sin superposiciones; letra mínima; ningún texto cruzado por una línea; contraste de 4,5:1 o más;
14. nada privado: los términos de `LG01E_PRIVADOS` en el SVG, la definición y el generador; con la lista vacía, rojo;
15. lo publicable: definición sin `fuentes` y generador sin palabras de trabajo interno, rutas ni máquinas;
16. y 17. toda figura en la leyenda; cuentas, rótulo con versión y fecha, y marcas;
18. el tramo en obra, vacío salvo lo declarado;
19. los textos del marco, las notas y la leyenda, literales contra el anexo (los «[…]» marcan cortes);
20. y 21. anchos medidos; pares de color con su segundo canal, y los colores medidos en el PNG;
22. a 30. marcas del tablero; condiciones de las notas; código sin puntuación de la prosa; muestras de la leyenda distintas; ningún nombre interno dibujado; espacios con la prosa; la placa sólo con la configuración; columnas y un solo título en la leyenda;
31. y 32. filas del anexo = casos dibujados + filas en obra, y cada «(Lnn)» resuelta contra la línea nn del anexo.

**Con la lista vacía:** `ROJO: 1 controles en rojo (14)`. **El 19, contra el anexo anterior** (la frase de «Configuración» sin cambiar): rojo en la leyenda de la placa; contra el anexo nuevo, verde.

## Control de cambios

| Versión | Fecha | Qué |
| --- | --- | --- |
| 1.0 | 2026-12-17 | Primera versión: los 13 casos del anexo en el pórtico de cuatro paneles |
| 1.1 | 2026-12-17 | Revisión aplicada: marcas del tablero, notas con su condición, placas sólo con la configuración y la leyenda completa; controles 22 a 29 |
| 1.2 | 2026-12-17 | La leyenda lleva un solo título, «Cómo leer este póster» (control 30) |
| 1.3 | 2026-12-17 | El tramo en obra con las filas 14 y 15 (panel E), el mojón con las 17 pruebas y las citas de línea del anexo al día (controles 31 y 32) |
| 1.3 | 2026-12-18 | Sin estado de trabajo en la definición; la leyenda de la placa sigue la frase nueva del anexo: la configuración esencial de cada fila y el código completo en EJ-N2.15 |
