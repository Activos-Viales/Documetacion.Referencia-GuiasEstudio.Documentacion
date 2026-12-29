Método: mesa de escritura (carta 019 §2.3; despacho 1221, decisión 8, unidad 3; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: escritura de EJ-N5.11 en U-N5.5 (fase 1221). Voces: V-QA, V-EDM, V-ACA, V-NOV

# U-N5.5 · Escritura de EJ-N5.11 (fase 1221)

La nota de la 1149 no se tocó. Cambios, con Edit, sólo en los bloques de EJ-N5.11: cabecera de T-N5.5.1 (estado «AC, opcional, con `SALIDA.md`»); su bloque de la parte 4 (antes «A CONSTRUIR» y «verlo fallar» SIN VERIFICAR); «Fuentes» de T-N5.5.1 (EJ-N5.11 y dos páginas de Playwright que el bloque cita); la frase de T-N5.5.4, parte 2, que dejaba los datos a «su construcción».

**Caracteres** (`wc -m`, antes → después; apertura sin cambio): T-N5.5.1 16.841 → **31.330** · T-N5.5.4 17.201 → 17.442 · T-N5.5.2 16.055 · T-N5.5.3 11.790 · total 67.129 → 81.859.
**Señal a la presidencia (carta 026 §3, línea 13): T-N5.5.1 pasa de 30.000.** Motivo: las líneas 1 y 3 piden enteros el caso y su base (`E2EBase.cs`, ayudante del que depende la salida pegada). No se recortó para llegar a un número. Propuesta: pasar `E2EBase.cs` y su lectura a la parte 4 de T-N5.5.4 (≈ 4.500 caracteres; T-N5.5.1 quedaría en ≈ 27.000), su tema, como pide `PL` §5.1 para un ejemplo en dos secciones. No lo hice: la decisión 8 limita a reemplazar bloques.

**Lo que `PL` no resolvió.**
1. Estado de un AC ya corrido: se tomó «AC, …, con `SALIDA.md`», como EJ-N5.7 en U-N5.2.
2. `compose.yaml` y `sistema.sh` no van enteros: se leyeron como orquestación, no como «ayudantes de prueba» (línea 3); van con la tabla de servicios y la ruta. Si la revisión los pide enteros, la sección pasa de 37.000.
3. Las órdenes llevan `--env-file` como el README; la `SALIDA.md` las escribe sin él. El texto lo dice.

**Lo que marcó V-NOV y cómo quedó.** «Por qué la consulta va a la API»: se dice como concesión, con su límite (prueba la base, no la lista), y criterio de esta guía para volver a la pantalla. «Dos rojos»: se explica cuál es la falla provocada y cuál es estado compartido (catálogo de T-N5.5.4).

**Decisiones técnicas (se avisan).**
- Cita literal de Playwright, «Docker», «Remote Connection»: «ensure the Playwright version in your tests matches the version running in the Docker container». Servidor y cliente 1.62.0: cumple; imagen 1.62.1 con Chromium 1234 (`SALIDA.md`, paso 1).
- `Exact` y `Name` de `GetByRole`: referencia de `Page`; las dos, abiertas hoy.
- `.alta` es un localizador por clase: se declara y se remite a T-N5.5.4 (contrato = `data-testid`). Mismo selector que `Pantalla.cs`:27 de EJ-N4.10 (verificado).
- «La lista muestra datos de ejemplo»: verificado en `ListaDeTramos.razor` (`DatosDeEjemplo`, insignia «datos de ejemplo»).
- Sin la espera del circuito: SIN VERIFICAR, una vez.

**Para la presidencia (fuera de la decisión 8):** la tabla de versiones de la apertura no nombra `postgis/postgis:18-3.7` ni el servidor `playwright@1.62.0` (van en el bloque); EJ-N5.11 sigue fuera de `Ejemplos/README.md` y `Ejemplos.sln` (nota del ejecutor).
