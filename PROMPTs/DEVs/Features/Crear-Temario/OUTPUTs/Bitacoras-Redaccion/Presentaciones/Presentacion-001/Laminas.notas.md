# Láminas de la Presentación 001: notas del constructor (fase 1248)

Constructor de láminas, carta 033 §2.2. Las anclas quedan acá y no van a `RGP/Laminas/`. Pizarras de origen: `CT/OUTPUTs/Laminas/*/` (versiones del 8/12 y LG-05E 1.2 del 9/12), sin tocar. No hay commit en `RG`.

## Qué quedó

En `RGP/Laminas/` hay 32 PNG de 1920 × 1080, el `LEEME.md` con el orden y `Generadores/`:
- `nuevas.py`: el compositor;
- `recortes.py`;
- `verificar.py`;
- `medir.py`;
- `comun.py`.

Las fuentes están en `fuentes/`.

**28 recortes:** 15 de LC-00 (una vista entera) y 13 de las LG. De cada LG hay uno: el primer paso. De LG-03 hay dos (el primer paso y «Cómo leer»), y de LG-05E también dos (especificar y el árbol). El Plan §1 pide «un recorte de cada pizarra».

**4 láminas nuevas** (la portada es de más; el Plan §1 la pone en la agenda):
- `LP-rutas`: RL-1 a RL-6 de `ART:L429-L434`; la ruta RL-4 por tramos de `ART:L450-L457`, condensada.
- `LP-proyecto`: `Resumen-Proyecto.md` §2.1 (compromiso), §3 (encuentros 16, 32, 51 y 60 h; `PC:L380-L389`), §4 (definición de terminado, `PA:L239`) y §5 (porciones, `PC:L275-L277`).
- `LP-dos-planes`: `Resumen-Material.md` §3 (`ART:L238-L250`; `MR:L188-L192`). Las filas «En Jira» y «Sprints» quedan `pendiente` para el comparador de la 1249.

## Investigación (R1, R3)

Hubo 2 búsquedas y se abrieron 3 páginas:
- AVIXA, *learn-more-about-display-size* (oficial): el factor 200 de BDM y la definición de %EH, con cita en el LEEME.
- AVIXA, `/discas/bdm`: no trae la fórmula.
- thewestwas.one/discas (no oficial): la fórmula y los valores típicos, también con cita en el LEEME.

La fórmula, FVD = IH × 2 × %EH, coincide con el factor oficial: la x subtiende 1/200 de la distancia. Los valores típicos (3 % para diapositivas y 2 % para planillas) tienen una sola fuente, que no es oficial: **[SIN VERIFICAR como norma]**. La compuerta del 2 % es una decisión propia, declarada con lo que implica: 4 × el alto de la imagen.

## Medición (R4)

- La x de DejaVu Sans mide 0,55 em en un render de Inkscape 1.4: 55 px con cuerpo 100 y 22 px con cuerpo 40.
- El %EH mínimo por lámina va de 2,01 a 3,88 % en los recortes, y es de 2,04 % en las nuevas.
- Prueba negativa del verificador: se sembró un encimado, un cuerpo de 30, «i9dev» en un texto y una zona que corta texto. Detectó las cuatro fallas (8 avisos) y salió con 1.

## Decisiones

- **R2: ¿qué lámina mala pasaría la compuerta?** Una con letra grande pero cortada o encimada. Por eso el verificador también mira los cortes y los encimados con las cajas reales de Inkscape, y no sólo el cuerpo de la letra.
- **Por qué recortes chicos.** Las pizarras usan letra de 22 px, así que un recorte legible abarca unos 1.070 px de ancho. Por eso cada pieza sale de su ciudad en LC-00, que tiene letra de 46 px, y de las LG sólo se toma un paso.
- **Las cabeceras de las LG no entran:** sus subtítulos miden unos 2.200 px.
- **«Aislar»** pinta de blanco lo que queda fuera de la zona. El caso de estudio se parte en escalera para no separar E5 de su texto.
- **La vista entera** de LC-00 no pasa la compuerta y está declarada así. Su rótulo dice «quien pidió», y el recorte no cambia contenido.

## Pendientes y avisos

- **El ecosistema de IA local** no está en la LG-06 (lo suma la fase 1325). El bloque 1:20 usa la 30 y la 19. Cuando exista, se suma un recorte en `fuentes/recortes.def.json`.
- **El guionista trabajó en paralelo, con otros nombres** (16 de los que cita no existen). Para el aplicador, esta es la correspondencia:

  | El guion cita | Archivo |
  | --- | --- |
  | `LC-00-entera.png` | `02-LC-00-vista-entera.png` (la vista; 03 y 04 para el caso) |
  | `LC-00-red.png` | No hay un recorte legible de toda la red: mide 4.400 px. Va `02`, y las ciudades, de la 06 a la 22. |
  | `Rutas.png` | `05-Rutas-de-lectura.png` |
  | `LG-01-recorte.png` | `06` y `07` (la ciudad) y `09-LG-01-primer-paso.png` |
  | `LG-02-recorte.png` | `10` y `11-LG-02-paso-1.png` |
  | `LG-03-recorte.png` | `12`, `08-LG-03-como-leer-una-pizarra.png` y `13-LG-03-paso-1.png` |
  | `LG-04-recorte.png` | `14` y `15-LG-04-paso-1.png` |
  | `LG-05E-recorte.png` | `16`, `17-LG-05E-especificar.png` y `28-LG-05E-arbol-del-proyecto.png` |
  | `LG-06-recorte.png` | `18` y `19-LG-06-donde-vive-la-ia.png` |
  | `LG-07-recorte.png` | `20` y `21-LG-07-paso-1.png` |
  | `LG-ENT-recorte.png` | `22` y `23-LG-ENT-paso-1.png` |
  | `LG-MAP-recorte.png` | `22` y `24-LG-MAP-paso-1.png` |
  | `LC-00-metodo.png` | `26` y `27` (mapa-simple). Los dos descensos juntos no son legibles: miden 2.300 px de ancho, el %EH queda en 1,96 % y el lado SDD de LC-00 es la variante. |
  | `LG-05-recorte.png` | `29-LG-05-mapa-en-dos-niveles.png` |
  | `Proyecto.png` | `31-El-proyecto.png` |
  | `Comparacion-Planes.png` | `32-Dos-planes.png` |
- **LG-05E 1.2** puede cambiar (carta 035). En ese caso, los recortes 17 y 28 se regeneran y el verificador avisa si las zonas cortan texto.
- **Cómo se corre:**

  ```
  python3 Generadores/verificar.py --pizarras <CT>/OUTPUTs/Laminas --prohibidos <PP>/Laminas.prohibidos.json
  ```

  El resultado: ok, con 4 celdas pendientes.

  Aplicador (9/12, Revisión 1248 R2): las listas `PROHIBIDOS` y `JERGA` salieron de `verificar.py` a `PP/Laminas.prohibidos.json`. Sin `--prohibidos`, el control 5 avisa y no corre; con un archivo inexistente, falla.
