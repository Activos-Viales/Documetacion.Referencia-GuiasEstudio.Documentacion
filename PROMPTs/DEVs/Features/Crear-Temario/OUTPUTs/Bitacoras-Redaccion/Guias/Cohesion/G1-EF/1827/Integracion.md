# 1827 · integrador · mié 16/12/2026 · HECHO

Rama `construccion/2.2`; `docker ps ej-n2-` vacío, nada parado. Respaldo: `scratchpad/g1ef-respaldo/integrador/`.

**Temas** (01-Arquitectura-NET-Clean/): T-N2.7.6 en `U-N2.7.md:L1237`, tras T-N2.7.5; T-N2.8.4 en `U-N2.8.md:L709` y T-N2.8.5 en `L962`, tras T-N2.8.3. Los 1827/T-N2*.md quedan sin tocar.

**[EJ?] (6):** las seis eran la revisión → `revisión \`aa7a889\`` (la de los vecinos; armar.py la pasa a la de cada carpeta tras el commit). En la lista de fuentes de T-N2.7.6, una revisión por ruta, porque armar.py corta en el «;» y se perdían EJ-N2.15 y EJ-N2.19.

**Estilo:** en la marca de T-N2.7.6, EJ-N2.19 con «(AC, con `SALIDA.md`; ver …)». En T-N2.8.4, `U-N2.8.md:L412`/`L442` «de las fuentes de redacción» (archivo fuera de git) → remisión a T-N2.8.2. En P-OUT, «Se probaron dos formas» → «El programa tiene dos formas»: la (2) no corrió.

**Temario:** filas `L767`, `L771-L772` «(2.2, nuevo)»; U-N2.7 `L737` (objetivo; EJ-N2.17) y U-N2.8 `L738` (E3, E7, C5; objetivo; marca; EJ-N2.19); ruta `L473` y `L477`; también Diseno §3 «Además»: `L391`, `L780`, anexo `L799-L800`, `L1526` (203); siglas `L104`; control de cambios `L1870`; Fecha 2026-12-16. Supuesto: URL de cada `MS-` nueva = la que citan los temas (Diseno no las define).

**Cuentas:** antes 98 U y 344 T (guía 1, 124; N2, 31); ahora **98 y 347; guía 1, 127; N2, 34** = Diseno §3.

**Limpieza** (LIMPIEZA, RESTOS, RESTO_VISIBLE importados; main sin correr) sobre las 5 filas: 0 restos, 0 anclas sueltas; sólo caen las siglas. Con el texto de Diseno, `` `CALL` ``, `` `EXEC` `` y `` `OUTPUT` `` caían («SQL Server, en un recuadro»): van como `CALL nombre(…)` y `EXEC nombre @p OUTPUT`.

**Anexo:** filas 14 y 15 en `Anexo-Mapeos.md:L38-L39` (L2000-L2011, L2094-L2095; L2071-L2078). Compilaron en EJ-N2.15 (17/17).

**SIN VERIFICAR:** T-N2.7.6: si avisa EF1002, el error de un procedimiento que confirma, forma (2) de P-OUT, `SqlQuery` sobre `CALL`, SQL Server; ninguna prueba ve que falte `ExcludeFromMigrations` (R1). T-N2.8.4: `Name=` en consola; por qué no lee el `CHECK`. Tope de 51 h.

**Pendiente:** `Ejemplos.sln` y `Ejemplos/README.md` sin EJ-N2.19 (ni 16-18); el anexo dice «13 filas» en su prosa (cohesión).
