# Aplicación de la revisión de LG-03 (carta 014, §3.3)

2026-12-08 · aplicador de LG-03. Lámina 1.0 → 1.1. Se aplicaron los nueve hallazgos de `Revision.md`. No se rechazó ninguno.

| # | Nivel | Qué se hizo | Dónde |
| --- | --- | --- | --- |
| H1 | P2 | Aplicado. La placa de la Retrospective va de x 3210 a 3780: el lazo pasa por su borde derecho y la placa cuelga de él. Su pie baja a `P14-A.y1`, para que no quede hueca | def `RETRO.rect`; `recortes/apl-lazo-retro.png` |
| H2 | P2 | Aplicado. La leyenda lleva dos renglones: «flecha = la pregunta deja su artefacto» y «eje vertical = el artefacto lleva a la pregunta siguiente», con una muestra nueva, `eje` | def `LEY-3`, `LEY-3B`; `lg03.py` `d_icono` |
| H3 | P2 | Aplicado. Seis placas `disc` iguales, grises y de esquinas casi rectas, distintas de la pastilla, en dos filas de tres. Una `llave` bajo la primera fila marca «(esenciales)», y la segunda fila queda neutra. Se quitó `disc2` | def `Z2`, `tipos.disc`, `tipos.llave`; `lg03.py` `d_llave`; `recortes/apl-banda.png` |
| H4 | P2 | Aplicado. «0 h» con un tic al comienzo, y «16 h», «32 h», «51 h» y «60 h» bajo los rombos. Lo condicional queda en el LEEME, D3 | def `HITOS.etiquetas`; `lg03.py` `riel_geo`, `texto_deco`, `d_riel`; `recortes/apl-riel-fin.png` |
| H5 | P2 | Aplicado como anotación. La lámina no cambia: es un cruce abierto con LG-05 | LEEME, D10 |
| H6 | P3 | Aplicado como anotación. Las etapas quedan como pregunta abierta para quien pidió | LEEME, D1 |
| H7 | P3 | Aplicado. Sin `LG03_PRIVADOS`, el control de lo privado sale ROJO («SIN LISTA») | `verificar_lg03.py` |
| H8 | P3 | Aplicado. Control nuevo, «círculos»: la cifra tiene que entrar en la cuerda del círculo a la altura de la cifra, con 4 px de margen | `verificar_lg03.py` `cifra_en_circulo` |
| H9 | P3 | Aplicado. La banda queda en 100–660 y la leyenda, en 700–3110, con renglones en T2, siglas en T3 y 50 px entre renglones. Las disciplinas pasan a T3 regular | def `Z2`, `Z3`; LEEME, D14 |

El verificador suma tres controles de forma, que cubren los hallazgos visuales: las seis disciplinas son `disc` y la llave es `llave` (H3), el borde de la placa está sobre el lazo, con ±4 px (H1), y el riel lleva «0 h» y una hora por hito (H4). En el inventario de la leyenda entran los dos renglones nuevos.

## Verificación

- `lg03.py` → 116 formas, 99 renglones y 31 trazos. `verificar_lg03.py`, con la lista de lo privado cargada: **verde en los trece controles**. Sin la lista sale ROJO (1), que es lo esperado.
- Render con la regla 5: impresión a 4961 px en 1,27 s y pantalla a 2400 px en 0,60 s.
- Miré el PNG de pantalla entero y cuatro recortes de la impresión (`recortes/apl-*.png`): el lazo con la placa, la banda, el riel y la leyenda. Se leen bien y no hay desbordes.

## Prueba aislada (R4)

Para la prueba, la definición se modificó en memoria, sin tocar los archivos. Se corrieron 13 casos más la definición sin cambios:

- La definición sin cambios y el círculo de 78 px dieron verde.
- El círculo de 64 px (lo que se vio en la 1.0) dio rojo en círculos, y el de 56 px, en círculos y texto.
- La placa a x1 3700 dio rojo en forma y texto, el riel sin `etiquetas`, en forma, y Software como pastilla, también en forma.
- Las seis fallas de la 1.0 siguen dando rojo.
- Sin la lista de lo privado, o con `Planning` en la lista, dio rojo en lo privado.

**Medida del control de círculos:** «10» mide 59,3 px. La cuerda útil es 62,4 px en el círculo de 78, 46,3 en el de 64 y 38,1 en el de 56. El corte coincide con lo que se vio en el PNG.

## Observaciones

- `Revision.md` nombra la base de conocimientos privada (sin enlace), como término que se buscó. No es mi archivo, así que no lo toqué. Si la carpeta va a un repositorio público, hay que quitar esa mención.
- La lista de términos privados no se escribe en ningún archivo.
