# Fase 1215 · pieza 3, la prueba de autor en U-N2.5 y U-N3.6 · revisión

**Voces:** revisor .NET/datos (no escribió), V-EDL, V-NOV. **Leído:** los bloques (U-N2.5 L17-L27, L42, L82, L459-L483, parte 5 y parte 7; U-N3.6 L1-L30 y L466-L680) con su contexto; `SALIDA.md` y README de EJ-N3.15 y de EJ-N2.11; `AutorSinSuplantacionTests.cs`; HC-8 (CDE §3.2); PL §5.1, §7 y §9; carta 026 §3; el Profile.

**Lo que se comprobó y pasa.** Sin P0: no hay fuente privada nombrada ni host; el recorte de salida es literal (6 de 6 líneas, `grep -F` contra `SALIDA.md` L263-L296); EJ-N3.15 tiene `SALIDA.md` (rev. 73a6603, carpeta limpia). `grep -i "ola 3"` da 0 en los dos archivos (línea 8). `[Category("Base")]` y los dos nombres de prueba coinciden con el archivo. «El interceptor y el disparador, sin cambios»: `diff` de `AutorInterceptor.cs` vacío; la migración sólo difiere en `DadoDeBaja` y en los permisos sobre `Bacheos`. `consulta` es nivel 1 y la falla del paso 7 da 201 y firma `consulta` (L372). HC-8, «segundo criterio», es el del autor del cuerpo. El aviso de `postgres` está en `SALIDA.md` L53. Suma +5,6 % en T-N2.5.1 (< 10 %, línea 12), con antes y después informados. G4 (lectura crítica, PROPUESTA): el bloque dice por qué la prueba vive en otro ejemplo («en esta unidad nadie dice todavía qué persona escribe»); un novato lo sigue.

## Hallazgos

**H1 · P1 · U-N2.5 L472-L477 (en el bloque).** La orden es `dotnet test … --no-build`, y la remisión a T-N3.6.1 sólo trae «las dos órdenes `docker run` y la variable». Quien la sigue al pie de la letra no compiló: la prueba no encuentra el `.dll` y falla. Línea 11: el paso trae su orden. **Dirección:** sumar antes `dotnet tool restore` y `dotnet build EJ-N3.15-Autor-Sin-Suplantacion.slnx` (`SALIDA.md` L67, sin `-v q -nologo`) y el `export ConnectionStrings__TramosPruebas=…` (L232), o cambiar la remisión por «las órdenes de T-N3.6.1, parte 4, hasta el `export`».

**H2 · P1 · `RG/`, README de EJ-N2.11 L32 y README de EJ-N3.15 L52 (fuera del capítulo).** Los dos dicen que la prueba de autor «se suma a» EJ-N2.11; el capítulo, con el despacho, dice que está en EJ-N3.15. El lector que abre la carpeta lee lo contrario. **Dirección (presidencia, antes del commit de `RG/`):** EJ-N2.11 L32: «…son de U-N3.6: la prueba está en EJ-N3.15»; EJ-N3.15 L52: quitar la primera frase o decir «La prueba de autor con identidad es la de este ejemplo (paso 6)».

**H3 · P2 · U-N2.5 L17 (apertura, fuera de la marca).** «…y al final la prueba de autor por vía (aquí)» ya no es cierto: la prueba vive en EJ-N3.15 y aquí se cita. **Dirección:** «…y al final la prueba de autor con identidad, en EJ-N3.15 (U-N3.6), que [T-N2.5.1](#t-n2-5-1), parte 4, cita». Es consecuencia directa del bloque: la presidencia decide si la aplica el aplicador o la 1234.

**H4 · P2 · U-N2.5 L546 (T-N2.5.1, parte 7, fuera de la marca).** «Fuentes» no lista EJ-N3.15, que la parte 4 cita con salida (G2). **Dirección:** «Repositorio de guías: `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/` (`README.md` y `SALIDA.md`, pasos 6 y 7)». Mismo alcance que H3.

**H5 · P3 · U-N2.5 L459 (en el bloque).** «suma a la API el ingreso de [U-N3.4]»: el ingreso con cookie es de U-N3.3 (EJ-N3.9); EJ-N3.11, del que EJ-N3.15 es copia, es de U-N3.4 y trae ingreso y niveles. **Dirección:** «suma a la API el ingreso y los niveles de EJ-N3.11 ([U-N3.3] y [U-N3.4]<!-- etapa 6 -->)».

**H6 · P3 · U-N2.5 L42 (en el bloque).** La cabecera da EJ-N3.15 sin estado y con la fecha. PL §5.1, «ejemplos que no son del tema»: **Dirección:** «EJ-N3.15 (E: ver [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->; la parte 4 cita su prueba de autor)».

**H7 · P3 · U-N2.5 L21, L42, L82, L459 (en el bloque).** Cuatro veces «la prueba está en EJ-N3.15», tres con «corrida el 2026-12-09, con `SALIDA.md`» (carta 026 §1, aparato repetido; líneas 6 y 8). **Dirección:** L21 en una frase: «La prueba de autor con identidad está en EJ-N3.15 ([U-N3.6]); la cita [T-N2.5.1], parte 4.» La fecha queda sólo en L459.

**H8 · P3 · U-N2.5 L459 (en el bloque).** EJ-N3.15 se cita con ruta y sin revisión (G2). **Dirección:** como U-N3.6 L25: «revisión `<rev>`<!-- etapa 6 -->».

**H9 · P3 · U-N2.5 L480 (en el bloque).** «las dos pruebas se ponen en rojo» es cierto, pero el paso 7 da 3 de 6: la tercera es la del contrato, que encuentra `Autor` en `AltaDeTramoRequest`. Enseña que el contrato también lo atrapa. **Dirección (opcional):** «…las dos pruebas se ponen en rojo, y también la que revisa que el contrato no tenga campo de autor».

**H10 · P3 · U-N2.5 L490 (parte 5, segunda pregunta, fuera de la marca).** Sin pista (línea 10), y su respuesta cambió con el bloque. **Dirección (1234):** «*Pista:* en la parte 4, la falla sin el disparador (QGIS) y "La prueba de autor con identidad, en EJ-N3.15" (la aplicación)».

**H11 · P3 · U-N3.6 L680 (fuera de la frase cambiada; preexistente).** `[U-N4.3](#u-n4-3)` sin `<!-- etapa 6 -->`: es del documento de N4 (PL §5.1). **Dirección (1234):** sumar la marca.

## Resumen

11 hallazgos: 0 P0, 2 P1 (H1 en el bloque; H2 en `RG/`, de la presidencia), 2 P2 fuera de la marca (H3 y H4, a decidir por la presidencia), 7 P3. El bloque de U-N3.6 L680 pasa sin cambios.
