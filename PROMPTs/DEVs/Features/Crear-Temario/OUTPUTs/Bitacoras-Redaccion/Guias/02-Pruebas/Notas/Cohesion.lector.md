# Cohesión · lector que une · 02-Pruebas · 1163 · 2026-12-10

Une `Notas/Cohesion.lector.tramo-1..3.md` (T1–T3). `5.x:L` = `U-N5.x.md:L`. U = visto al unir, con el capítulo abierto. REM: `grep -rn 'id="<id>"' BR/Guias/ BR/01-Marco-De-Referencia/` por cada `](#id)`: todas resuelven. V1 fuera de comentarios: 1 (5.6:L384). V2: 0.

| Tipo | Lugar | Cita | Propuesta |
|---|---|---|---|
| REP T1 | 5.1:L527-578; U-N1.9:L503-546 | órdenes y salidas de EJ-N1.17 en las dos guías | una copia, la otra remite (PRESIDENCIA) |
| REP T1 | 5.1:L486 / L578 | «dueña de la explicación» / «lo explica la guía 1» | se contradicen; dueña T-N5.1.4 (`PLAN` §4.2) |
| VOC T1-3 | 5.2:L311, L388, L483, L524; 5.3:L25, L86, L552 | «EJ-N3.3 (E, guía 1…)» y 5 más | son AC (U-N1.5:L24; U-N3.1:L154, L1022) |
| VOC T1-3 | 5.1:L25, L86, L460, L525; 5.4:L77, L604, L1385; 5.5:L46, L622, L803, L897; 5.7:L285, L1228 | «(AC… construido y corrido el…)», «(E\*, corrido en la guía 1…)», «(guía 1, ver…)» | marca única: «EJ-N3.15 (AC, guía 1)», «EJ-N4.4 (E\*, guía 1)», «EJ-N6.11 (AC, complemento de Entorno)», como 5.7:L230, L1065 (dec. 1; PEND 1149 vigente) |
| VOC T1-3+U | 19fa5b9: 5.1:L196, L665; 5.5:L37, L617, L1159; 5.8:L291 · 82b2fe1: 5.2:L306, L478, L522, L576; 5.3:L654; 5.4:L596; 5.6:L23, L73, L453, L563; 5.7:L91, L223, L1059, L1331 | Lab-Documentos en dos revisiones | una sola, o decir por qué |
| REM T1+U | 5.3:L18 | `docker run` en «U-N6.1» | U-N6.2, como 5.2:L16 y 5.5:L18 |
| NE T1 | 5.1:L145, L284 | «código… y salida en T-N5.2.1» | 5.2:L245 no los muestra: «sus casos se comentan» |
| VOC T1 | 5.3:L65 (5.2:L73, L195) | «**Falla provocada:**» definida tarde | definir en T-N5.2.1, parte 2 |
| PAR T1+U | SUT: 5.1:L213; 5.2:L36, L355; 5.3:L33 · `PAN`: 5.1:L43; 5.2:L42; 5.3:L41 · PPS: 5.1:L6; 5.2:L8; U: 5.4:L8; 5.6:L6; 5.7:L6; 5.8:L10 | glosas repetidas (PPS ×6) | una vez (U-N5.1) y al glosario |
| VOC T1+U | 5.2:L8, L17; 5.3:L8, L17; U: 5.4:L20, L610, L658; 5.5:L17, L556 | marco y `Caso-De-Estudio.md` §3.2 sin enlace | `#mr-…`/`#cde-historias`, como 5.6:L15, 5.7:L17 |
| PAR T1 | 5.3:L253-406 (T-N5.3.1, 45.984) | `AltaYConsultaTests.cs` completo, 15 pruebas; salida, 3 (L439-466) | queda `ApiConBase.cs` (L125); de éste, 3 pruebas y ruta; crítico pesa M4 |
| NE T1-3+U | MAUI 5.1:L10, L78; 5.2:L382 · ViewModel 5.1:L513 · Appium 5.8:L89 · «serie E2E» 5.1:L629 · «nivel 4» 5.2:L503 | sin glosa | ViewModel y Appium se definen en 5.5:L1041 (T-N5.5.3; 5.8:L89 ya enlaza): remitir; lo demás, media línea |
| NE+REM U | «definición de terminado»: 5.1:L12; 5.2:L4; 5.3:L4, L25, L41; 5.4:L8, L10; 5.5:L10; 5.8:L12 (T3: = 5.6:L592) | 0 enlaces a `t-n5-6-3` fuera de 5.6/5.7 | enlazar T-N5.6.3 (5.6:L567) en la 1.ª mención |
| NE U | 5.4:L1519, L1537; 5.5:L364 / 5.6:L799, L802, L813 | claves «FUERA del repositorio» / `.env` al lado | una regla; en `RG/`, Corridas-Pendientes |
| REP U | 5.4:L1643 / 5.5:L636-638 | base no lista / intermitencia | remitir a T-N5.5.4 |
| VOC T2 | 5.5:L95, 153, 155, 617, 730, 798, 837, 897, 1028 | «`RG/Ejemplos/…`» (0 en los demás) | `Ejemplos/…` |
| NE T2 | 5.5:L821 / L852, L856 | «`TextoConMarcasTests` [unitaria]» / `TextoMarcadoTests : BunitContext` | dos clases en el archivo (SALIDA EJ-N5.4 L44, L53) |
| PEND T2 | 5.5:L206-302, L357 | `E2EBase.cs` en T-N5.5.1 (42.969) | a T-N5.5.4, parte 4 (1221 dec. 3) |
| PEND T2 | 5.4:L1310-1325 | falta la pregunta del H-4 | `U-N5.4.aplicacion-1221.md` L11 (1221 dec. 2) |
| PEND T2 | 5.5:L22-33 | «`dotnet/sdk`… (EJ-N5.4)» | + `postgis/postgis:18-3.7`, `playwright@1.62.0`, EJ-N5.11 |
| PEND T2 | 5.4:L117, L1425 (L640) | E1 sin HC-8 | línea con HC-8 (1149 dec. 3) |
| PEND T2-3 | `Plantillas/Plantilla-Caso-De-Prueba.md`:L58; 5.4:L1353-1369; 5.6:L409, L411-427; 5.8:L406, L444 | sin «Origen» | sumarlo (1221 dec. 4) |
| REP T2 | 5.4:L111; `Complemento-Mapas-Y-GIS/U-N9.3.md`:L526 | Rol y SQLSTATE en los dos | un dueño en el glosario |
| NE T2 | 5.4:L1334, L1377 · L1351 | «ficha» · plantilla antes de T-N5.6.1 | «lista de casos de los Bloques» · qué es |
| Corrida T2 | 5.4:L1835; `BaseDeUnSoloUsoTests.cs` L12, L16 | «sin corrida» | Corridas-Pendientes |
| PAR T2 | 5.4:L1022-1140 (5.339), L1709-1790 (3.929); 5.5:L361-506 (6.852) | completos en T-N5.4.2 56.287, T-N5.4.3 38.804, T-N5.5.1; T-N5.4.1 32.591 | por ruta (L1020 resume); falla 1 vuelve en 5.4:L530, L1401, L1876 (breve) |
| REM T3 | 5.8:L180-187, L369-385, L394, L410-411, L452; L26, L192, L216, L404 | «la tercera unitaria… la que pasa siempre» | EJ-N5.7 tiene 2 y 5.2 no la nombra: G2-1; PRESIDENCIA |
| VOC T3 | 5.6:L384 | «quien pidió» (V1) | «quien escribió la historia» (L440, L512) |
| NE T3 | 5.6:L75 / L1155, L1180 · L716, L1242 | «4 de aceptación» / 5 · «101» / 102 | 5; 102 |
| NE T3 | 5.6:L356-358 / L363 | `/tmp/B` / `/trabajo/out/B/` | igualar o explicar |
| PAR T3 | 5.7:L548-731, L516-546, L733-750, L846-885 (T-N5.7.2, 58.350) · 5.7:L524-528 = 5.6:L956-960 | 12.700 de apoyo · `LeerFilas` dos veces | queda `Registro.cs`; por ruta |
| PAR T3 | 5.6:L893-1132 (T-N5.6.4) · L159-195 (T-N5.6.1) | `Program.cs` · `.csproj` completos | quedan `Juzgar`, `Corresponde` · el `Link` |
| REP T3 | 5.7:L1228-1260; U-N1.6:L275, L353 | `El_dominio_solo_usa_la_biblioteca_base_de_NET` | dueña T-N1.6.2 |
| VOC T3 | 5.7:L321, L383 / L260, L387 | «pila del producto» / «lista de historias» | «lista priorizada» (marco L80) |
| NE T3 | 5.7:L384, L939 / L289, L360 · L158, L225 | DEF-004 origen · «2026-12-09» | «prueba automática» · 12-10 (5.6:L1179; `RG` L10) |

**PEND** — vigentes: rótulos T-N5.1.3 (5.1:L356-370); «prueba» y no «caso» (5.1:L37, L62; 5.6:L43). Hechos: T-N5.2.2 en orden (5.2:L323-357); E4 sin EJ-N5.13 (5.8:L86); 1328 (5.6:L117, L1177; 5.7:L1169-1226). Ya no aplica: EJ-N5.7 «A CONSTRUIR» (5.1:L25). 1397: `grep 'ID-1\|PdC\|I5'`, sólo 5.8:L96, nada en verde.

**Los tres más graves:** 1) 5.8 se apoya en una prueba que no está (G2-1). 2) Dos dueños contradictorios de EJ-N1.17 (5.1:L486/L578). 3) Claves fuera del repo (5.4, 5.5) y dentro (5.6).
