# Inventario de imágenes (consulta 58, N203)

sáb 12/12/2026 20:04 · inventariador «inv» · sólo lectura · fila por archivo en `inventario-imagenes.csv` (misma carpeta).

**Alcance.** png, jpg, jpeg, bmp, gif, webp, svg y pdf de los dos repos, sin `.git`, `bin`, `obj` ni `node_modules`. DOC = `.Documentacion`, GUIAS = repo de las guías, CT = `PROMPTs/DEVs/Features/Crear-Temario`. **683 archivos, 409,5 MB.** No hay gif, webp ni pdf.

**Contexto comprobado hoy (corrige el de la consulta):**
- GUIAS está en `construccion/escritura`, **0 commits por delante de origin/main**: la rama ya se publicó por el PR #1 (`02be85b`). Árbol limpio.
- DOC está en `main` = origin/main (28/10). **Ninguna imagen versionada.** Todo `CT/` está sin seguimiento.
- Visibilidad por API (campo `private`): GUIAS público, DOC público, `.Private` **privado** (ya existe).
- Archivos que no se abrieron: `Mis-Devoluciones/` de DOC (81.865 B, sin versionar) y `CT/Establecer-Planificacion-Y-Temario.md` (8.653 B, sin versionar). No existe `CT/INPUTs/Mis-Devoluciones/`.

## 1. Totales por clase y subclase

| Clase · subclase | Repo | N | MB |
|---|---|---:|---:|
| L fuente: impresión 12 · pantalla 12 · svg 12 | DOC | 36 | 125,94 |
| L fuente-recorte | DOC | 203 | 49,67 |
| L recorte de versión anterior | DOC | 66 | 9,21 |
| L versión anterior (`version-x.y/`) | DOC | 36 | 32,25 |
| L antes del armado (`Cohesion/armado/laminas/antes/`, SVG) | DOC | 12 | 1,33 |
| L insumo (`LC-00/insumos/`) | DOC | 1 | 1,21 |
| L copia publicada: impresión 12 · pantalla 12 · svg 12 · mapa-simple 1 | GUIAS | 37 | 126,32 |
| L Presentación 001: recortes 33 · SVG fuente 4 | GUIAS | 37 | 7,80 |
| C captura de bitácora (`Preliminar/Images`) | DOC | 3 | 16,43 |
| C captura de ejemplo · de integración | GUIAS | 136 · 10 | 8,60 · 0,44 |
| E evidencia del expediente 0001 (`evidencia/local`) | DOC | 6 | 0,38 |
| I insumo del PO | DOC | 4 | 29,77 |
| O tesela de mapa (`EJ-N9.8/dist/teselas`) | GUIAS | 96 | 0,15 |

Por clase: L 428 (353,70 MB) · C 149 (25,47) · E 6 (0,38) · I 4 (29,77) · O 96 (0,15).

**Versionado:**
- GUIAS: 220 en origin/main (143,14 MB). Las 96 teselas no, por `dist/` en `EJ-N9.8-Mapa-Sin-Conexion/.gitignore:2`.
- DOC: 367 sin versionar (266,18 MB).

**Citas.** 205 de las 683 no las nombra ningún .md: 172 recortes, 30 recortes de versiones anteriores y 3 SVG de la Presentación.

## 2. Lista de lo que pasa al DOC público (para Pub-DOC)

Criterio: la imagen es una lámina y la cita **el LEEME de su lámina**. Los `Revision.md`, `Aplicacion.md`, `Ajuste-1325.md` y `Actualizacion-2-1.md` son registros de la mesa y no cuentan. La lista exacta sale del CSV filtrando las filas con `PUB:SI`.

