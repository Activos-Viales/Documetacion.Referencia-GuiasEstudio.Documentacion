Método: find, du, sha256sum, grep, V2 en memoria, API de GitHub, 7 imágenes miradas, git de lectura
Fecha-hora: 2026-12-12 20:31-21:15 -03
Quién: crítico «cri», consulta 58 (N203)

# Crítica de la propuesta N203 y la lista para Pub-DOC

`DOC` = .Documentacion; `RG` = repo de las guías; `CT` = `DOC/PROMPTs/DEVs/Features/Crear-Temario`. **Veredicto: 0 P0, 4 P1, 5 P2.** Pub-DOC puede correr con la lista tal como está. Los P1 se corrigen antes del lun 14 a las 10:00.

## 1. Cifras: coinciden

- Recuento propio (sin `.git`, `bin`, `obj` ni `node_modules`): DOC **367, 266,18 MB** (324 png, 39 svg, 2 jpg, 2 bmp); RG **316, 143,29 MB** (300 png, 16 svg). Total 683 y 409,5 MB: **0 % de diferencia** con el inventario.
- Agrupadas por ruta, dan lo mismo que el CSV en todos los grupos.
- Las 36 vigentes tienen sha256 igual en RG: 36 de 36. En RG hay 220 versionadas (143,1 MB). `mapa-simple.png` = BMP: `compare -metric AE` da 0.
- Sin cita en un .md: 172 recortes, 30 recortes de versiones anteriores y 3 SVG. Da lo mismo excluyendo las notas de IMG-58.

## 2. Lo privado que se escapa: nada

- **Lista para Pub-DOC.** Abrí los 10 archivos. Pesan 81.773 B, como dice la propuesta. V2, IP de red privada, correos y rutas absolutas: **0**. Ninguno está ignorado ni enlaza imágenes; la raíz y los 3 de `TMP/` son iguales a main. **0 imágenes**: la condición de cita se cumple sin casos.
- **Imágenes que quedan públicas en RG** (ninguna es lámina generada): `n3.6-4-con-token` (token tapado, dirección local), `EJ-N13.9/5-cuenta` (receptor tapado) y `3-red-sin-servidor`, `EJ-N9.4/tramos-en-qgis`, `EJ-N13.7/0.1.5-5-fallida…`, `n12.i-05-acuse` (usuario ficticio), `ID-3/2-despues-del-tecnico`. Ninguna muestra una persona real, un host, una IP no local ni una sesión.
- **Texto de RG** (4.753 archivos versionados):
  - V2 da 2 coincidencias, en `Presentacion-001/Guion.md:180,190`: son las excepciones D13 ya anotadas.
  - Rutas absolutas: de contenedor o de ejemplo (`EJ-N6.10/SALIDA.md:391`).
  - Las IP privadas son de la red interna de Docker, en salidas de compose.
- **Visibilidad por API:** RG `false`, DOC `false`, `.Private` `true`. Permiso base de la organización: `read`.

## 3. Hallazgos

**P1-a. Hay dos listas para Pub-DOC y se contradicen.**
- `Inventario-Imagenes.md` §2 (L33-55) dice que «la lista exacta sale del CSV filtrando PUB:SI». Esas filas son **76, 160,5 MB**.
- `publico-documentacion.txt` da 0 imágenes. La propuesta lo corrige sólo en prosa (L38).
- Si Pub-DOC filtra el CSV, publica 76 imágenes y entre ellas 36 versiones anteriores.
- Arreglo: marcar las 76 filas como `PUB:NO`, o escribir en el inventario que la única fuente es el `.txt`.

**P1-b. El punto 4 del texto (L125) no da la ruta que se pidió y dice «no había ninguna».**
- Sí hay reglas sobre imágenes, aunque ninguna decide qué es público y qué privado:
  - `Rules/Rule-Expediente.md` §3.6, L218-235;
  - el `.gitignore` de `evidencia*/**/*.png`, que está en el expediente 0001 y falta en el 0002;
  - `Laminas.prohibidos.json` con `verificar.py`, y `verificar_todas.py` (`Publico-Privado.md` L91-93).
- Nombrarlas con su ruta y decir si se cumplen.

**P1-c. D2 publica, si nadie objeta, 5 temarios del PO que nunca fueron públicos** (L83, L92 y L129).
- Es una decisión de contenido. La regla de la casa sobre preguntas con fecha dice que lo de contenido «nunca se aplica sola».
- La propuesta lo admite como duda (L105).
- Arreglo:
  - o se cita literal el folio 041 §1.2 como autorización;
  - o se invierte: van sólo si el PO dice que sí. Sin respuesta, Pub-DOC sube la raíz y `INPUTs/TMP/` (5 archivos).

**P1-d. «Se descartan al cerrar el expediente» no es cierto en git** (L36, L123; D5).
- Las 241 preliminares (unos 97 MB) ya están en un commit del `.Private` (`f0c4264`). Si se borran del árbol, siguen en la historia.
- Además, `sincronizar.sh:47` hace `git add -A -f .`. Los recortes nuevos que se generen en `Laminas/*/recortes` se van a seguir versionando, y eso choca con «lo nuevo va a la .Media» y con el §1.4.
- Arreglo:
  - avisar en el texto que quedan en la historia;
  - y que `sincronizar.sh` excluya `recortes*/` y `Preliminar/Images/`, o que la herramienta de láminas escriba esos archivos en la `.Media`.

**P2-a.** La propuesta dice que el `.gitignore` no cambia y que en el índice entran 8 altas y 10 bajas (L73). `Publico-Privado.md` L103 pide sumar `evidencia*/**/*.png|jpg` a la raíz. Hay que elegir una de las dos.

**P2-b. D4 describe mal los 10 borrados.**
- 4 tienen una copia idéntica en `INPUTs/TMP/`.
- `Crear-Temario-Guias-Ejemplos/INPUTs/Temarios-Tentativo.md` tiene una copia distinta.
- 5 no tienen copia en disco: `Temario-Definitivo.md` (×2), `Crear-Temario-Y-Definir-…md` (×2) e `Idea-Inicial-Ejemplo-Integrador.md`. Por eso tampoco están en el `.Private`: quedan sólo en la historia pública de DOC.
- No se pierde nada, pero no reescribir nunca la historia de DOC.

**P2-c. Las sumas de la tabla del §1 no cuadran con el encabezado.**
- La tabla suma 647 y el encabezado dice 683: las 36 copias de RG están implícitas.
- «El BMP de 24 MB mide 25,15»: son 23,98 MiB, la misma cifra.

**P2-d. Al punto 3 le falta la institución, que la consulta pidió.** `Publico-Privado.md` L80 da la ruta del repo institucional 64 veces, en 35 archivos, y 45 menciones de facultad, universidad o municipalidad.

**P2-e. El texto de respuesta (§8) se entiende a medias para quien no leyó la mesa.**
- «Teselas», «recortes», «el antes», «barrido» y «expediente 0001» necesitan media línea cada uno.
- Llamar «capturas de trabajo» a las 36 versiones anteriores choca con el inventario, que las da como láminas.

## 4. Lo que no pude comprobar

- No pude abrir `DOC/Mis-Devoluciones/` (`Devolucion-Consultas.md`, 10.430 B, y `Plan-De-Desarrollo.md`, 71.435 B) ni `CT/Establecer-Planificacion-Y-Temario.md` (8.653 B). Ninguno está versionado. `CT/INPUTs/Mis-Devoluciones/` no existe.
- [SIN VERIFICAR] si los 5 borrados sin copia se renombraron dentro de esos archivos sin abrir.
