# HC-01E · Guía 1 · Lo que se mapea fuera de las tablas (hoja compañera de la LG-01E)

## Qué es

Es la hoja compañera del póster «Mapeos de EF Core»: las filas 14 y 15 (la entidad sin clave y la función mapeada), que el póster deja en el tramo en obra, con sus postes completos. Para cada una muestra la configuración, lo que queda en la base, la consulta que la usa y el SQL que sale, todo de EJ-N2.15, y su tema dueño, T-N2.7.6.

## Archivos y cómo se genera

`HC-01E.def.json` → `Generadores/hc01e.py` → `HC-01E.svg`; los PNG, con `render.sh` del armado (pantalla 2400, impresión 4961). El generador usa el compositor de la LG-01E (`Generadores/lg01e.py`, copia) y el verificador `Generadores/verificar_hc01e.py` usa el de la LG-01E (`verificar_lg01e.py`, copia). Se verifica con `verificar_todas.py` del armado, que le pasa el anexo, el inventario, la definición de la LG-01E, `SALIDA.md`, la carpeta `Filas/` y la parte 2.

## Control de cambios

| Versión | Fecha | Qué |
| --- | --- | --- |
| 1.1 | 2026-12-21 | Instalada en la guía 1 junto a la LG-01E 1.5: la copia de la hoja de su carpeta de trabajo (SVG idéntico al regenerarla aquí); 21 controles en verde con la lista y rojo con la lista vacía |
