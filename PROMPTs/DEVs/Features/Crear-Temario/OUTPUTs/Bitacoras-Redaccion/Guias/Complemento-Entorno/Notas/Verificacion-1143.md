Método: verificador independiente del cierre de la 1143 (carta 019, §1, §2.2, §4 y §5) · Fecha: 2026-12-09

# Verificación de la 1143 · U-N6.1, U-N6.2 y U-N6.3

**Veredicto: CONFORME.** Sin P0. Corregí cuatro cosas de forma y quedan pendientes de la presidencia, ninguno con corrida nueva obligatoria.

## Lo verificado
- **Salidas:** cada línea de los bloques `text` de los tres capítulos está en `EJ-N6.3/SALIDA.md`, `EJ-N6.6/SALIDA.md` o `N5X/salidas/` (`LD@19fa5b9`). Sólo difieren el `$ git log` con comillas (U-N6.1, explicado en el texto y en `SALIDA.md` §4) y la plantilla de commit, que no es salida. Las cifras del texto (13 y 14 paquetes, 8 líneas, 5094 m, rc 1, 2 y 3, digest y versiones) coinciden.
- **VIS:** no se nombran `PV/`, `PA`, `PC`, `FPT`, `IDEA` ni `KB/`, ni hay rutas, anclas `PA:`/`PC:`, hosts, IP ni runners. El Plan de Trabajo de la PPS se nombra sólo como documento.
- **Ejemplos corridos:** EJ-N6.3 y EJ-N6.6 (AC) tienen `SALIDA.md` en `RG/`. EJ-N6.1, N6.4, N6.5, N6.7, N6.8, N6.16 y N6.17 (E) citan su salida y su revisión en un repo público.
- **Estructura:** 28 `####` por capítulo, 4 × 7. Los `##` y `###` sueltos están dentro de bloques de código. `**Fuentes.**` va en la parte 7 de las 12 secciones, sólo con fuentes públicas, y no quedan bloques «Fuentes del capítulo».
- **Pendientes 1 a 7:** resueltos como dice la nota. El parche y el `blame` dicen 13. Están la fila de H11, el encabezado de la §4 y el README de EJ-N6.6. La §7 de EJ-N6.6 coincide con los turnos 902, 903, 905, 907, 908, 910, 913 y 914 en `infra.turno`, con su estado. No queda ningún contenedor ni volumen `guias-*`. Los enlaces a otras guías van por id y con su marca de etapa 6.

## Corregido con Edit (forma)
1. U-N6.3: las anclas `EJ-N6.6/SALIDA.md:L19`, `L130` y `L250` pasan a `L20`, `L131` y `L251`.
2. U-N6.3, T-N6.3.2: lo de «`dotnet --version` da 10.0.403 con este archivo» citaba EJ-N1.1, que se corrió con `latestFeature`. Ahora cita `EJ-N6.3/SALIDA.md` §4, «Herramientas», que se corrió con este `global.json`.
3. U-N6.3, T-N6.3.4: se suma PCRE2 a los paquetes que cambiaron (los nueve de la §3 de E5-2).
4. U-N6.2, T-N6.2.2: «la carpeta tiene cuatro archivos» ahora nombra también `README.md` y `SALIDA.md`. En `EJ-N6.6/SALIDA.md` §4, «Lo que no muestra» ya no da `docker exec` y `docker rm -f` como sin verificar (se corrieron en §7.1); sólo `-d` sigue sin verificar.

## Lo que falta
- **Presidencia:** el commit de `EJ/` (EJ-N6.3 y EJ-N6.6, hoy sin seguimiento en `construccion/base-tecnica`) en la rama `construccion/escritura`, y la revisión de ese commit en los «Dónde», que hoy dicen «pendiente».
- **Corrida opcional:** que `-d` deje la base en segundo plano sigue SIN VERIFICAR (U-N6.2, anexo de T-N6.2.3). Bien marcado; no frena.
- **Nota de cierre, cifras:** U-N6.3 tiene 3 enlaces a otra guía, no 4 (la mención del Mermaid es texto). Los largos actuales, tras estas correcciones, son U-N6.1 48.779, U-N6.2 51.121 y U-N6.3 41.201.
