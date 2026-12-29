# HC-01E 1.1 · Guía 1: Lo que se mapea fuera de las tablas (hoja compañera de la LG-01E)

## Índice

1. [Qué es](#qué-es)
2. [Archivos](#archivos)
3. [Fuentes del contenido](#fuentes-del-contenido)
4. [Zonas](#zonas)
5. [Cómo leerla](#cómo-leerla)
6. [Cómo se genera](#cómo-se-genera)
7. [Verificación](#verificación)
8. [Control de cambios](#control-de-cambios)

## Qué es

Es la extensión en A3 del póster LG-01E «Mapeos de EF Core» (guía 1). El póster tiene las filas 14 y 15 del anexo
de mapeos sólo en su forma mínima (las cabezas, en el tramo en obra), porque sus postes completos no entran en el
A2: piden de 1684 a 2241 px y el lugar reservado mide 1852 × 657. Esta hoja los lleva completos, con el mismo
estilo: el pórtico con el panel E «leer lo que calcula la base, con una función», un carril y los dos postes lado
a lado. Cada poste apila escudo con el número, caso, ejemplo vial y dueño (→ T-N2.7.6, «SQL propio desde EF
Core»); la placa gris con la configuración literal; la calzada; el corte del terreno con lo que queda en la base;
y una tarjeta con la consulta que usa la fila y el SQL que sale, tal como corrió en EJ-N2.15. La línea bajo el
título la ata al póster: «Celdas 14 y 15 de la LG-01E». En la LG-01E 1.4, esas celdas llevan «E → HC-01E».

Formato: A3 apaisado, 4961 × 3508 px a 300 ppp, margen 60, fondo `#FBFAF6`. Los niveles, la paleta y las familias
son los de la LG-01E (letra mínima 46 px = 11 pt a 300 ppp; código de 60 a 64; DejaVu Sans, Condensed y Mono).

## Archivos

| Archivo | Qué es |
| --- | --- |
| `HC-01E.def.json` | La definición: lienzo, niveles, paleta, cabecera, pórtico, los dos casos (configuración en piezas, base, consulta y SQL), leyenda y rótulo. La procedencia, sólo en las claves `fuentes` |
| `Generadores/hc01e.py` | El generador: importa `lg01e.py` (tabla de anchos, primitivas, poste y SVG) y suma el pórtico de un panel, la tarjeta de la consulta, la leyenda y el rótulo. Busca `lg01e.py` en `../LG-01E/Generadores/` o `../LG-01E/` |
| `Generadores/verificar_hc01e.py` | El verificador (21 controles: 17 de la 1.0 y 4 de la 1.1), con `--plantar`. No se publica |
| `HC-01E.svg` | El dibujo. Nunca se edita a mano |
| `HC-01E.png` · `HC-01E-pantalla.png` | Impresión, 4961 × 3508; pantalla, 2400 × 1697 |
| `recortes/comp-*.png` | Cuatro recortes de 2481 × 1754 del PNG de impresión (grilla 2 × 2) |

## Fuentes del contenido

- **Inventario literal:** `../Inventario-1.2.md` §1 y `../Inventario-1.2.casos.json` (manda lo que corrió). La pieza
  «y la lectura con» lleva su coma delante («, y la lectura con»): el texto unido es el mismo del anexo y la coma
  se dibuja (el control 1 la encontró faltante).
- **Anexo** (`Anexo-Mapeos-EF-Core.md`, `origin/main` `6b9b028`): filas 14 y 15 (L38, L39), la viga y el panel E
  (L10), la leyenda (L6, L11, L12).
- **EJ-N2.15** `SALIDA.md` (`origin/main`): la consulta (L2002, L2072) y el SQL (L2004-L2008, L2073-L2075).
  Cotejado con EJ-N2.17 (`ContrasteDbContext.cs` L58-L62; `SALIDA.md` F-1 y F-2, L341-L356) y con T-N2.7.6.
- Lo adaptado lleva «(ad.)». Los nombres son ILUSTRATIVOS (rótulo).

## Zonas

| Zona | x · y | Qué lleva |
| --- | --- | --- |
| Título | 60-4901 · 60-363 | suprarrótulo, título, la línea que ata con la LG-01E |
| Pórtico | 60-4901 · 393-642 | viga y panel E (letra 110, necesidad T1, «filas 14 y 15») |
| Carril E | 60-4901 · 672-2457 | poste 14 (76-2460, alto 1737) y poste 15 (2500-4885, alto 1274), de 2384 de ancho |
| Leyenda | 60-4901 · 2507-2973 | «Cómo leer esta hoja», tres columnas |
| Pie | 60-4901 · 3298-3448 | rótulo |

## Cómo leerla

Se entra desde la LG-01E por la celda 14 o 15 del tablero («E → HC-01E»), o por el panel E. En la hoja, el poste
de la izquierda es la entidad sin clave (lo que la migración no tiene que crear: `ExcludeFromMigrations`; y la
lectura con `FromSql`); el de la derecha, la función escalar mapeada con `HasDbFunction`, que sólo vale dentro de
una consulta. Bajo el corte, la consulta que la usa y el SQL que EF Core escribe.

## Cómo se genera

```bash
cd G1-MAP/Poster/HC-01E
python3 Generadores/hc01e.py                       # escribe HC-01E.svg
timeout 60 taskset -c 23 inkscape HC-01E.svg --export-type=png --export-filename=HC-01E-pantalla.png --export-width=2400
timeout 120 taskset -c 23 inkscape HC-01E.svg --export-type=png --export-filename=HC-01E.png --export-width=4961
git -C <clon de las guías> show origin/main:Guias/01-Arquitectura-NET-Clean/Anexo-Mapeos-EF-Core.md > /ruta/temporal/anexo.md
git -C <clon de las guías> show origin/main:Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/SALIDA.md > /ruta/temporal/salida.md
git -C <clon de las guías> show origin/main:Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md > /ruta/temporal/p2.md
# y Filas/Fila14EntidadSinClave.cs y Filas/Fila15FuncionMapeada.cs de EJ-N2.15, de origin/main, en /ruta/temporal/Filas/
HC01E_PRIVADOS=<lista en memoria> python3 Generadores/verificar_hc01e.py --anexo /ruta/temporal/anexo.md \
    --salida /ruta/temporal/salida.md --filas /ruta/temporal/Filas --p2 /ruta/temporal/p2.md \
    --png HC-01E.png      # y con --plantar
```

Método de `armado/laminas/render.sh` (un núcleo, tope de tiempo). Medido: pantalla 0,7 s, impresión 1,1 s.

## Verificación

**1.1: VERDE · 21 controles**, contraste mínimo 5,95; `--plantar`, 21 de 21 en rojo; lista vacía, rojo en el 12. Los 4 sumados (18 código del ejemplo contra el `.cs`, 19 renglón que empieza con puntuación, 20 sangría del SQL, 21 dónde seguir) dieron rojo contra la definición 1.0 (`version-1.0/`). En la 1.0: **VERDE · 17 controles**, contraste mínimo 5,95. Controles: inventario; anexo; código; consulta y SQL contra
`SALIDA.md`; dueño; la línea que ata y la remisión de la LG-01E; posiciones; texto en su caja; superposición;
tamaño; contraste; privado; lo publicable; leyenda; rótulo; anchos; formato (detalle en el docstring).

**Rojo:** `--plantar` planta una falla por control en una copia en memoria: **17 de 17 en rojo**. **Lista vacía:**
`ROJO: 1 controles en rojo (12)`. La primera corrida dio tres rojos reales, corregidos en la definición o en el
generador: la coma de «, y la lectura con» no se dibujaba (1); el título tocaba la línea que ata (9); la viga sin
muestra (14: lleva su propio rótulo, como en la LG-01E).

## Control de cambios

| Versión | Fecha | Qué |
| --- | --- | --- |
| 1.0 | 2026-12-21 | Primera versión: título, pórtico con el panel E, los postes 14 y 15 completos con la consulta y el SQL de EJ-N2.15, leyenda y rótulo; 17 controles con su rojo plantado. Estado «en revisión» (no se dibuja) |
| 1.1 | 2026-12-21 | Aplicación de la revisión (`../Revision-HC-01E.md`, `../Aplicacion-HC-01E.md`): la consulta de cada tarjeta es la del `.cs` que corrió, con archivo y líneas (la 15 con `.OrderBy(t => t.Codigo)`, la 14 con `1m`); la tarjeta 15 suma el método mapeado (L30) y lo que va dentro de `HasDbFunction(…)` (L39-L40); «y la lectura con» sin la coma inicial (la coma queda en la unión, como en el inventario); el `SELECT` interior con su sangría; la leyenda con la segunda oración de L11, el nombre de T-N2.7.6 y qué son (L6) y (L10). Controles 18 a 21. La 1.0, entera en `version-1.0/` |
