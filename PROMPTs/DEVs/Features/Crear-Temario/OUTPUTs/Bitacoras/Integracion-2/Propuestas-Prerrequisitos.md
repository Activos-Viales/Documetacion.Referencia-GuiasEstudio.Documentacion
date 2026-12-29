# Propuestas para los prerrequisitos de la escritura (tarea 189) · síntesis del 9/12

Cruce de las propuestas A, B y C con el barrido y las fechas de INFRA. Las filas 1 y 4 ya son la 1214 y la 1216. Estimados por tarifa, sin medir.

## 1. Fases nuevas o partidas

| Fase | Contenido | ktok | Tope | h | Cómputo | Depende de |
|---|---|---|---|---|---|---|
| **G6-0** (nueva) | Guía 6, tanda 0: T-N12.3.5 y el montaje del servidor Ollama local en EJ-N12.25, medido en CPU | 75 | 94 | 1,0 | i9dev, sin GPU; 8 CPU, 16 GB, 2 h [SIN MEDIR]; `ollama/ollama:0.40.11` y `qwen3.5:4b` | 1143, 1216, P-1 |
| **1152 → 1152-a** | Guía 4 sin modelo: U-N11.1 (T-N11.1.1 con hueco), U-N11.2, U-N11.3, U-N11.5; EJ-N11.8, .9, .13 a .15 | 825 | 1.032 | 0,5 | i9dev; `python:3.13.18-slim`, `node:26.14.0-slim` | las de hoy |
| **1152-b** (nueva) | Guía 4 con modelo: EJ-N11.10 a .12, hueco de T-N11.1.1, U-N11.4, EJ-N11.16, U-N11.6 | 670 | 838 | 0,5 | i9dev; servidor de G6-0 | 1152, G6-0 |
| **1149 → G2-a** | Guía 2, olas A y B: U-N5.1 a U-N5.7; T-N5.4.2 con hueco para EJ-N5.13 | 1.510 | 1.888 | 1,0 | sin cambios | las de hoy |
| **G2-b** (nueva) | Guía 2, ola C: U-N5.8, EJ-N5.12 (parte de CI), EJ-N5.13, parte 4 de T-N5.4.2 | 200 | 250 | 0,75 | i9dev, ~0,3 CPU-h; sdk 10.0.403 y postgis 18-3.7 | 1149, 1150 |
| **G7-a-emu** (nueva) | Captura en emulador de EJ-N13.7 y EJ-N13.9; costo SIN MEDIR | 85 | 107 | 1,5 | hpdev, perfil kvm, emu-slot, `android-emu:local`; build en i9dev con `fc-demo-build` | 1185, 1189 |

Dependencias que cambian: 1153 ← 1151, 1152, G2-b · 1154 ← 1151, 1152-b (sale 1152) · 1161 ← 1151, G2-b · 1155 suma G7-a-emu. Sin ciclos: 1149 → 1150 → G2-b → 1153; G6-0 → 1152-b → 1154.

Estimados que cambian: 1148, 440 → 465 · 1155, 1.095 → 1.065 (−85 del emulador, +55 de EJ-N13.14) · 1180, 600 → 545, sin EJ-N13.14 en su nombre · 1165, 60 → 70. Neto: +140.

Cruces resueltos por la síntesis:
- U-N11.1 va en la 1152-a con hueco, no en la b: TR-G4 §8 encadena U-N11.1 → U-N11.2 → U-N11.3, y TR-G5 las pide «con su prerrequisito U-N11.1». De ahí los 825 y 670.
- 1155 ← G7-a-emu, que puede correr ya. Sin turno kvm a las 11:45, pasa a 1163 ← G7-a-emu, que escribe U-N13.5 y U-N13.6 (regla 12).
- Si la 1154 ya contaba la sección y el montaje de G6-0 (60), se le restan.

## 2. En el despacho de cada fase

