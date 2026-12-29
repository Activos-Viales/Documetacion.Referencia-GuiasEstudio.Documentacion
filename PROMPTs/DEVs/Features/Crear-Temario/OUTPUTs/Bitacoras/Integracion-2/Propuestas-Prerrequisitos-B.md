# Propuestas de prerrequisitos · lote B (filas 7, 8, 9 y 17) · 9/12, 02:1x · verificado en i9dev y en páginas abiertas hoy

## Fila 7 · Fase nueva G6-0 y pregunta por Ollama

- **Dato.** `TR-G6` §8 pide la tanda 0 (T-N12.3.5 y el montaje del servidor dentro de EJ-N12.25) «con la mesa de la guía 4 o antes». `ART:L1189` fija `ollama/ollama:0.40.11` y `qwen3.5:4b`, con recursos SIN VERIFICAR: la única corrida por `/v1` en CPU no respondió en 600 s. En i9dev sólo está la 0.32.0-rc0 del vecino. Docker Hub tiene la 0.40.11 (3,37 GB comprimida); el modelo pesa 4,0 GB (ollama.com/library/qwen3.5:4b).
- **G6-0** (~75 ktok, tope 94; 1 h; i9dev, sin GPU): T-N12.3.5 sola, como capítulo partido de PL 0.4 (~35); el montaje con su `SALIDA.md` (~25); la medida (~10) y el hilo (~5).
- **Medida (R2, R4).** La prueba de vida sola la pasa un servidor que después no contesta. La compuerta es la propuesta de T-N12.3.2 completa, con herramienta, por `/api/chat` y por `/v1`: 3 corridas en frío y en caliente, con 4 y 8 CPU; tiempo al primer token, total y pico de RAM.
- **Recurso a INFRA.** El turno del ejecutor (2 CPU, 4 GB) no alcanza: los pesos solos son 3,3 GB. Pido 8 CPU y 16 GB por 2 h [SIN MEDIR] y ~12 GB de disco.
- **Pregunta al PO (P-B1, vence 9/12 08:00, apertura de la 1152).** ¿Se trae `ollama/ollama:0.40.11` con `qwen3.5:4b` a i9dev, en contenedor propio, sólo CPU y con turno? Recomiendo que sí. Es una instalación: sin respuesta no se aplica y se vuelve a preguntar.
- **Dependencias.** G6-0 ← 1143 (hecha), 1216 y P-B1. Sin ciclo: G6-0 → 1152-b → 1154.

## Filas 7 y 8 · Partir la 1152 (recomendado)

- **1152-a, sin modelo** (~740): U-N11.2, U-N11.3 y U-N11.5, con EJ-N11.8, EJ-N11.9 y EJ-N11.13 a .15. Mismas dependencias que hoy.
- **1152-b, con modelo** (~755): EJ-N11.10 a .12, U-N11.1, U-N11.4, EJ-N11.16 y U-N11.6. ← 1152-a y G6-0.
- La 1153 pasa a depender de la 1152-a (`TR-G5` §8 sólo pide U-N11.2, U-N11.3 y `Plantilla-CLAUDE.md`); la 1154, de la 1152-b. No suma ktok: reparte los 1.495 (404 a 411 con las cifras por capítulo y ejemplo). Sin partir, la guía 5 esperaría a Ollama sin usarlo.

## Fila 8 · Proveedores y claves (pregunta al PO)

- **Dato.** La sesión no tiene variables de Gemini, Claude ni OpenAI. `ART:L1227`: EJ-N12.25 «corre con cliente guionado sin red, y las pruebas contra Gemini o Claude llevan categoría».
- **EJ-N11.11 sin clave.** El Agents SDK contra el `/v1` del servidor local, con `OpenAIChatCompletionsModel` y `set_tracing_disabled()`: «we use the Chat Completions API/model, because many LLM providers still do not support the Responses API» (https://openai.github.io/openai-agents-python/models/). SIN VERIFICAR hasta la sonda de la 1152-b; si falla, el código queda y su `SALIDA.md` va SIN VERIFICAR.
- **Pregunta (P-B2, vence 9/12 13:00, apertura de la 1154).**
  - (a) Sin claves: Ollama local y cliente guionado; Gemini y Claude, de las páginas oficiales, SIN VERIFICAR. Costo 0.
  - (b) Clave gratuita de Gemini (sin costo; sólo datos inventados, `ART:L1200`): verifica el segundo adaptador y da otra vía a EJ-N11.11.
  - (c) Clave de Claude por API, con el tope de gasto que fije el PO: verifica el tercero.
  - **Recomiendo (b) y (c). Si no contesta, rige (a)**, nada frena y se vuelve a preguntar antes de la 1163. Las claves van en un `.env` fuera del repo, modo 600. La de OpenAI no se pide.

## Fila 9 · Imágenes de Python y Node (decisión en el despacho)

- **Dato.** `ART:L1064` fija Python 3.13.18 y Node 26.14.0. Hay 3.12 y 22-alpine. Docker Hub tiene `python:3.13.18-slim` (43 MB) y `node:26.14.0-slim` (87 MB).
- **Propuesta.** Son las imágenes oficiales que ya se usan, con otra etiqueta: el despacho de la 1152-a las fija por etiqueta y digest, y la presidencia las trae con turno liviano. Si INFRA lee la etiqueta como software nuevo, entra en P-B1 y sólo esperan U-N11.5 y la 1152-b.

## Fila 17 · Asistente de EJ-N8.5, .7 y .8 (decisión en el despacho)

- **Dato.** `ART` no fija herramienta ni versión para la guía 5: nombra Claude Code y OpenCode (`ART:L1146`) y fija la 2.1.332 para la 4. `TR-G5` §9.4: el `SALIDA.md` registra herramienta, modelo, versión y fecha. El host tiene Claude Code 2.1.310.
- **Opciones.**
  1. Sin credencial nueva: la sesión la corre un agente aparte del flujo, que es Claude Code; el `SALIDA.md` dice 2.1.310, «sin interfaz interactiva».
  2. Sin credencial, con software nuevo: OpenCode contra el servidor local («without an account connection», https://opencode.ai/docs/providers/). Es pregunta al PO; calidad sin medir.
  3. Claude Code 2.1.332 en contenedor, con credencial: pregunta al PO.
- **Recomiendo la 1**, con compuerta (R2): el agente recibe sólo `spec.md` y la consigna; las respuestas del practicante se escriben antes, en un archivo ILUSTRATIVO; quien escribe el capítulo no redacta la sesión. Va en el costo de EJ-N8.7 y EJ-N8.8 (~25 cada uno). La 2, como contraste opcional si G6-0 mide tiempos útiles. Sin dependencias nuevas; 2.1.310 frente a 2.1.332 va a la cohesión.
