# Cohesión · lector · guía 2, tramo 3 de 3 (U-N5.6, U-N5.7, U-N5.8) · 1163 · 2026-12-10

Leído como el pasante. REM: `grep -rln 'id="<id>"' BR/Guias/ BR/01-Marco-De-Referencia/` por cada `](#id)`: todas resuelven. V1 fuera de comentarios: 1. V2: 0.

| Tipo | Lugar | Cita | Propuesta |
| --- | --- | --- | --- |
| REM | U-N5.8:L180-L187, L369-L385, L394, L410-L411, L452; L26, L192, L216, L404 | `Un_tramo_sin_codigo_no_tiene_ruta`, «3 unitarias», «la tercera unitaria de T-N5.2.1, «la que pasa siempre»» | EJ-N5.7 tiene 2 pruebas en `RG/` y U-N5.2 ya no la nombra. Es G2-1 de `COH/Corridas-Pendientes.md`; A LA PRESIDENCIA en qué se apoya el falso verde |
| VOC | U-N5.6:L384 | «se vuelve a quien pidió» | V1. «se vuelve a quien escribió la historia», como en L440 y L512 |
| NE | U-N5.6:L75 / L1155, L1180 · L716, L1242 | «4 de aceptación» / «Total tests: 5», «102 resultados» · «101 pruebas» | «5 de aceptación»; «102» |
| NE | U-N5.6:L356-L358 / L363 | `--salida /tmp/B` / «Matriz: /trabajo/out/B/…» | Igualar la ruta, o decir por qué difiere |
| PAR | U-N5.8:L12 / U-N5.6:L592 | «revisada (…), integrada, y el sistema levanta desde cero» | Citar el texto de T-N5.6.3 o remitir |
| PAR | T-N5.7.2 (58.350): U-N5.7:L548-L731, L516-L546, L733-L750, L846-L885 | `Program.cs` con `Documentos`, `Archivos.cs` y dos `.csproj`, completos (12.700) | Queda `Registro.cs` (las reglas); el resto, por ruta en `RG/`. `Archivos.Filas` (L524-L528) es el `LeerFilas` de U-N5.6:L956-L960 |
| PAR | T-N5.6.4 (31.857): U-N5.6:L893-L1132 | `Program.cs` del informe, completo (11.100) | Quedan `Juzgar` y `Corresponde`; el resto, por ruta |
| PAR | T-N5.6.1 (43.545): U-N5.6:L159-L195 | el `.csproj`, completo | Queda el `ItemGroup` del `Link`; el resto, por ruta |
| REP | U-N5.7:L1228-L1260 / U-N1.6:L275, L353 | prueba `El_dominio_solo_usa_la_biblioteca_base_de_NET` y su rojo | Dueña T-N1.6.2: una línea y remitir |
| VOC | U-N5.7:L285, L1228 | «EJ-N4.14 (guía 1, ver…)», «EJ-N1.11 (guía 1, ver…)» | «(AC, guía 1)», como L230 y L1065 (decisión 1) |
| VOC | U-N5.8:L291 / U-N5.6:L73; U-N5.7:L91 | Lab-Documentos en `19fa5b9` / en `82b2fe1` | Una revisión para toda la guía (igual que en el tramo 1) |
| VOC | U-N5.7:L321, L383 / L260, L387 | «la pila del producto» / «la lista de historias» | «la lista priorizada» (`Marco-De-Referencia.md` L80, E7). En `RG/`: a Corridas-Pendientes, sin corrida |
| NE | U-N5.7:L384, L939 / L289, L360 | DEF-004 de «revisión cruzada» / «sale de una corrida… la vieron las pruebas» | Origen «prueba automática». En `RG/`, sin corrida |
| NE | U-N5.7:L158, L225 | `Informe-De-Aceptacion.md`, «corrida del 2026-12-09» | Es del 2026-12-10 (U-N5.6:L1179; `RG/` L10) |
| NE | U-N5.8:L89 | «Appium» | Glosar (y «ViewModel», tramo 1) |

## PEND (`Notas/Pendientes-Presidencia-G2.md`)

- 1149, «prueba» para el método: **vigente**. Cuando cambie U-N5.1, cambia también U-N5.6:L43 («En U-N5.1 se llamó «caso de prueba» al método»).
- 1149, secciones de más de 30.000: filas PAR.
- 1149, marca única: **vigente** (fila VOC).
- 1221 dec. 4, «Origen» en la plantilla: **vigente**. `Plantillas/Plantilla-Caso-De-Prueba.md` no lo tiene (L58, sólo «Vista en rojo»). Al sumarlo cambian U-N5.6:L409 («suma tres»), la tabla L411-L427 y U-N5.8:L406 y L444 («sin un campo para el origen»).
- 1221 dec. 5, E4 sin EJ-N5.13: **hecho** (U-N5.8:L86).
- 1328, **hecho** (`diff` vacío con `RG/` o el mismo valor): EJ-N5.9, TC-201 e informe con `d8f1763` (U-N5.6:L117, L1177); `Definicion-De-Terminado.md` literal; EJ-N5.14 paso 5 (U-N5.7:L1169-L1226); EJ-N5.10, guion §5 y comentarios de los `.psv`.
- 1397: nada da por verde ID-1 en I5 (`grep 'ID-1\|PdC\|I5'`: sólo U-N5.8:L96).

## Los tres más graves

1. U-N5.8 se apoya en una prueba que ya no está en `RG/` (G2-1) y en una «tercera unitaria» que U-N5.2 no tiene.
2. «quien pidió» en U-N5.6:L384: V1 en rojo.
3. T-N5.7.2: 12.700 caracteres de código de apoyo copiado entero; `LeerFilas` duplicado entre U-N5.6 y U-N5.7.
