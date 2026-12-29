# G1-EF · Plan de las fases 1827, 1828, 1830 y 1829

Mié 2026-12-16; sale de `Diseno.md`, versión 2. `BR/` es `Bitacoras-Redaccion/Guias/` y `RG/`, el repositorio de las guías. Estimados en miles de tokens: cargadas en 440, 165, 165 y 125 (895); se proponen **495, 185, 165 y 135 (980)**. Cada uno es la suma de los topes por agente, calculados sobre lo que ese agente lee y escribe, más el hilo de la presidencia. Van en serie y no se superponen con la ronda de la guía 7. Todo contenedor, con turno, en i9dev y con etiqueta fija. Sin claves.

## 1827 · Los ejemplos y los temas: 495
- **Hace:** EJ-N2.19 nuevo (8 pasos, dos fallas provocadas); las filas 14 y 15 de EJ-N2.15; las siete variantes nuevas de EJ-N2.17; T-N2.7.6, T-N2.8.4 y T-N2.8.5; sus filas en el temario, la ruta (L472, L476) y el anexo.
- **Lee:** `Diseno.md` §2 a §5, `Fuentes.md`; `BR/01-Arquitectura-NET-Clean/` (U-N2.7, U-N2.8 y U-N2.9, por extractos: suman 263 mil caracteres); en `RG/`, EJ-N2.15, EJ-N2.16 y EJ-N2.17.
- **Escribe:** en `RG/Ejemplos/01-Clean/`, los tres ejemplos; en `BR/01-Arquitectura-NET-Clean/`, `U-N2.7.md`, `U-N2.8.md` y `Anexo-Mapeos.md`; el temario.
- **Agentes (7), en este orden:**
  1. En paralelo, el constructor de las estrategias (EJ-N2.19 y los cuatro archivos compartidos; **100**) y el de las filas 14 y 15 (**60**).
  2. El constructor del SQL propio (EJ-N2.17; **80**), después del de las filas: usa la configuración que la fila 14 midió.
  3. El redactor de T-N2.7.6 (**55**) y el de T-N2.8.4 y T-N2.8.5 (**75**), cada uno con el `SALIDA.md` de su ejemplo ya capturado.
  4. El integrador (**50**): temario (408 mil caracteres, por extractos), anexo y unidades.
  5. El revisor de anclaje (**50**): cada afirmación de los tres temas, contra un `SALIDA.md` o contra `Fuentes.md`.
  Hilo: **25**.
- **Motivo:** 440 más 55. La refutación sumó un constructor (las filas en EJ-N2.15, regla del temario), la función y el procedimiento en EJ-N2.19 y la orden del *scaffold* dentro de T-N2.8.4. Referencia: dos temas con un ejemplo nuevo costaron 429 en la guía 6; aquí son tres temas, un ejemplo nuevo y dos ampliados, sin un conector por probar pero con siete puntos SIN VERIFICAR que sólo cierra la corrida. Los constructores van por encima del piso de 35 porque compilan y corren en bucle.
- **Cómputo:** `mcr.microsoft.com/dotnet/sdk:10.0.403` (dos a la vez, 2 CPU y 4 GB cada uno) y `postgis/postgis:18-3.7`. **Servicio encendido:** tres bases, una por ejemplo, sin puertos y con `--tmpfs` (1,5 CPU y 3 GB en total), unas 5 h; se paran al cerrar. Red: NuGet, sin paquetes nuevos. Estimado, no medido. Sin `args.turno`, no corre.
- **Depende de:** la 1826 cerrada y el aviso de la regla 9 vencido (`Para-La-Presidencia.md`); la 1846, por la rama `construccion/2.2`.

## 1828 · La cohesión y el armado: 185
- **Hace:** `Diseno.md` §6; la LG-01 en su versión siguiente (`args.lg01`); arma la parte 2 con `armar.py` y corre V1 a V9.
- **Lee:** `Diseno.md` §6 y §8, lo que dejó la 1827, `BR/01-Arquitectura-NET-Clean/Trazado.md` y `OUTPUTs/Laminas/` (la LG-01 vigente).
- **Escribe:** en `BR/`, las aperturas de U-N2.3, U-N2.7 y U-N2.8, T-N2.8.2, las remisiones de U-N2.1 y U-N2.9, el trazado (§2, §3 y §5) y `Visibilidad-Fuentes.md`; en `RG/`, la guía armada, el glosario (once entradas), CON-9 y CON-10, la LG-01 y `CHANGELOG.md`. Los traces no se editan y el catálogo de ejemplos no gana filas (D65, D66).
- **Agentes (3), en este orden:** el aplicador de la cohesión (**55**); después, en paralelo, el de la LG-01 (**70**) y el armador con los verificadores (**40**). Hilo: **20**.
- **Motivo:** 165 más 20. El aplicador toca cinco unidades, tres secciones del trazado y el glosario. El de la LG-01 sube de 60 a 70 por la regla de D64 (una extensión de lámina, unos 80; aquí cambian dos pasos y el rótulo).
- **Cómputo:** Python e Inkscape, ya instalados; CPU liviana; sin contenedores ni servicio.
- **Depende de:** la 1827 con los tres temas en HECHO. Al cerrar, la presidencia hace el commit que será `args.rev`.

## 1830 · El póster LG-01E 1.1: 165
- **Hace:** suma al póster las filas 14 y 15 (`Diseno.md` §7), sin mover lo aprobado en la 1.0; la fila 16, sólo si quedó compilada en EJ-N2.15.
- **Lee:** de `RG/` en `args.rev`, con `git show` y `git archive`: T-N2.7.6, el anexo y EJ-N2.15; `BR/Cohesion/G1-MAP/Poster/` (el LEEME de la última versión).
- **Escribe:** `BR/Cohesion/G1-MAP/Poster/`, con la 1.0 guardada aparte.
- **Agentes (3), en este orden:** el inventario cotejado con el tema escrito (**25**), el compositor de la extensión (**80**) y el revisor Fable (**40**). Hilo: **20**.
- **Motivo:** el de D64 (extensión, unos 80). No cambia.
- **Cómputo:** Python e Inkscape; sin servicio.
- **Depende de:** la 1828 (`args.rev`; sin él, BLOQUEO) y la 1825, que deja la 1.0: hoy `G1-MAP/Poster/` no existe. Frena si falta T-N2.7.6.

## 1829 · La revisión independiente: 135
- **Hace:** dos revisores que no escribieron. Uno, los tres temas y la cohesión contra las fuentes, reabriendo las páginas. El otro corre los tres ejemplos desde `git archive`, repite las fallas provocadas y coteja el póster con el inventario.
- **Lee:** `RG/` en `args.rev`, `Diseno.md` y `Fuentes.md`. **Escribe:** `BR/Cohesion/G1-EF/Revision-Texto.md` y `Revision-Ejemplos-Poster.md`.
- **Agentes (2), en paralelo:** el del texto (**50**) y el de los ejemplos y el póster (**70**). Hilo: **15**.
- **Motivo:** 125 más 10: son tres ejemplos para correr, no uno. La de la guía 6 costó 104 con un ejemplo. No incluye aplicar: un P0 o un P1 se carga aparte.
- **Cómputo:** las dos imágenes de la 1827; un SDK (2 CPU, 4 GB) y las tres bases (1,5 CPU, 3 GB), 1 h de servicio; con turno.
- **Depende de:** la 1830 (o de la 1828, si el póster se revisa aparte).
