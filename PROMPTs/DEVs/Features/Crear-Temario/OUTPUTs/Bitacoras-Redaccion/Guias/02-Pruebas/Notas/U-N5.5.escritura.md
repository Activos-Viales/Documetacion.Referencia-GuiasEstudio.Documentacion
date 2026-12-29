Método: mesa de escritura (carta 019 §2.3; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: escritura de U-N5.5 (fase 1149). Voces: V-QA, V-EDM, V-ACA, V-NOV

# U-N5.5 · Escritura

**Caracteres** (`wc -m`): apertura 5.174 · T-N5.5.1 16.147 · T-N5.5.4 16.339 · T-N5.5.2 15.862 · T-N5.5.3 11.130 · total 64.652. Todas dentro de 11.000-26.000; ninguna con cinco definiciones (T-N5.5.4 junta aserción y testigo en «esperar por condición»: 4 bloques).

**Lo que `PL` no resolvió.**
1. El estado de un ejemplo de la guía 1 corrido con `SALIDA.md`: se escribe «AC con `SALIDA.md`» (EJ-N4.10), porque la guía 1 lo deja AC.
2. La suite Appium del laboratorio no tiene id en `ART`: va en T-N5.5.3 como «la suite Appium del mismo laboratorio (E)», con ruta y salidas, sin inventar id. Que la presidencia decida si es parte de EJ-N5.5 o pide id (errata).
3. Siglas `E2G`, `PAN`, `TUA`, `PIP`, `LE`: se explican en la apertura; las anclas van por sección del documento público, no por línea de la bitácora.

**Decisiones técnicas (se avisan).**
- T-N5.5.2 enseña bUnit también con EJ-N4.10 (`FlujoDelAltaTests`, `Pantalla.cs`, falla 1), porque la guía 1 remite a T-N5.5.2 «cómo se escribe una prueba con bUnit» (U-N4.2:L758, U-N4.4, U-N4.6, U-N4.10). Sede sigue siendo EJ-N5.4.
- T-N5.5.4 cita EJ-N4.4 (corrida en Chromium, bloque 3) como evidencia de que un clic sin circuito no deja rastro.
- Localizador accesible: el laboratorio usa sólo `data-testid`; se adopta como criterio de esta guía «rol y nombre primero» (Playwright, «Locators», 2026-12-09) y se declara que `LE@59399ba` no lo usa.
- EJ-N5.3: sus salidas (22/22, 2026-09-12) son anteriores a `946d023`; la corrida en `59399ba` queda SIN VERIFICAR. No hay ninguna salida con un caso E2E en rojo: «verlo fallar» en E2E queda SIN VERIFICAR hasta EJ-N5.11 (1221).
- Las anclas de `E2G` por línea (L623-L836 del trazado) no se usaron: las líneas del código que cita `E2G` no coinciden con `59399ba` (`MainLayout.razor` L47 en `E2G`, L22 en el clon). Se citan las líneas medidas en `59399ba` y `1f02f40`.
- Fechas de nuget.org de Microsoft.NET.Test.Sdk 17.14.0 (2025-05-20), NUnit3TestAdapter 5.0.0 (2025-02-07), Playwright.NUnit 1.62.0 (2026-08-11) y bunit 2.15.2 (2026-11-10): API de registro, 2026-12-09. El resto, de la sonda.
- Plantillas comentadas (T-N5.5.1 y T-N5.5.2): ILUSTRATIVAS, sin corrida.

**Lo que marcó V-NOV y cómo quedó.** «E2E», «circuito», «contexto de navegador», «localizador», «testigo», «marcado», «ViewModel», «árbol de accesibilidad», «driver», `AutomationId`: glosados en su primer uso. «Promesa del acto» frente a «del recurso»: un ejemplo de cada una. «Flaky»: glosado como intermitente. Queda declarado: MAUI y MVVM se remiten a U-N4.8 sin explicar.

**Para `sdk_validado`:** SDK 10.0.403 (EJ-N5.4, 2026-12-09); Playwright `v1.62.1-noble` y SDK 10.0.400 en el registro de `E2G` §9.1 (2026-08-23); el SDK de los logs del 2026-09-12, SIN VERIFICAR; Appium.WebDriver 8.0.0 en un teléfono Android (2026-09-13).
