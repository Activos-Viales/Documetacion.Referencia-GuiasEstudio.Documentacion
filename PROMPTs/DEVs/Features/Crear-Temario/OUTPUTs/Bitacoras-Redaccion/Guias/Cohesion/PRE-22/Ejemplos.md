# PRE-22 · Ejemplos (2026-12-18 15:36)

Al empezar: rama `construccion/2.2`, HEAD `2a2d099`, `status --porcelain` vacío. Al final hay además `M Ejemplos/07-Movil/EJ-N13.10-Compuerta/SALIDA.md`, que no es mío.

**1. Catálogo.** Antes: EJ-N2.16 a N2.19 ausentes del README y de `Ejemplos.sln`. Después: README con 4 filas tras EJ-N2.15 (qué demuestra y temas de su README y SALIDA.md; los cuatro construidos, con `SALIDA.md`). Solución: `dotnet sln add` de 13 proyectos (N2.16: 10; N2.17, N2.18, N2.19: 1 cada uno), con la carpeta de los vecinos `01-Clean/<ejemplo>/src|tests` (+222 líneas, LF como en origin/main). `dotnet sln Ejemplos.sln list`: rc 0, 13 líneas EJ-N2.16 a N2.19.
**Compilación** (SDK 10.0.403, con turno, 2 corridas, `dotnet build` de a uno): 13 de 13 rc 0, 0 avisos, 0 errores. Sin contenedores encendidos al terminar.

**2. Alcance (D65).** Antes: nada lo decía. Después: línea al comienzo del catálogo: sólo guías 1 y 2; las demás nombran los suyos, en `03-Tradicional/` a `08-SDD-En-Equipo/` y `Complementos/`.

**3. EJ-N12.27.** SALIDA.md no tiene una corrida que muestre el filtro después de la fusión del conector: 3c (SALIDA.md:L190-L200) sólo da `verificar: ok`, con la salida recortada. Antes: README.md:L75 terminaba en «se exige antes de fusionar.». Después: suma que ese orden sale del código y no se corrió un caso que lo muestre.

**4. EJ-N2.15/SALIDA.md.** Antes: tabla 28 Rojo 4, 29 Repuesto, 30 combinación, 31 diff; títulos 28 Repuesto (L2173), 29 combinación (L2178), 30 diff (L2203), 28 Rojo 4 (L2223). Después: títulos 29, 30, 31 y 28 (sin cambio); el 28 sigue al final, como explica L1877. L1842 y L1845 ya usaban la numeración de la tabla.

## Para el texto
- `Guias/01-Arquitectura-NET-Clean/Anexo-Mapeos-EF-Core.md:L59`. Hoy: «17 pruebas en verde, las 15 filas y 2 de la función (`SALIDA.md`, pasos 22 y 28)». Nueva: «(`SALIDA.md`, pasos 22 y 29)». El 28 de hoy apuntaba al título «28. Repuesto: las 17 pruebas», que ahora es el 29; en la tabla, el 28 es el Rojo 4 (1 de 15 en rojo).
- En los capítulos de `Guias/01-*` no hay otras citas a los pasos 28 a 31 de esa SALIDA.md (los «paso 30/31» de LG-01 son de la guía).
