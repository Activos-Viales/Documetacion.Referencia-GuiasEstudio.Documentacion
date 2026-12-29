Método: aplicación de la revisión (carta 014, §3.3)
Fecha-hora: 2026-12-08T20:10-03:00
Quién: aplicador de LG-MAP

# Aplicación de la revisión de LG-MAP (1.0 → 1.1)

| H | Nivel | Decisión | Qué se hizo y por qué |
| --- | --- | --- | --- |
| H1 | P1 | Aplicado, con un cambio | Se quitó «E3» del subtítulo y de las rutas. La guía 5 se rechaza: no toma N9 (G5 L294: «ninguna unidad de N8 tiene E3 ni pide N9»). Subtítulo: «la guía 3 toma U-N9.1 y U-N9.2; la 7, U-N9.5» (Trazado L157). Rutas: «RL-1 y RL-2 · …», sin la guía. RL-2 no pasa por la 3 (`ART` L429). La contradicción L66–L157 queda en el `LEEME.md` para la coordinación |
| H2 | P1 | Aplicado | Z2 tiene borde lleno y el 12 es su cabecera. El 14 va debajo de la fila 9, en su banda, como en el boceto. Para hacerle lugar, las filas van más juntas: el hueco pasó de 56 a 36. Cambió A2 |
| H3 | P2 | Aplicado | Se tomó el dibujo de LG-01: Panel, WebAPI e Infrastructure en columnas, en ese orden y con sus tonos (`capa3` para Infrastructure), sobre una franja «núcleo». QGIS va en la banquina derecha. No se copiaron las flechas «depende de»: pedirían su propia muestra en la leyenda. A5 se corrigió |
| H4 | P2 | Aplicado | La leyenda y el subtítulo de Z1 dicen «→ la pregunta deja su artefacto · ↓ la respuesta abre la pregunta siguiente». El subtítulo usa la condensada y abrevia para entrar en un renglón |
| H5 | P2 | Aplicado | Los mojones se cambiaron por carteles rectangulares «km», en el mapa y en la leyenda. La forma redondeada queda sólo para los incrementos de LC-00 |
| H6 | P3 | Aplicado | La guía de «geometría» termina en `VG`, un ancla invisible en la mitad del segmento V3–V4, y ya no en un vértice |
| H7 | P3 | Aplicado en parte | Se sumaron RL y PPS con el texto de LC-00. «E» ya no hace falta, porque tras H1 no queda ningún escenario en la hoja |
| H8 | P3 | Aplicado con otro texto | «KML y KMZ formato estándar para intercambiar geometrías; Google Earth exporta KMZ», según `ART` T-N9.2.4, §5.8.2 y T-N9.3.5. «OGC» no se usa porque pediría otra sigla sin explicar |
| H9 | P3 | Aplicado | ⑤ va junto a «El KMZ de Google Earth entra por QGIS» y ⑦ junto a «QGIS: conexión directa a PostGIS». Quedan en orden: primero ⑤ y después ⑦ |

## Cómo se hizo

- **Los cambios van en `LG-MAP.def.json`, y el generador no se tocó.** Los carteles «km» son del tipo `placa`, la franja del núcleo es del tipo `barra` y `VG` es del tipo `ancla`.
- **Zonas:** Z2 = 3070,480–4841,1690; Z3 = 3070,1720–4841,2490; Z4 = 3070,2520–4841,3388. Las piezas del mapa suben 200 px porque la placa del 12 salió de adentro.
- **Verificador:**
  - el inventario pasa de 35 a 38 entradas, con `VG`, `NUC` y `Z1-SUB`, los carteles, la leyenda y las siglas;
  - hay dos controles nuevos: ningún texto dice «E3», y la guía de «geometría» no termina en un vértice;
  - prueba aislada: corridos contra la 1.0 (copia en un directorio temporal), los dos controles fallan, con Z0-SUB, Z0R y G-G. La 1.0 da rojo, con 15 fallas.
- **Render (regla 5):** pantalla en 0,67 s e impresión en 1,39 s.
- **Recortes:** en `recortes-aplicacion/` (`apl-mapa`, `apl-stack`, `apl-leyenda` y `apl-fila9-14`).

## Resultado

`verificar_lgmap.py`: **verde** en los 12 controles, con `LGMAP_PRIVADOS` cargada. Son 154 formas, 126 renglones y 23 trazos. Con Read se miraron el PNG de pantalla y los recortes del mapa y del stack: se leen bien. Se agregó la 1.1 al control de cambios del `LEEME.md`.

## Para la presidencia

- `Revision.md` (en «Sin hallazgo», bajo «Privado») nombra un servicio privado y un nombre del organismo. Si la carpeta va a un repositorio público, hay que sacarlos. El aplicador no edita la revisión.
- Queda para la coordinación: el Trazado L66 contradice su L157. Además, hay que fijar en qué paso leen el complemento RL-1 y RL-2.