| Grupo | N | MB | Ya públicas, idénticas, en GUIAS |
|---|---:|---:|---|
| Fuente vigente: impresión 12, pantalla 12, svg 12 | 36 | 125,94 | **36 de 36** (sha256 igual) |
| `LC-00/insumos/mapa-simple-referencia.png` | 1 | 1,21 | no |
| Recortes citados por su LEEME: `LC-00/recortes/a13-guia5.png`, `LG-01/recortes/a13-estratos-contracts.png`, `LG-03/recortes/a13-contraste-c.png` | 3 | 1,11 | no |
| Versiones anteriores citadas por el LEEME de su `version-x.y/` (condicional: caen si ese LEEME no pasa el barrido) | 36 | 32,25 | no |

**Total: 76 archivos (160,5 MB). De eso, 125,9 MB ya están públicos byte a byte en GUIAS.** Una propuesta, que decide Pub-DOC: que el LEEME enlace la copia de GUIAS en vez de duplicarla; así pasarían 40 archivos y 34,6 MB.

Lo que **no** pasa al DOC público:
- 278 láminas (59,1 MB) sin cita de un LEEME: quedan en `.Private`.
- Las 3 capturas preliminares: van a la `.Media` sin versionar.
- Las 6 evidencias del expediente: material propio, quedan en `.Private` con el expediente.
- Los insumos del PO:
  - `mapa-simple.bmp` ya está publicado como PNG idéntico;
  - las otras 3 son de terceros: en lo público se citan sólo por ruta y sha256.

## 3. Duplicados por sha256

- **39 grupos, 81 archivos, 142,49 MB repetidos.** 36 grupos cruzan los repos (142,36 MB).
- 12 grupos: fuente-impresion = copia-publicada-impresion.
- 12 grupos: fuente-svg = copia-publicada-svg.
- 9 grupos: fuente-pantalla = copia-publicada-pantalla.
- 3 grupos triples: `Preliminar/Images/LG-0{1,2,3}-pantalla.png` = fuente-pantalla = copia publicada. Esas «capturas» son la lámina vigente, no un borrador.
- Dentro de GUIAS hay 3 grupos:
  - en `PdC-5`, `M2-dibujo-capa-a-mano.png` = `M3-baja-capa-a-mano.png`;
  - `ID-3/sistema/capturas/2-con-la-baja.png` = `PdC-5/capturas/M3-baja-sistema.png`;
  - en `EJ-N13.3`, `23-sesion-bloqueada.png` = `28-login-tradicional-bloqueada.png`.
- Además, `GUIAS/02-Mapa-Conceptual/mapa-simple.png` es **idéntico píxel a píxel** a `CT/INPUTs/mapa-simple.bmp`. ImageMagick `compare -metric AE` da 0; el sha256 difiere sólo por el formato.

## 4. Las 15 más pesadas (MB)

1. 25,15 · DOC `CT/INPUTs/mapa-simple.bmp` (I).
2. y 3. 15,42 · `LG-01.png`, fuente en DOC y copia en GUIAS.
4. a 6. 10,04 · `LG-01-pantalla.png`, en DOC `Preliminar/Images` (C), en DOC fuente y en GUIAS copia.
7. y 8. 8,60 · `LG-05E.png`, DOC y GUIAS.
9. y 10. 7,22 · `LG-06.png`, DOC y GUIAS.
11. y 12. 5,89 · `LG-05.png`, DOC y GUIAS.
13. y 14. 5,55 · `LG-05E-pantalla.png`, DOC y GUIAS.
15. 5,51 · DOC `Laminas/LG-07…/LG-07.png`.

**`Guias/` en la rama** (`git ls-tree -l`):
- 71 archivos, 127,09 MB. **PNG: 22, 117,44 MB (92 %).**
- Las de impresión son 11 y pesan 71,22 MB (56 % de `Guias/`); las de pantalla, 11 y 46,22 MB.
- El `.git` local ocupa 378 MB: la historia guarda versiones anteriores de las láminas.

## 5. Lo que se vio

Se miraron las 251 de C, E y O en hojas de contacto, y las 4 de I una por una. Las láminas, por muestra de 3 por subclase (37), más el texto de los 43 SVG contra la lista V2 y un patrón de IP no local: **0 coincidencias**. El escaneo binario de las PNG dio falsos positivos del flujo comprimido; en sus bloques de texto hay 0.

