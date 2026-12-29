# Pendientes de la presidencia · complemento de Mapas y GIS

Lo que las mesas del complemento dejaron para la presidencia, por fase. Cada punto dice quién lo toma: la **1328** (costuras: corridas y cambios en `RG/`) o la **1163** (cohesión: forma, largo, remisiones y registros). Fuente de cada punto: `Notas/U-N9.k.aplicacion.md`, `EJ-N9.I.constructor.md` y `Verificacion-1150.md`.

## 1150 (U-N9.1 a U-N9.5, EJ-N9.I y el frontmatter), cerrada a las 14:29 del 9/12 · commit `372f648`

Los cinco capítulos tienen 12 hallazgos cada uno: ninguno se rechazó entero, y el 12 de U-N9.3 a U-N9.5 quedó diferido hasta el commit. EJ-N9.I corrió con un solo turno, rc 0, en los puertos 18080 y 18081 por variable, y bajó con `down -v`. El verificador da CONFORME en los cinco puntos. No quedó nada encendido.

### Decisiones de la presidencia (14:3x)

1. **La compuerta del fondo OSM se cumple.** EJ-N9.6, EJ-N9.8 e ID-3 muestran 12 intentos a `tile.openstreetmap.org`: la captura los cortó y no salió ninguno. Así lo pedía el despacho («la captura las corta y cuenta cero»), y por eso el punto 4 del verificador es CONFORME.
2. **La revisión de los ejemplos en «Dónde»** (el hallazgo 12 de U-N9.3 a U-N9.5) ahora es `372f648`. La pone la 1328 y la confirma la cohesión con su control V5.

### Para la 1328 (corridas y `RG/`)

- **U-N9.1:**
  - volver a correr las búsquedas 4 y 7 sobre el commit que trae EJ-N9.1 (`372f648`), no sobre `8c097dc` (hallazgos 1 y 6);
  - `Piezas.md` en `RG/` sigue al capítulo: las versiones de QGIS y NTS, «rol» en la fila de QGIS y, en §3, el motivo de «análisis territorial avanzado».
- **U-N9.2:**
  - un F5 en `fallas.sql` con `6460000 6170000` sin SRID, con su salida (hallazgo 5);
  - la distancia del punto a la línea sobre `geometry`, que tiene que dar 0;
  - en `EJ-N9.2/SALIDA.md` §2, paso 5: «a 0,3 m del primero» pasa a «a 0,3 m de la línea» (hallazgo 6).
- **U-N9.3:**
  - los dos `CHECK` de T-N9.3.4 (el formato del código, y la ruta igual a su prefijo), hoy escritos como criterio y SIN VERIFICAR;
  - el comentario de `.env.example` en `RG/` todavía dice `../../../../`.
- **U-N9.4:**
  - en la `SALIDA.md` de EJ-N9.6, capturar el `dotnet run` y las copias del paso 3 de F1, y corregir L32, L54 (la cita de `crs`) y L128 (`"tipo":rc: 0`);
  - en la apertura, L15: la fila de la cláusula 3 dice «no se corrió aquí», y EJ-N9.I ya la corrió.
- **U-N9.3 a U-N9.5:** la revisión `372f648` en «Dónde» (decisión 2).

### Para la 1163 (cohesión)

- **Secciones de más de 30.000:** T-N9.3.1, T-N9.3.2, T-N9.3.3 (U-N9.3 creció 15,4 %, casi todo por los lanzadores enteros) y T-N9.5.1 (31.121). No se parten: se busca qué puede remitir a `RG/` por ruta.
- **`VIS`:** sumar `S:` (privado) y `MAP` (público), medidos con `ls-remote` como el resto de la tabla (U-N9.1, hallazgo 12).
- **El frontmatter de Mapas:** `related` nombra la carpeta de Entorno con otro nombre.
- **U-N9.1:** la cláusula de Google sigue SIN VERIFICAR.
