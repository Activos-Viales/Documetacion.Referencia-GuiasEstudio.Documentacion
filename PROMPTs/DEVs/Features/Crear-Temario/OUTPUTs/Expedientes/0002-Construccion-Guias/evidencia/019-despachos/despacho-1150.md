# Borrador del despacho de la fase 1150 (anexo de la carta 019) — N6-c y N9

- **Piezas:** dos.
  - Complemento-Entorno, parte 3 (TR-C-ENT = BR/Guias/Complemento-Entorno/Trazado.md, §8): U-N6.6, archivo BR/Guias/Complemento-Entorno/U-N6.6.md. Ya escritos: U-N6.1 a U-N6.3 (1143); U-N6.4 y U-N6.5 son de la 1148.
  - Complemento-Mapas-Y-GIS (TR-C-MAP = BR/Guias/Complemento-Mapas-Y-GIS/Trazado.md, 1.4 · 2.1.2): U-N9.1 a U-N9.5 y 00-Frontmatter.md (TR-C-MAP §7). Notas en `Notas/` de cada pieza.
- Plantilla: PL 0.4 (fase 1216), con la marca partida (U-N9.3, U-N9.4), la condicionada (U-N6.6: «opcional (condicionado: CI si se provee)») y `guia: complemento-*`. Reglas de la carta 019 §5.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera; rigen sobre la carta 019 donde choquen. Cada pregunta guía lleva su pista (línea 10) y cada paso que se manda reproducir, su orden (línea 11).
- DET y N: los 06-… y 09-Mapas-Y-GIS.md (`T09` es anterior a la 2.0: si choca, rigen ART §5.8.2 y ENM-E E6). Caso: BR/01-Marco-De-Referencia/Caso-De-Estudio.md.
- **Lo ya escrito que se usa** (`ls`, 9/12 10:2x): guía 1, U-N2.2, U-N3.1, U-N4.6 y U-N4.10 (BR/Guias/01-Arquitectura-NET-Clean/), EJ-N2.10 y EJ-N4.21 con su SALIDA.md (RG/Ejemplos/01-Clean/); Entorno, U-N6.2 y EJ-N6.6. **De la 1149 (pendiente):** U-N5.4 con T-N5.4.2.
- **SRC heredado** (EJ-N2.10, SALIDA.md L38): se guarda en 4326 y se mide en 5348 (faja 6), ILUSTRATIVO (P-11), sobre el tramo de EJ-N6.6. U-N9.2 no elige otro.

## Capítulos, ejemplos y quién los construye

Carpetas: Entorno, RG/Ejemplos/Complementos/Entorno/EJ-N6.k/; Mapas, `EJ-MAP` = RG/Ejemplos/Complementos/Mapas/EJ-N9.k-<Nombre>/ (README.md, src/, tests/, SALIDA.md). Todos los de N9 son AC. Cada ejecutor construye los de su capítulo.

