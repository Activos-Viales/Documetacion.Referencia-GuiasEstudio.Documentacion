Método: mesa de escritura (carta 019 §2.3; despacho 1150; carta 026 §3), fase 1150, tanda 1
Fecha: 2026-12-09 · Voces: V-GIS, V-ACA, V-EDM, V-NOV

# U-N9.2 · escritura

**Caracteres (`wc -m`):** apertura 3.520; T-N9.2.1 20.532; T-N9.2.2 15.162; T-N9.2.3 15.910; T-N9.2.4 23.215; T-N9.2.5 23.850; total 102.189 (trazado: 30.000). Todas dentro de 11.000–26.000. T-N9.2.4 y T-N9.2.5 crecen por M4 y la línea 1 de la 026: `doc.kml`, `base.sql`, `pegar-linea.py` y los tres `.cs`, enteros.

**Lo que `PL` no resolvió:**
1. `medir.sql` sirve a tres secciones. No va entero en una: va en fragmentos por paso, que juntos son el archivo (lo dice T-N9.2.1).
2. `Plantilla-Ficha-De-Capa.md` no existe en `RG/`: los campos se comentan en la parte 7 de T-N9.2.1 a T-N9.2.3, con el tramo sintético. Hay que crear el archivo (etapa 6). La ficha del KMZ y el informe breve no tienen archivo: van como criterio de esta guía.
3. La imagen de EJ-N9.3 usa la ruta de `RG/`, con un comentario para etapa 6.

**V-NOV marcó:** SRC, EPSG, SRID, `geography`, interpolar, dimensión Z, GDAL/LIBKML, el orden del color KML, `InvariantCulture`, prueba exploratoria y rama que no se integra. Quedaron glosados en su primer uso o remitidos a T-N2.2.3. También marcó el desorden de F3/F4 en la salida (stderr y stdout): se explica en T-N9.2.3.

**Decisiones técnicas (se avisan):**
- T-N9.2.3: la pregunta dice «0,05», la cifra corrida (como la guía 1), no el «0,02» ILUSTRATIVO de `ART`. Es una errata candidata para la 2.1.3.
- T-N9.2.4: «sistema viejo» pasó a «sistema vigente». SAER se nombra una vez, citando el Plan (carta 019 §5).
- T-N9.2.2: el diccionario v1 calcula la «Longitud» con progresivas (`Caso-De-Estudio.md` §4.3) y el Plan la calcula con la geometría (`FPT:L1615-L1616`). La guía los separa en dos largos con nombre. Va a la cohesión y al diccionario v2.
- La regla progresiva–geometría y el bacheo como punto van ILUSTRATIVOS. La tolerancia queda como dato a completar.
- El Plan se cita por anexo, y las líneas de `FPT` van en comentarios `<!-- etapa 6 -->`. El dato de la provincia (`FPT:L2287`) no se transcribe.
- `ImportadorTests.cs` y `LectorKmzTests.cs` no se copian: se remiten por ruta y por el nombre de cada prueba.

**Para la presidencia:**
- `EJ-N9.2/SALIDA.md` §2, paso 5, dice «a 0,3 m del primero». La columna mide la distancia a la línea, y la guía sigue a la columna. Hay que corregir `SALIDA.md`.
- `RG/…/Mapas/` está sin commit, así que «Dónde» no cita revisión: cuando haya commit, va el hash.
- T-N9.2.1 separa el tramo sin dibujo del tramo incompleto (`FPT:L1663-L1666`).

**Fuentes abiertas hoy (R3):** el taller *Geography* de PostGIS, *KMZ Files* y *KML Reference* de Google. De *KML Reference* sólo se citó lo general: «Four or more tuples» es de `LinearRing` y no se usa.