- **1144 a 1155, revisión:** G4 es lectura crítica, «umbral PROPUESTA (PP-2)»; no aprueba ni rechaza.
- **1145 (03:15):** sonda de EPSG:5347 al sembrar EJ-N2.10 (`ST_Length` transformado contra `geography`). El tramo de EJ-N6.6 (-58,4°) cae en la faja 6 (5348): mover la semilla o mostrar la diferencia medida. P-14 queda como ADR abierto en U-N1.7 (1144).
- **1146 (03:15):** restore y build de EJ-N3.6 con Scalar.AspNetCore 3.4.4 y NetTopologySuite 2.6.0 (igual a la transitiva), sin NU1605 ni NU1608; al props raíz cuando lo suelte la 1213.
- **1147 (05:00):** `node@sha256:1314fb30…` (22.23.5); `package.json` con versiones exactas (esbuild 0.28.2, typescript 7.0.2, leaflet 1.9.4, bootstrap 5.3.9, @types/node de la línea 22), `npm ci` y bundle.
- **1148 (08:00):** primera parte de EJ-N6.11: `compose.yaml` sólo con `db` (volumen `guias-`, healthcheck, esquema y cuentas) y `SALIDA.md`. Sin respuesta de INFRA, cada servicio va con su `docker run` con turno. La 1157 lo reusa, no lo reescribe.
- **1152-a (08:00):** imágenes por digest y paquetes con versión exacta. Confirmar que EJ-N11.9 no pide corrida con modelo; si la pide, pasa a la b. El ancla `#t-n12-3-5` se verifica en la b.
- **1152-b:** sonda de EJ-N11.11, el Agents SDK contra el `/v1` local con `OpenAIChatCompletionsModel` y `set_tracing_disabled()`; si falla, `SALIDA.md` SIN VERIFICAR con BLOQUEO.
- **1149 (09:15):** sonda ≤ 0,3 h: versiones de NUnit.Analyzers y coverlet.collector; restore con Microsoft.Playwright.NUnit 1.62.1 y, si no existe, EJ-N5.11 pasa a G2-b. T-N5.4.3 lleva la variante Testcontainers compilada, declarada sin corrida.
- **1150 (10:30):** EJ-N6.15 con `ci.yml` y `ci.sh`, un verde y un rojo provocado; la corrida en GitHub se captura en la 1165. Contraste de T-N6.6.1: `docs-guard.yml` de Lab-Documentos, público; reponer EJ-N6.2 lo decide la presidencia (la carta 019 §5 no lo devuelve a U-N6.1). QGIS, con P-2: rc 0, PNG que no sea de un color y SQL con autor y fecha; sin OK, plan B (`.qgs` y SQL).
- **1151 (11:45):** `mapa-simple.bmp` a PNG con el PIL del host, sin push. V-COO copia los nombres literales de LC-00 a este despacho y al de la 1153. EJ-N7.5 pasa a A CONSTRUIR chico desde `Caso-De-Estudio.md`; errata al expediente 0002.
- **1155 (11:45):** props anidado en `07-Movil/` y feed local de la etiqueta v0.1.2, sin credencial; EJ-N13.14 se construye aquí.
- **1153 (13:00):** las sesiones de EJ-N8.5, .7 y .8 las corre un agente aparte con la herramienta de la casa (versión 2.1.310 en `SALIDA.md`). Compuerta: recibe sólo `spec.md` y la consigna, las respuestas del practicante se escriben antes y el capítulo copia la sesión, no la redacta. La tanda 3 completa la matriz de EJ-N5.12.
- **1154:** completa U-N12.3 sin reescribir T-N12.3.5.

## 3. Preguntas y pedidos

**A quien pidió (y a Mi-Claudia), una por mensaje:**
- **P-1 · vence 9/12 08:00.** ¿Se trae a i9dev `ollama/ollama:0.40.11` con `qwen3.5:4b`, en contenedor propio, en CPU y con turno, sin tocar el del vecino? Recomendación: sí, lo fija el temario 2.1. Sin respuesta no se aplica: esperan G6-0, 1152-b y 1154.
- **P-2 · 10:30.** ¿Se trae `qgis/qgis:3.44.16-noble` (0,92 GB; publicador [SIN VERIFICAR])? Recomendación: sí, por digest. Sin respuesta: plan B y se repite.
- **P-3 · 11:30.** ¿Se trae `testcontainers/ryuk` para la variante opcional de T-N5.4.3? Recomendación: sí, sólo para esa corrida. Sin respuesta: sin corrida, y se repite antes de la 1163.
- **P-4 · 13:00.** Proveedores de EJ-N11.11 y EJ-N12.25: (a) sin claves; (b) clave gratuita de Gemini, sólo con datos inventados; (c) clave de Claude con tope. Recomendación: (b) y (c), en `.env` fuera del repo o archivo de modo 600. Sin respuesta rige (a) y se repite antes de la 1163.
- **P-5 · con la 1162.** ¿Dos o tres pasantes rinden la prueba de identificación para fijar el umbral de G4? Recomendación: sí, partiendo de «la crítica completa y 3 de 4».
- **Aviso por regla 9, vence 13:00:** el asistente de la guía 5 (despacho de la 1153).

**A INFRA, un [RECURSO] antes de las 08:00:** la parte 1; cómo va con turno un `compose up`, una red `guias-*` de 2 a 4 contenedores y el socket de Docker para Testcontainers; si las imágenes de Python 3.13.18, Node 26.14.0 y 22.23.5, `dotnet/aspnet:10.0.x` (EJ-N6.10) y `playwright/dotnet` son imagen ya usada o pregunta (en ese caso se suman a P-1); el turno de G6-0 y si su volumen se conserva hasta la 1154; turno kvm en hpdev, 1,5 h, antes de las 11:45.

**A UICascaron, una consulta registrada:** cargar la fase de los conocimientos de MAUI y Blazor WebAssembly, que INFRA ata a la 1180; dos archivos públicos en `Conocimientos/`; la receta del emulador. Si no llegan, se cita KUIC (P-N13.3).