- **U-N6.6** (T-N6.6.1, T-N6.6.2).
  - T-N6.6.1, contraste sin EJ-N6.2 (PV/ es privado, carta 019 §4): `docs-guard.yml` de LD/ (público), `.github/workflows/docs-guard.yml` en `LD@19fa5b9` (último cambio del archivo, `9865b23`), sin su línea de runner (L60).
  - T-N6.6.2: EJ-N6.13 · E · LE/.github/workflows/ci.yml en `LE@1f02f40` (= origin/main; el clon local está atrás: `git show 1f02f40:…`), sin las líneas comentadas de runner; EJ-N6.14 · E · LD/Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml, sin L39 ni L77. `runs-on` se explica con `ubuntu-latest`.
  - **EJ-N6.15 · AC · Entorno/EJ-N6.15/** (P-CENT.3; Anexo A, fila 12): `ci.yml` (`ubuntu-latest`, filtro de ruta) y `ci.sh` con los mismos pasos (restore, build y las pruebas de U-N5.4, con PostGIS). El ejecutor corre `ci.sh` con turno: **un verde y un rojo provocado**. Sin `act`. La corrida en GitHub «se captura con la publicación» (1165). EJ-N5.12 (1221) llama al mismo `ci.sh`.
- **U-N9.1:** EJ-N9.1 · `EJ-N9.1-Piezas/`, sin código: tabla .md.
- **U-N9.2:** EJ-N9.2 · `EJ-N9.2-Largo-En-Metros/` (PostGIS; `ST_Length` en 5348 contra `geography`); EJ-N9.3 · `EJ-N9.3-KMZ-En-QGIS/` (QGIS, ver P-2); EJ-N9.10 · `EJ-N9.10-Leer-KMZ/` (C#, rama que no se integra).
- **U-N9.3:** EJ-N9.4 · `EJ-N9.4-QGIS-Dos-Cuentas/` (QGIS; el autor con uno de los dos mecanismos del ADR de U-N1.7, ILUSTRATIVO: P-14 sigue abierta); EJ-N9.5 · `EJ-N9.5-Capa-Publicada/`: la capa publicada sin bajas y la regla de provincia en la base, comprobadas con la consulta en SALIDA.md. Su SQL queda en un archivo propio, que EJ-N5.13 (1221) lee por ruta relativa; la prueba automatizada no se repite (remite a T-N5.4.2 por id).
- **U-N9.4:** EJ-N9.6 · `EJ-N9.6-Mapa-Tramos/`, sobre EJ-N4.21 por ruta relativa, sin copiar (ENM-E E6); EJ-N9.7 · `EJ-N9.7-Mapa-Aislado/` (no se funde con EJ-N9.6, P-11). Cierra el capítulo EJ-N9.I.
- **EJ-N9.I · AC, integración · RG/Integracion/ID-3-Tramo-En-El-Mapa/:** lo construye un constructor propio en la tanda 4, con EJ-N9.2 a EJ-N9.6 capturados. La referencia a ID-3 queda A CONSTRUIR para la etapa 4 (1159), que lo reusa sin reescribirlo; G2 lo verifica allí.
- **U-N9.5:** EJ-N9.8 · `EJ-N9.8-Mapa-Sin-Conexion/`: Leaflet 1.9.4 en el contenido, con teselas propias, nunca de `tile.openstreetmap.org`; si llegan por OTA o por el servidor del producto sigue abierto (UICascaron, ART §10): una línea, sin elegir. EJ-N9.9 · `EJ-N9.9-Agrupar-Por-Radio/` (PostGIS).
- Se deja: GitHub de EJ-N6.15 (1165); ID-3 y PdC-5 (1159); EJ-N5.13 y U-N5.8 (1221).

## Orden (lo hace cumplir el workflow; TR-C-MAP §8)

1. Tanda 1, en paralelo: U-N6.6, U-N9.1 y U-N9.2 (con la sonda de QGIS, si hay OK).
2. Tanda 2: U-N9.3 (espera las fichas de capa de T-N9.2.1 y T-N9.2.3).
3. Tanda 3: U-N9.4 (espera T-N9.3.3 escrita y EJ-N9.5 capturado).
4. Tanda 4, en paralelo: U-N9.5 y el constructor de EJ-N9.I. Después, la mesa de U-N9.4 reemplaza con Edit sólo el bloque de cierre que lee la SALIDA.md de EJ-N9.I (excepción a la regla 2, como en la 1220).

## Imágenes y paquetes

- En i9dev: `postgis/postgis:18-3.7` (volumen en /var/lib/postgresql; se captura el digest), `mcr.microsoft.com/dotnet/sdk:10.0.403`, `node:22-alpine` por el digest de EJ-N4.21 (`node@sha256:1314fb30…`, Node 22.23.5, P-NODE.1) y `mcr.microsoft.com/playwright:v1.62.1-noble` para la captura del mapa.
- npm exacto: leaflet 1.9.4 y los de EJ-N4.21. NuGet: RG/Directory.Packages.props.
- **Compuerta del fondo OSM** (ART §5.1.5): ninguna corrida pide teselas a `tile.openstreetmap.org`; la captura las corta y cuenta cero en SALIDA.md, con la atribución visible.
- QGIS, sólo con P-2 (abajo). No se trae ninguna otra imagen: si falta una, BLOQUEO.

## Cómputo

- Todo `docker run` con Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d prioritario 2 4 <h> "1150 <capítulo>: <ejemplo>" -- …, 1 h por capítulo como máximo; `--rm`, `--user $(id -u):$(id -g)`, `-e HOME=/tmp` cuando la imagen lo admita.
- EJ-N6.15 y EJ-N9.I (base y API o panel): compose con **un solo turno**, `pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '60 minutes','1150 <ejemplo> compose')`, `docker compose -p guias-ci` o `-p guias-id3` `up -d`, pruebas, `down -v`, `cerrar_turno(<id>)`.
- Nombres: `guias-ej-n9-<k>`, `guias-ci`, `guias-id3`; volúmenes igual, borrados al terminar. Puertos sólo si la captura los pide: 127.0.0.1:18080 a 18089 (ID-1 usa 8080 y 8081). Nunca un contenedor ajeno.
- **Al terminar no queda nada encendido.** Cada ejecutor corre `docker ps --filter name=guias-` y frena lo suyo; su nota lo dice en una línea.

## Reglas y decisiones

- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/PN-). En SALIDA.md, la orden como la correría el lector; el turno, en las notas. Ningún secreto: las cuentas de EJ-N9.4 van en `.env` fuera del repo, con `.env.example`.
- Fuentes (carta 019 §5): el Plan (PA, PC, PG, FPT) se cita como cualquier fuente; IDEA, con un ejemplo propio (U-N9.5); de MAP, el patrón y no el dominio (K13). Antes de citar un repo, VIS.
- Versiones: QGIS 3.44.16 LTR (QGIS-RM, 8/12); MapLibre, sólo comparación. Las funciones de PostGIS de T-N9.3.4, de la referencia oficial abierta, con fecha.
- **Preguntas de quien pidió:** P-1, aprobada, no toca la fase. **P-2 (QGIS), sin respuesta: dos ramas.**
  - Con OK: la presidencia trae `qgis/qgis:3.44.16-noble` por digest. Sonda en la tanda 1, con turno: `QT_QPA_PLATFORM=offscreen qgis_process --version` y un guion PyQGIS que abre el `.qgs`, edita como técnico contra el PostGIS `guias-` y exporta a PNG. Pasa con rc 0, un PNG que no sea de un solo color y la consulta con autor, fecha y capa.
  - Sin OK, o si la sonda falla (plan B, TR-C-MAP §9.6): `.qgs` y SQL en SALIDA.md, los pasos de escritorio descritos y sin captura. Sólo esperan EJ-N9.3 y EJ-N9.4.
  - P-3 a P-7 no tocan la fase.
- Revisión: G4 como lectura crítica, umbral PROPUESTA (PP-2): no aprueba ni rechaza.

## Cotejo (TR-C-ENT §3 y §8; TR-C-MAP §3 y §8)

- 6 capítulos y 12 AC de esta fase (EJ-N6.15; EJ-N9.1 a EJ-N9.10 y EJ-N9.I), como la base; E: EJ-N6.13, EJ-N6.14 y el contraste de T-N6.6.1.
- Faltaba y se sumó: el contraste sin EJ-N6.2; EJ-N6.15 local con `ci.sh`; el SRC heredado; la rama sin P-2; el cierre de U-N9.4 tras EJ-N9.I; el SQL de EJ-N9.5 para la 1221; la compuerta OSM.

## Decisiones de la presidencia (9/12 10:5x), que rigen sobre lo de arriba

1. **La 1149 tiene que estar cerrada:** lo controla `puede_lanzar`.
2. **P-2 aprobada** (quien pidió, 9/12 10:55). La imagen ya está en i9dev, traída con turno: `qgis/qgis:3.44.16-noble`, `sha256:6d433106ecc274c1adf1269529377036b11e66b58083972f030e3f362edb284c` (3,8 GB, no 0,92). **Rige la rama con QGIS;** el plan B queda sólo si la imagen no arranca, y se dice con BLOQUEO.
3. **EJ-N6.2 no vuelve.** Lo decidieron la carta 019 §5 y la 1143. T-N6.6.1 usa `docs-guard.yml` de Lab-Documentos, que es público, como dice este borrador.
4. **Se aprueba la excepción a la regla 2** para el bloque de cierre de U-N9.4 después de EJ-N9.I. Sólo ese bloque, con Edit.
5. **`ci.sh` corre las pruebas de U-N5.4,** como propone el borrador. Si la 1221 (U-N5.8) afina el filtro, lo hace allá, sobre este `ci.sh`, sin rehacerlo.
6. **E-CENT.1** (U-N6.6 pide U-N5.4, no «N5») va a la errata 2.1.3 §2: lo suma la presidencia.
7. **Las teselas propias de EJ-N9.8** se generan dentro del ejemplo con `gdal2tiles.py`, de la imagen de QGIS ya aprobada (trae GDAL), desde un ráster chico ILUSTRATIVO, con turno. No se trae otra imagen.

8. **Los puertos de ID-3:** el compose de `RG/Integracion/ID-3-…` los toma por variable, con 8090 a 8093 por defecto (los de la 1159). Esta fase usa 18080 a 18089 pasados por variable. No van fijos en el compose.
