Método: mesa de revisión (carta 019 §2.4; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: revisión de U-N5.5 (fase 1149). Voces: revisor QA/.NET que no escribió, V-EDL, V-NOV

# U-N5.5 · Revisión

**Contraste hecho.** Citas abiertas y cotejadas: `E2G` (§1.1, §1.4, §4.2, §5.1-§5.4, §6.4, §7.2, §7.3, §7.6, §7.10, §9.2, §9.3), `Del-Requerimiento-Al-Caso.md` §6.1/§6.3, `Mapa-Del-Conjunto.md`:L94, `PAN` §3.3 y §9, `PIP` §5.5/§7.1, `TUA` §6.3/§7.1 (`LD@19fa5b9`); código de `LE@59399ba` y `LE@1f02f40` (líneas citadas, coinciden); `SALIDA.md` de EJ-N5.4, EJ-N4.10 y EJ-N4.4; logs de `evidencia/` de `LE`; Playwright «Locators» y bunit.dev (abiertas hoy: las citas inglesas son literales). `VIS`: `LE/` y `LD/` públicos. **Sin P0:** ninguna fuente privada ni host, y los ejemplos que se dan por corridos tienen salida.

**G1:** pasa (anclas, cabeceras, siete partes, siete filas, «Pregunta: la de…» en T-N5.5.2 y T-N5.5.3), salvo H-2 y H-8. **G2:** pasa, salvo H-1, H-3, H-4 y H-12. **G4** (lectura crítica, umbral PROPUESTA; no aprueba ni rechaza): las preguntas identifican; la de «esperar por condición» (L244) contiene «espero» y discrimina poco frente a la del testigo.

## Hallazgos

**H-1 · P1 · L95-L97, L144, L10.** EJ-N5.3 sólo tiene salidas del 2026-09-12, anteriores a `946d023`, y ningún E2E del capítulo se vio en rojo: la evaluación de la unidad («falla si la promesa no se cumple») queda sin evidencia. *Dirección:* **pendiente de corrida** para la presidencia: EJ-N5.3 como un Er, en una copia `git archive 59399ba`, con `scripts/pruebas.sh chromium` (imagen `v1.62.1-noble`, ya autorizada) y una falla provocada (p. ej., el texto esperado del aviso); carpeta `EJ02/EJ-N5.3-…/` con `README.md` y `SALIDA.md`, anotando el SDK que baja el script (`--channel 10.0`, no fijo). Después, quitar los dos SIN VERIFICAR. (La sonda §3 deja a la presidencia la vuelta de EJ-N5.11 a esta fase.)

**H-2 · P1 · L8, L648, L650.** Contra `MR` §3: C2 con MAUI es «Sólo en X», y la captura móvil del caso es E5 (U-N4.8, guía 1, «E5 · C2»). El texto pone el móvil en el alta del tramo (E1) y deja E5 «No aplica aquí… guía 7». *Dirección:* fila E1: en el caso, E1 es sólo web; el ABM móvil del laboratorio ilustra la técnica. Fila E5: aplica a la pantalla de un toque de [U-N4.8], y la guía 7 lo aplica a UICascaron. Apertura: «el móvil, MAUI, que en el caso es la captura sin conexión (E5, extensión)». Que la cabecera de T-N5.5.3 lleve E5 lo decide la presidencia (TR dice E1 · C2).

**H-3 · P2 · L330-L333.** La orden para correr un caso solo no sale de ninguna `SALIDA.md` (línea 11 de la carta 026) y supone el SDK en el host, contra L52. `E2G` §7.10 trae `dotnet test --filter "…"`; el texto le suma ruta y `--settings`. *Dirección:* la orden literal de `E2G` §7.10, con «en una máquina con el SDK 10» y SIN VERIFICAR, o capturarla en la corrida de H-1.

**H-4 · P2 · L144.** EJ-N5.11 fija `RN99990040` sin la precondición de HC-2 («no está usado»). En EJ-N4.10, `AltaContraLaApiTests` lo da de alta y la prueba siguiente espera «Ya existe…»: la segunda corrida choca. Choca también con L267 («cada corrida tiene su tramo»). Además, «Tramo RN99990040 guardado.» sale de EJ-N4.10 (pasos 4 y 9), no de un E2E. *Dirección:* «el código de HC-2, sin usar, o uno único por corrida: lo decide su construcción», y citar de dónde sale el literal.

**H-5 · P2 · L680.** «La lógica vive en capas que no dependen de MAUI» oculta el mecanismo: el proyecto de pruebas compila como archivos enlazados las carpetas `Domain/`, `Application/`, `Infrastructure/` y `Presentation/` de la app (`MovilidadUrbana.MAUI.Tests.csproj`:L24-27; `TUA` §7.1, que da también las dos salidas de Microsoft). El novato no lo puede reproducir. *Dirección:* una frase y la línea `<Compile Include=… LinkBase=…>`.

**H-6 · P2 · L242, L353.** `ART`:L912 pide «localizadores accesibles», y el único código con `GetByRole` es la fila «Bueno», sin corrida. *Dirección:* marcar ILUSTRATIVO las tablas malo/bueno con código (una vez por tabla) y anotar para EJ-N5.11 que «Guardar» se busque por rol.

**H-7 · P3 · L379.** Se perdió el calificativo de `E2G` §7.6: `--disable-dev-shm-usage` o más `--shm-size`, «medido innecesario a esta escala» (`PL` §7).

**H-8 · P3 · L214, L46, L394, L621.** Estados fuera del vocabulario de `PL` §5.1: EJ-N4.4 va «E\*» y ya tiene `SALIDA.md`; «AC con `SALIDA.md`»; una suite Appium sin id. *Dirección:* la suite, como tramo de EJ-N5.5 (`PL` M2: «EJ-N5.5 (E: ViewModel; E: suite Appium, 2026-09-13)»). Para la guía 1, una sola etiqueta, que decide la presidencia.

**H-9 · P3 · V-NOV.** Sin glosa en su primer uso: DOM (L320), middleware y cookie (L255, L261; en Spring, un filtro), CI y runner (L372, L376), *workload* (L680).

**H-10 · P3 · L467-L479, L482, L504.** La salida de EJ-N5.4 está recortada sin «…» entre las líneas 128 y 130 de su `SALIDA.md`. `Click()` se ancla en `PanelTests.cs`:27-29, pero está en L62 y L77. El fragmento de `FlujoDelAltaTests` cierra sin llave: rotularlo «(fragmento)».

**H-11 · P3 · L324, L46.** Ausencia sin búsqueda declarada (carta 019 §6): decir que en `evidencia/` de `59399ba` sólo Hola Mundo y Login tienen corridas repetidas (`testigo-de-hidratacion/corrida.log`, `unificacion/*-3-corridas.log`). La cabecera de T-N5.5.1 dice «E1» y la parte 3 le da contenido a E2, E4 y E7: alinear.

**H-12 · P3 · L22-L31, Fuentes.** NUnit, NUnit3TestAdapter, NUnit.Analyzers, Microsoft.NET.Test.Sdk y coverlet.collector no traen fuente oficial (G2: «fuente oficial y fecha»). *Dirección:* sumar su URL de nuget.org en una sola línea de «Fuentes».
