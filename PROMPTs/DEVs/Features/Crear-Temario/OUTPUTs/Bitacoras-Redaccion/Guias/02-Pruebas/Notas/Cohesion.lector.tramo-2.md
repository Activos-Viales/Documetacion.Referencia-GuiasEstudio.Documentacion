# Cohesión · lector · 02-Pruebas, tramo 2 de 3 (U-N5.4, U-N5.5) · 2026-12-10

Antes: `TR` §1-§2, `PLAN` §4.2, `Aplicacion-Cruces.md`, `Pendientes-Presidencia-G2.md`. Sin editar.

| # | Tipo | Dónde | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | VOC | U-N5.5:L95, 153, 155, 617, 730, 798, 837, 897, 1028 | «`RG/Ejemplos/02-Pruebas/…`» | Son las únicas 9 de la guía (`grep -c 'RG/Ejemplos'`: 0 en los demás capítulos). Pasar a `Ejemplos/…` |
| 2 | NE | U-N5.5:L821 frente a L852 y L856 | «`TextoConMarcasTests` [es una unitaria]» y luego `TextoConMarcasTests.cs` → `class TextoMarcadoTests : BunitContext` | Una línea: el archivo tiene dos clases (EJ-N5.4 `SALIDA.md` L44 y L53) |
| 3 | PEND vigente | U-N5.5:L206-302, L357 | `E2EBase.cs` y su lectura, en T-N5.5.1 (42.969 c.) | Decisión 3 de la 1221: pasarlos a la parte 4 de T-N5.5.4 |
| 4 | PEND vigente | U-N5.4:L1310-1325 | falta la pregunta del H-4 | Pegar el texto de `U-N5.4.aplicacion-1221.md` L11 (decisión 2 de la 1221) |
| 5 | PEND vigente | U-N5.5:L22-33 | «`dotnet/sdk` … (EJ-N5.4)» | Sumar `postgis/postgis:18-3.7`, `playwright@1.62.0` y EJ-N5.11 (H-5) |
| 6 | PEND vigente | U-N5.4:L77, 604, 1385; U-N5.5:L46, 622, 803, 897 | «EJ-N3.15 (AC, construido, guía 1: ver …)», «EJ-N4.4 (E\*, corrido en la guía 1 el …)» | Marca única: `EJ-N3.15 (AC, guía 1)`, `EJ-N4.4 (E*, guía 1)`, `EJ-N6.11 (AC, complemento de Entorno)` |
| 7 | PEND vigente | U-N5.4:L117, L1425 | fila E1 sin HC-8 (L640 ya lo cita) | La línea con HC-8 como soporte (decisión 3 de la 1149) |
| 8 | PEND vigente | `Plantillas/Plantilla-Caso-De-Prueba.md`:L58; U-N5.4:L1353-1369 | sin «Origen» al lado de «Vista en rojo» | Sumar el campo en la plantilla y en TC-801 (decisión 4 de la 1221) |
| 9 | VOC | U-N5.4:L596 frente a U-N5.5:L37 | `PAN` «en la revisión `82b2fe1`» y luego «`19fa5b9`» | Una sola revisión de Lab-Documentos para la guía, o decir por qué hay dos. Hoy: U-N5.2, U-N5.6 y U-N5.7 citan 82b2fe1; U-N5.1 y U-N5.8, 19fa5b9 |
| 10 | REP/VOC | U-N5.4:L111; `Complemento-Mapas-Y-GIS/U-N9.3.md`:L526 | **Rol** y **SQLSTATE** «van al glosario común», definidos en los dos | Un dueño en el glosario; el otro remite |
| 11 | NE | U-N5.4:L1334, L1377 | «deja la ficha de los demás», «están en su ficha» | «ficha» no está definida: decir «la lista de casos de los Bloques (EJ-N5.13)» |
| 12 | NE | U-N5.4:L1351 | «`Plantilla-Caso-De-Prueba.md`, que se presenta en T-N5.6.1» | La usa antes de presentarla (`TR` §2). Una línea que diga qué es la plantilla |
| 13 | Corrida | U-N5.4:L1835; `RG`…`ConTestcontainers/BaseDeUnSoloUsoTests.cs` L12, L16 | «todavía dicen "sin corrida"» | Sincronizar en `RG/`: va a `COH/Corridas-Pendientes.md`. No es de la cohesión |
| 14 | PAR | T-N5.4.2 56.287 · T-N5.4.3 38.804 · T-N5.5.1 42.969 · T-N5.4.1 32.591 (medidos hoy) | archivos «completo» | Pueden remitir por ruta: U-N5.4:L1022-1140, `BaseDeLaPrueba.cs` de EJ-N5.13 (5.339 c.; L1020 ya lo resume); L1709-1790, la variante con Testcontainers (3.929); U-N5.5:L361-506, `compose.yaml` y `sistema.sh` (6.852; entraron por la carta 026, línea 3). No encontré paráfrasis entre capítulos. La falla provocada 1 se vuelve a explicar en L530, L1401 y L1876, pero en pocas líneas |
| 15 | REM | los dos capítulos | 49 `](#id)` únicos | `grep -rn 'id="<id>"' BR/Guias/ BR/01-Marco-De-Referencia/`: todos existen. Sin hallazgos |

Fuera de los comentarios, `grep -E 'quien pidió|del PO|SDD estándar|i9dev|BR/|CT/|PC:L|FPT|\bCDD\b'` no da ninguna coincidencia. Sólo aparece el `RG/` de la fila 1.

**Los tres más graves**
1. **Fila 2:** dos pasajes se contradicen sobre la misma clase, y el pasante no sabe cuál es la unitaria.
2. **Fila 1:** el pasante no conoce la sigla `RG/`, y en el repositorio publicado esas rutas no existen.
3. **Fila 3:** T-N5.5.1 sigue en 42.969 caracteres, con la espera del circuito fuera de su tema. Ya está decidido y sin aplicar.
