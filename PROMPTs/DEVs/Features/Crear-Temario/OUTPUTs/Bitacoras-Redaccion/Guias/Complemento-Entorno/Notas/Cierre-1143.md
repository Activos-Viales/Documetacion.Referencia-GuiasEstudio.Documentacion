Método: adjunta de la presidencia, cierre de la fase 1143 (carta 019, §2.2, §4 y §5) · Fecha: 2026-12-09, 00:30 a 01:10

# Cierre de la 1143 · pendientes de U-N6.1, U-N6.2 y U-N6.3

`EJ/` = `RG/Ejemplos/Complementos/Entorno/`. Turnos con `correr-con-turno.sh`, sesión workspace-dev-9d, perfil prioritario.

1. **U-N6.1 H1.** El dato real es 13: la lista de `dotnet list` da 14 transitivos, Npgsql y 13 `Microsoft.*`. El error estaba en el parche, «12 paquetes». Corregí `EJ/EJ-N6.3/cambios/0001-acceso-postgresql.patch` (fila y línea `index`) y volví a correr `demostrar.sh` entero: turno 902, «terminado». El 901 se descartó porque separaba la salida de errores. En `SALIDA.md`, la §4 es la corrida nueva (cambian tiempos, hashes y la línea 10 del `blame`), y se actualizaron §1, §2 y §3. El capítulo ya decía «trece» y «13»; le alineé los hashes de las salidas (`5f0bf7c`, `f33031e`, `b1c99d7`).
2. **U-N6.1 H11.** `SALIDA.md`, §2, fila «Falla provocada»: «El índice queda vacío» pasa a «No queda nada preparado para el próximo commit: `git status --short` sale vacío».
3. **U-N6.1 H5 y H9.** Las líneas `$` pierden las comillas porque `corre` y `como` imprimen `$*`: es la salida real del shell y no se toca. Quedó asentado en el encabezado de la §4 de `SALIDA.md`, que remite a `demostrar.sh:L74`. H9: no se suman columnas.
4. **U-N6.2 H2 y H3.** Las corridas están en `EJ/EJ-N6.6/SALIDA.md`, §7. Claves al azar, ausentes de las salidas. Los volúmenes `guias-viales-datos` y `guias-ej-n6-6-data` se borraron, y no queda ningún contenedor.
   - **H2 (§7.1), la plantilla del anexo** con `--env-file .env` y `-p 127.0.0.1:5432:5432`, turno 907. Corrió en primer plano y sin `-d`: con `-d` quedaría sin turno, y `docker create` sin turno lo rechaza infra-guarda. Resultado: el puerto quedó publicado sólo en 127.0.0.1, la base aceptó la clave del `.env` y rechazó otra, y `docker rm -f` borró el contenedor (137, turno «cancelado») con el volumen intacto. El cliente del anfitrión quedó en cola y se canceló (903 sin base y 908), así que la prueba se hizo con `docker exec` por la red del contenedor y con `/dev/tcp`. Contraste: sin la variable, `-e POSTGRES_PASSWORD` no arranca (turno 905).
   - **H3 (§7.2), el montaje en `/var/lib/postgresql/data` con la 18:** la imagen no arranca. Sale con 1 y avisa «unused mount/volume», aunque el volumen esté vacío. Turnos 910, 913 y 914.
   - **En el capítulo** saqué SIN VERIFICAR del montaje en `/data` (T-N6.2.2 y el antipatrón de T-N6.2.3), de la plantilla y del contraste. Sólo `-d` sigue SIN VERIFICAR.
5. **U-N6.2 H7.** Escribí `EJ/EJ-N6.6/README.md` con el estilo del de EJ-N6.3: qué demuestra, qué hay en la carpeta, precondiciones, cómo se corre y dónde está la `SALIDA.md`, con su §7.
6. **U-N6.3 H6.** No se suma una regla para `.slnx`: el `.slnx` queda en `* text=auto`, como dice el capítulo.
7. **§5, en los tres capítulos:**
   - El Plan de Trabajo de la PPS ya iba como documento, sin anclas ni rutas (`grep` de `PA:`, `PC:`, `FPT` e `IDEA`: 0).
   - Saqué los bloques «Fuentes del capítulo» de U-N6.2 y U-N6.3, y con ellos el renglón del Plan, que es privado. Cada sección cierra su parte 7 con **Fuentes.**, sólo públicas: páginas oficiales con su fecha, Lab-Documentos `19fa5b9` (`GEN` y `N5X/` con su ruta), Lab-E2E.WebBlazor `1f02f40` y los ejemplos de `RG/`.
   - Siguen siendo 28 `####` por capítulo.
   - Los enlaces a otra guía van por id, cada uno con `<!-- etapa 6 -->`: 10 en U-N6.1, 10 en U-N6.2 y 4 en U-N6.3. Pasé a enlace las menciones sueltas de T-N1.7.3, U-N11.4 y U-N13.5. La del diagrama Mermaid de U-N6.3 quedó como texto.

**Largo (`wc -m`):** U-N6.1 48.779, U-N6.2 51.084, U-N6.3 41.157. No hubo recortes (§5).

**Pendiente para la presidencia:** el commit de `EJ/` (EJ-N6.3 y EJ-N6.6, que quedan sin commit) y la revisión que va en los «Dónde».

**Rutas:**
- `EJ/EJ-N6.3/{SALIDA.md, cambios/0001-acceso-postgresql.patch}`
- `EJ/EJ-N6.6/{SALIDA.md, README.md}`
- `BR/Guias/Complemento-Entorno/U-N6.{1,2,3}.md`
