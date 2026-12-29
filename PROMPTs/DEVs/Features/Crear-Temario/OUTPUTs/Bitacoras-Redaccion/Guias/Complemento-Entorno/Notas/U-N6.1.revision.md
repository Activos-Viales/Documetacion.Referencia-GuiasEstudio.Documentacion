Método: mesa de revisión (carta 019 §2.4), fase 1143 · Fecha: 2026-12-09 · Voces: revisor V-OPS que no escribió, V-EDL, V-NOV

# U-N6.1 · Revisión

**Contrastado con:** `TR` §1, §3, §5, §9; `ART:L1305`, `L1315-L1318`; las doce líneas del Plan citadas; `GHF`, `GFE` y `GEN` en `LD@19fa5b9`; `EJ-N6.3/SALIDA.md`, `demostrar.sh`, `repo/`, el parche; `RG/Directory.Packages.props`; `VIS`; el Profile. Nueve páginas oficiales abiertas hoy: las citas coinciden literalmente. Citas del Plan: coinciden, salvo la omisión de H2; la fuente privada no se nombra.

**Sin P0.** `grep` de nombres privados, hosts y `PV/`: 0. Ninguna salida predicha; todo lo que se da por corrido está en `SALIDA.md`.

**Decisiones de la revisión.** EJ-N6.1 sin salida se acepta como «E, guía práctica»: la sección no presenta salida (L212), igual que EJ-N6.8 en U-N6.3. El PR pendiente sigue la carta §4. Se acepta que no entre el hallazgo del ejecutor (EF Core 10.0.4).

## Hallazgos

**H1 · P1 · L528, L533.** «catorce transitivos: `Npgsql 10.0.3` y doce `Microsoft.*`» no suma: la captura lista 14, Npgsql y **trece** `Microsoft.*` (`SALIDA.md:L144-L157`). La fila del parche y `SALIDA.md:L27` repiten «12». Dirección: «trece» en L528 y en L533. Se corrigen el parche y `SALIDA.md` §2; el `blame` de §4 (L223) cambia: pendiente de corrida.

**H2 · P2 · L169, L234, L250, L262, L275.** La regla de revisores omite dos condiciones de `PA:L342`: «los dos (uno el referente)» y «todas las del 1.er incremento». Dirección: sumarlas en L169 y en los puntos clave, y en el anexo: «¿Toca esquema, seguridad o capas, o es del primer incremento? Entonces, dos».

**H3 · P2 · L297, L427, L431 frente a L339, L341 y L393.** Dice que `.env.example` va «sin valores» y que el valor va «vacío siempre», pero el ejemplo trae `POSTGRES_USER=viales` y `POSTGRES_DB=viales`, y L393 admite valores que no son secretos. Dirección: «sin secretos». La clave va vacía; usuario y base pueden llevar un valor de ejemplo.

**H4 · P2 · L358-L364.** Los pasos corren `dotnet run --no-build` sin compilar antes. La corrida compiló (`SALIDA.md:L79`); copiados, los pasos no tienen qué ejecutar. Dirección: sumar `dotnet build src/Viales.Consola` antes de los `run`.

**H5 · P2 · L91.** `git log --graph --format=%h %an  %s` va sin comillas: el guion las tiene (`demostrar.sh:L72`), pero la traza las perdió al imprimir `$*`. Copiada así, git toma `%an` como una revisión y falla (lectura de la orden; SIN VERIFICAR por corrida). Dirección: `--format='%h %an  %s'`. La traza de `SALIDA.md` pierde las comillas también en L70, L178, L190 y L209.

**H6 · P2 · L69-L79, L516-L522, L12.** El commit inicial tiene diez archivos, y `global.json`, `Directory.Packages.props` y `README.md` no se muestran ni se mencionan. El guion copia los dos primeros desde la raíz (`demostrar.sh:L27`). El `.csproj` sin versión sólo compila con el manejo central de versiones (`RG/Directory.Packages.props:L11`, `L21`), y la sección remite a T-N1.7.3, de una guía posterior (L12: «nada de otra guía»). Dirección: un párrafo en T-N6.1.1, parte 4, que nombre los tres archivos. Para `global.json`, remitir a T-N6.3.2; de `Directory.Packages.props`, mostrar las dos líneas que hacen falta (`ManagePackageVersionsCentrally` y la `PackageVersion` de Npgsql 10.0.3).

**H7 · P2 · L111 (y L536).** La revisión `79d501f` no contiene el ejemplo: `git status` da `?? Ejemplos/Complementos/Entorno/`. (G2). Dirección: «revisión: la del commit de cierre de la fase 1143, pendiente»; `79d501f`, como la base de la corrida.

**H8 · P2 · L474, L354.** Dos promesas que U-N6.2 no cumple. La fila de la imagen de la base «cuando entra ([T-N6.2.2])»: U-N6.2 no toca `THIRD-PARTY-NOTICES.md` (`grep`: 0). Y «para que U-N6.2 pueda tomar el mismo `.env`»: U-N6.2 la toma del entorno de la terminal (U-N6.2:L236, L244). Dirección: no prometer. La fila de PostgreSQL y PostGIS (`PA:L419`) entra cuando la imagen entra al repositorio del caso, en T-N6.2.2 o en U-N6.5, según decida la presidencia.

**H9 · P3 · L506, L566-L577.** La plantilla de avisos no tiene los campos «URL de la licencia» y «condición» que fija `TR` §5 (L180, de `PA:L418-L421`). Dirección: sumar la columna «Condición» y «Dónde se verificó» con la URL, o declarar el cambio en las notas.

**H10 · P3 · L450; L185, L413.** (a) Las notas dicen que la identificadora de T-N6.1.4 es la de `ART`, pero no lo es: `ART:L1318` dice «¿Cómo sabe quien recibe el sistema de quién es cada parte y bajo qué licencia?», y el capítulo la usa sólo como encadenamiento (L305). Dirección: abrir la sección con ella o declarar el cambio. (b) `Estandares-Modelo-Ramas.md` es ambiguo: `LD@19fa5b9` tiene dos archivos con ese nombre. A él y a `Metodologia-Entorno-Desarrollo-Guide.md` les faltan la ruta y la revisión. Dirección: ruta en `LD`, con `@19fa5b9`.

**H11 · P3 · L88, L536, L229, L386.** Rótulos imprecisos:
- L88 y L536 dicen «Resultado esperado», pero lo que muestran es capturado (`SALIDA.md:L122-L134`, `L202-L223`): «Resultado capturado».
- «el paso 4 es el PR» choca con los seis pasos de L183, donde el PR es el 3. Mejor: «el paso 4 del ejemplo, la integración».
- «el índice quedó vacío» es inexacto, porque el índice conserva los archivos seguidos. Mejor: «no queda nada preparado para el próximo commit». `SALIDA.md:L26` repite la frase.

**H12 · P3 · V-NOV · L8, L204, L212, L227, L474, L508, L513.** Términos sin definir en el primer uso: «I0», «CI», «pipeline», «fast-forward», «Bloques 1 y 2», «runtime» y «proveedor… para Entity Framework Core» (el lector no conoce EF Core). Dirección: una frase y al glosario.

## G1 y G2

**G1:** cumple. Siete partes en orden, cabeceras, siete filas de escenarios (agrupadas), los ids de `ART` y el encadenamiento. Mermaid válido.

**G2:** quedan pendientes H1, H6 y H7. El largo es 42.123 caracteres contra 25.500 del trazado (estimación SIN MEDIR).

**Pendiente de corrida:** H1, por el parche y la traza.