- **C `Preliminar/Images` (3):** son las láminas LG-01, 02 y 03 en formato pantalla.
- **C EJ-N3.6 (4):** Scalar sobre 127.0.0.1, con el token tapado.
- **C EJ-N4.19, N4.4, N12.26, N12.I (71):** el Panel vial con `usuario@ejemplo.test`.
- **C EJ-N4.21 (2):** Leaflet y JSON con coordenadas de ejemplo.
- **C EJ-N13.3 (29):** UICascaron PoC, con nombres y usuario ficticios.
- **C EJ-N13.7 (14):** el actualizador en el emulador (hashes, horas).
- **C EJ-N13.9 (5):** sin red y con red; la dirección del receptor ya aparece tapada.
- **C Mapas EJ-N9.x (11):** líneas de QGIS y Leaflet con OSM atribuido o con fondo «ILUSTRATIVO».
- **C Integración (10):** el mapa de tramos y el panel.
- **O (96):** teselas del fondo ilustrativo, sin texto.
- **E (6, 1366×1023):** teselas de lectura de `mapa-simple.bmp`. Las cita `evidencia/007-carta-r5-metodo.md` por el patrón `tile-RC`.
- **I `mapa-1.jpg`:** Google Maps, de una página de Google for Developers (terceros).
- **I `mapa-2.jpg`:** un geoportal municipal extranjero (terceros).
- **Láminas de muestra:** páginas de texto (pantalla), pósters A3 (impresión) y cajas del conjunto y de la Presentación. Los rótulos dicen «quien pidió», sin nombres.

**Resultado:** ninguna imagen de E, C, I u O muestra una persona real, un host, una IP no local, una ruta personal, una sesión, un token ni un repo privado.

## 6. Los dos BMP

- **`CT/INPUTs/mapa-simple.bmp`:** 2732×3068 a 24 bits, 25,15 MB; **en PNG pesa 0,37 MB** (−98,5 %).
  - Es un diagrama propio del PO: el descenso Scrum de Problema a Sprint Backlog, con un ejemplo genérico.
  - GUIAS ya lo publica como `02-Mapa-Conceptual/mapa-simple.png`, idéntico; lo nombra `Mapa-Simple.md`.
  - En DOC lo nombran 46 .md (expedientes y bitácoras). De él salen `LC-00/insumos/mapa-simple-referencia.png` y las 6 teselas E.
- **`CT/INPUTs/Equivalencia-Tracicional-Medologia-Tradicional-Vs-SDD.bmp`:** 3121×478, 4,48 MB; **en PNG pesa 0,39 MB**.
  - Es un esquema SDLC ↔ SDD capturado de un video de terceros (`CT/INPUTs/Fuentes.md` L2).
  - Lo nombran `Laminas/LG-05E-SDD-Estandar/LEEME.md` L47 (por ruta, sin incrustarlo), las cartas 028 y 029 del expediente 0002 y bitácoras de la guía 5. GUIAS no lo usa.

## 7. Lo que queda dudoso o sin clasificar

1. **`Preliminar/Images` (C):** son la lámina vigente byte a byte, así que se pueden descartar.
2. **`armado/laminas/antes/` (12 SVG):** es el «antes» de la cohesión y lo cita una bitácora; por su papel está más cerca de E que de L.
3. **Capturas de `Ejemplos/` (136, públicas):** 98 las enlaza un .md de su ejemplo; por §1.4 son parte de un documento teórico-práctico. Otras 38 sólo se nombran.
4. **Presentación 001:** ningún .md cita 3 de sus 4 SVG fuente.
5. **Regla de imágenes:** no hay ninguna en los dos repos.
   - El `.gitignore` de DOC no tiene reglas de imágenes.
   - Un grep en los .md sólo da `Cohesion/K-LAM/Knowledge-Laminas-Poster-Con-Metafora.md` L428, que trata del render.
   - La única exclusión es `dist/` en EJ-N9.8.
