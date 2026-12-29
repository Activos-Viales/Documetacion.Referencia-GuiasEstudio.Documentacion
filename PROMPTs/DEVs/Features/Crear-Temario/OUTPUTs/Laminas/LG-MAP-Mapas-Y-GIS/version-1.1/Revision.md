Método: revisión de lámina (carta 014, §3.2)
Fecha-hora: 2026-12-08T20:00-03:00
Quién: revisor de LG-MAP

# Revisión de LG-MAP 1.0

**Lo que se miró.** `LG-MAP-pantalla.png` entero; recortes de `LG-MAP.png` en `recortes-revision/` (`rev-mapa.png`, `rev-stack-leyenda.png`, `rev-rutas.png`); `verificar_lgmap.py`: 12 controles, **verde**. Se comparó con el Trazado §6, `ART` §4.3.2 y §5.8.2, `LC-00-pantalla.png` (2.1) y `LG-01-pantalla.png`.

**Estado general.** Están los 15 elementos del concepto y el texto es el exacto. La pregunta que abre se entiende en 30 segundos: el cartel verde y su respuesta son lo primero que se lee del recorrido. No hay nada privado. Todo es legible en pantalla. Fallan dos cosas: un dato que el propio trazado declara errata y una contradicción con la leyenda.

## Hallazgos

**H1 · P1 · Repite la errata de E3.** El subtítulo (def L745: «lo usan las guías 3 y 5 en el escenario del tramo (E3)») copia `ART` L365. El recuadro de rutas (L769: «RL-1 y RL-2 (escenario E3)», recorte `rev-rutas.png`) copia el Trazado L66. Pero el Trazado L157 dice: «Ni la 3 ni la 5 usan el escenario E3 (…): la fila de `ART` §4.1.1 (L365) que lo dice es errata». **Dirección:** el subtítulo, «lo usan las guías 3 y 5 (U-N9.1 y U-N9.2, el vocabulario de la geometría) y la 7 (U-N9.5)», según el Trazado L157; las rutas, «RL-1 y RL-2, en el paso de las guías 3 y 5», sin E3. Hay que anotar en el `LEEME.md` que el Trazado L66 contradice su L157, y pasarlo a la coordinación.

**H2 · P1 · El mapa parece opcional, y lo primero que se ve es una idea secundaria.** El recuadro Z2 (def L1321) tiene borde punteado. La leyenda dice que el punteado significa «opcional (U-N9.5)» (L1933). Su título es el elemento 14, con el número 9 (L1339-L1353). Así, la zona que el Trazado pide ver primero («un tramo… con dos etiquetas») se lee como un componente opcional (recorte `rev-mapa.png`). **Dirección:** poner un borde lleno; la cabecera de Z2 pasa a ser el elemento 12 («El mismo tramo, dos datos…»); el 14 se mueve junto a la fila 9 (Leaflet + OpenStreetMap) o a la fila Panel del stack, como pide el boceto (el apartamiento A2 del `LEEME.md` cambia).

**H3 · P2 · La hermana ya tiene dibujo, y no coincide.** LG-01 dibuja Panel, WebAPI e Infrastructure en tres columnas sobre el «núcleo», con Infrastructure en gris medio y el mapa en la banquina derecha: «Mapa: bundle JS con Leaflet; sigue en el complemento de Mapas». LC-00 Z5 también pone «QGIS · Leaflet con OpenStreetMap» a la derecha. LG-MAP dibuja filas, Infrastructure en beige claro (L1767) y QGIS en la banquina izquierda (`rev-stack-leyenda.png`). **Dirección:** tomar el dibujo de LG-01, con las mismas columnas, el mismo orden y los mismos tonos (el núcleo puede quedar como una franja), y poner QGIS y el mapa en la banquina derecha. En el `LEEME.md`, A5 dice «LG-01 todavía no tiene dibujo»: ya no es así, y hay que corregirlo.

**H4 · P2 · La leyenda de la flecha no describe lo que se dibuja.** L2030 y L806 dicen: «Flecha = la respuesta lleva a la pregunta siguiente». Las flechas horizontales, sin embargo, van de la pregunta a su artefacto, y las verticales, de un artefacto al siguiente: ninguna llega a la pregunta siguiente. **Dirección:** «→ la pregunta deja su artefacto · ↓ la respuesta abre la pregunta siguiente», en la leyenda y en el subtítulo de Z1.

**H5 · P2 · El mojón cambia de significado dentro de la familia.** En LC-00, «mojón = incremento» (I0 a I7). Acá el mismo glifo es «progresiva de origen y de destino» (L1990). Quien viene de LC-00 lee incrementos. **Dirección:** usar otro glifo para la progresiva, por ejemplo un cartel kilométrico rectangular, o un trazo perpendicular a la línea. La forma redondeada queda sólo para los incrementos.

**H6 · P3 · «geometría» apunta a un vértice.** La flecha de TAG-G (L1540-L1556) toca un único punto, y se puede leer que la geometría es un punto, cuando es la línea entera («una línea por tramo»). **Dirección:** apuntar a la mitad de un segmento, o abrazar la línea con una llave.

**H7 · P3 · Faltan siglas que el novato no conoce.** El recuadro de rutas (L769) usa RL, E y PPS, y las siglas (L2037) no las explican. **Dirección:** sumar «RL ruta de lectura · E escenario · PPS práctica profesional supervisada», con el texto de LC-00.

**H8 · P3 · KML y KMZ quedan definidos por quien los exporta.** «los archivos que exporta Google Earth» (L2037) no dice qué son. `ART` T-N9.2.4 dice: «Estándar OGC sobre WGS84 · no es GeoJSON». **Dirección:** «KML y KMZ formato estándar (OGC) de geometrías; Google Earth exporta KMZ». No sumar nada que no esté en `ART`.

**H9 · P3 · Los números de la banquina, invertidos y lejos de su frase.** BQ-Q7 y BQ-Q5 (L1627-L1636) muestran «⑦⑤» juntos, arriba. **Dirección:** poner ⑦ junto a «QGIS: conexión directa a PostGIS» y ⑤ junto a «El KMZ de Google Earth entra por QGIS», o al menos ordenarlos ⑤⑦.

## Sin hallazgo

- **Concepto:** las 10 preguntas y sus artefactos coinciden con el texto exacto del Trazado §6; los elementos 12, 13 y 15 están.
- **`ART`:** PostGIS frena lo que cae fuera de la provincia (T-N9.3.4); la capa publicada va sin bajas (T-N9.3.3); hay teselas propias (U-N9.5); la atribución de OpenStreetMap está a la vista (T-N9.4.6); el tramo RN99990020 está marcado como ILUSTRATIVO.
- **Privado:** no hay hosts ni MyAI, y SigmaVial no aparece.
- **Familia con LC-00:** comparte la paleta, DejaVu, el cartel verde, las pastillas negras y el rótulo. Las diferencias de forma están en H3 y H5.
