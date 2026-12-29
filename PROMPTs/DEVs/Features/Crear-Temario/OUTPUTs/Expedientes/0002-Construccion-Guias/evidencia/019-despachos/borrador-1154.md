# Despacho de la fase 1154 (anexo de la carta 019) — G6, la guía 6 (BORRADOR, carta 030)

- Pieza: 06-Capa-IA. TR = BR/Guias/06-Capa-IA/Trazado.md (TR-G6). Nueve capítulos: U-N12.1, U-N12.2, U-N12.9, U-N12.3, U-N12.4 a U-N12.8. Es la última fase de la pieza: escribe también `BR/Guias/06-Capa-IA/00-Frontmatter.md` (carta 019 §3; TR §7).
- **Ya escrito, que la fase usa:** T-N12.3.5 y T-N12.3.6 en BR/Guias/06-Capa-IA/U-N12.3.md y el servidor de RG/Ejemplos/06-Capa-IA/EJ-N12.25-Tres-Proveedores/servidor-local/ (1219); la guía 1 que pide TR §8 (BR/Guias/01-Arquitectura-NET-Clean/), con EJ-N4.19 y EJ-N4.20 (RG/Ejemplos/01-Clean/); U-N6.2 (BR/Guias/Complemento-Entorno/). Llegan por dependencia: U-N5.2 y U-N5.3 (1149), U-N7.3 (1151), U-N11.1, U-N11.2, T-N11.3.3 y U-N11.6 (1152, 1220), U-N6.5 (1148). Lo que falte se remite por id, sin escribirlo.
- **U-N12.3 sin reescribir T-N12.3.5 ni T-N12.3.6.** Su mesa escribe la apertura (`##`) y T-N12.3.1 a T-N12.3.4 y las inserta con Edit antes de `<a id="t-n12-3-5">`, en lugar del comentario de la línea 1; desde esa ancla nadie edita (excepción a la regla 2 de la carta 019). La apertura presenta las dos secciones; lo que la revisión vea en ellas va a sus notas. Las notas de la 1219 quedan; las nuevas, en `Notas/U-N12.3.<rol>.1154.md`.
- Archivos: BR/Guias/06-Capa-IA/U-N12.k.md, uno por capítulo; notas en Notas/. Plantilla: PL 0.4, con la carta 019 §5. Voces: las de TR (V-CAI, V-EDM, V-ACA, UX y V-NOV).
- **Orden (TR §8), que hace cumplir el workflow entre ejecutores:**
  1. en paralelo: U-N12.1 (EJ-N12.20), U-N12.2 (EJ-N12.21), U-N12.4;
  2. cuando termina EJ-N12.20: U-N12.3 (EJ-N12.25) y U-N12.5 (EJ-N12.22). Cuando termina EJ-N12.21: U-N12.9 (EJ-N12.26 sin modelo) y U-N12.6 (EJ-N12.23 sin modelo);
  3. cuando termina EJ-N12.22: U-N12.7 (EJ-N12.24). Cuando termina EJ-N12.25: las corridas con modelo de EJ-N12.26 y EJ-N12.23, **en serie**, con el mismo compose;
  4. al final, U-N12.8 (EJ-N12.I).

  Cada escritura sigue a su ejecutor, y cada revisión a su escritura.
- **Ejemplos y quién los construye** (carpetas de TR §3, en RG/Ejemplos/06-Capa-IA/):
  - U-N12.1: EJ-N12.2 (E, AIX/02), EJ-N12.18 (E, GIA/Demos/MovilidadUrbana.Asistente/); EJ-N12.20 (AC, `EJ-N12.20-Puerto-Extractor/`);
  - U-N12.2: EJ-N12.19 (Er, LE@1f02f40); EJ-N12.21 (AC sin código, `EJ-N12.21-Diseno-Conversacional/`, con `Plantilla-Mapa-Conversacional.md`);
  - U-N12.9: EJ-N12.26 (AC, `EJ-N12.26-Consola-Panel/`): la consola sobre EJ-N4.19 y EJ-N4.20, con respuestas fijas, una prueba de componente (bunit 2.15.2) y una captura (Playwright) por estado, a 1280 y 390 px; después, con el adaptador de EJ-N12.25;
  - U-N12.3: EJ-N12.1, EJ-N12.3, EJ-N12.4 (E, AIX/01, 03, 04); EJ-N12.25 (AC): los tres proveedores al lado de `servidor-local/`, sobre el puerto de EJ-N12.20, sin tocar lo que está;
  - U-N12.4: EJ-N12.5 a EJ-N12.7 (E, AIX/05 a 07); T-N12.4.1 sin ejemplo;
  - U-N12.5: EJ-N12.9, EJ-N12.10 (E); EJ-N12.22 (AC, `EJ-N12.22-Herramientas-Con-Aprobacion/`); de lectura, EJ-N12.8, EJ-N12.11 a .14 y EJ-N12.18. T-N12.5.2 sin MCP (TR §9, hallazgo 2);
  - U-N12.6: EJ-N12.15 (E); EJ-N12.23 (AC, `EJ-N12.23-Bateria-Vial/`, con `Plantilla-Bateria-De-Aceptacion.md`);
  - U-N12.7: EJ-N12.16, EJ-N12.17 (E); EJ-N12.24 (AC sin código, `EJ-N12.24-Riesgo-Y-ADR/`, con `Plantilla-Ficha-De-Riesgo.md` y `Plantilla-ADR.md`); OWASP y las condiciones de AI Studio se releen con fecha;
  - U-N12.8: EJ-N12.I (AC, `EJ-N12.I-Asistente-Inspeccion/`): parte de ID-1 sin copiarla y deja sólo el delta, con la consola.

  Cada AC lo construye el ejecutor de su capítulo. Los E se citan en LD/ @ 19fa5b9; su README registra la corrida con modelo, y sin salida registrada se corre sólo `dotnet test --filter "Category!=LLM"`. Datos inventados, ILUSTRATIVOS.
- **El servidor Ollama local** es el de la 1219: `docker compose -p guias-ia up -d` desde `servidor-local/`, API en `http://127.0.0.1:11435`; `qwen3.5:4b` ya está en `guias-ia-modelos` y no se descarga otro. Se respeta lo medido: unos 4 tokens por segundo, un pedido por vez, razonamiento limitado en cada llamada, prompts cortos y tope de tokens. Los ejemplos llegan al gateway por la red del compose o por `host.docker.internal`.
- **Proveedores (P-4), las dos ramas:**
  - sin respuesta (rige a las 13:00, plan B): cliente guionado sin red y servidor Ollama local. Los adaptadores de Gemini y Claude compilan y sus pruebas llevan categoría; no corren, y su `SALIDA.md` dice SIN VERIFICAR, sin pedir clave;
  - con (b) o (c): la clave va en un `.env` fuera de RG/, de modo 600; a Gemini sólo van datos inventados; el aviso de T-N12.7.2 abre el `README.md` de EJ-N12.25.
- **Imágenes,** en i9dev: `mcr.microsoft.com/dotnet/sdk:10.0.403`, `mcr.microsoft.com/dotnet/aspnet:10.0.14`, `postgis/postgis:18-3.7`, `mcr.microsoft.com/playwright:v1.62.1-noble`, `ollama/ollama:0.40.11` y `nginx:1.27.5-alpine`; `ghcr.io/open-webui/open-webui:v0.10.2` sólo con `Notas/P-6.estado.md` en APROBADA. Ninguna otra. Paquetes, los de RG/Directory.Packages.props: `Microsoft.Extensions.AI` 10.11.0 (sin el salto de K-N12.4), `OllamaSharp` 5.5.0, `Anthropic` 13.18.0 (candidata). El SDK de OpenAI contra Gemini sigue SIN VERIFICAR.
- **El cómputo:**
  - los `docker run` con `Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d prioritario 2 4 <h> "1154 <capítulo>: <ejemplo>" -- …`, una hora por capítulo como máximo;
  - el compose del modelo, un turno por ventana: `infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,4,8,now()+interval '90 minutes','1154 G6 modelo')`, `up`, las corridas, `docker compose -p guias-ia down` **sin `-v`** e `infra.cerrar_turno(<id>)`. Nunca dos ejecutores a la vez (nombres fijos);
  - EJ-N12.I levanta ID-1 con `-p guias-g6-id1`, `API_PUERTO=8180` y `PANEL_PUERTO=8181`, con su turno, para no chocar con la 1156 y la 1157;
  - nombres con `guias-`; ningún contenedor ajeno.
- **Al terminar no queda nada encendido.** Cada ejecutor corre `docker ps --filter name=guias-` y frena lo suyo; su nota lo dice en una línea. **Al cerrar la fase, la presidencia borra `guias-ia-modelos`** (P-1) y `guias-g6-id1_datos`.
- **Lo de `Notas/Pendientes-Presidencia-G6.md`:**
  - el ejecutor de U-N12.3, en su ventana del compose, corre H7 (`docker stats` del gateway; la memoria del motor con 32k y 64k) y H8 (la herramienta por `/api/chat`, con duraciones), y H1 sólo con la P-6 APROBADA. H4 no se corre;
  - las suma a `servidor-local/SALIDA.md` en una sección nueva, sin tocar lo pegado, y corrige las dos frases señaladas («Qué se corrió», la interfaz por el gateway; paso 6, los 282 tokens);
  - lo que deje viejo en T-N12.3.5 va a sus notas, no al texto.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Cada pregunta guía lleva su pista, y cada paso que se manda reproducir, su orden. T-N12.3.5 ya está en alarma (34.467), avisada.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/PN-/AJ-); en SALIDA.md, la orden como la correría el lector, y el turno en las notas. Ningún secreto en RG/. `KAI-…` y `V2` son privados: se trasladan con ejemplos propios; el ancla de U-N12.9 es la `SALIDA.md` de EJ-N12.26. Para la IA, «servidor Ollama local».
- **Decisiones de quien pidió:** AJ-4 (cada pasante monta su servidor), AJ-7 (la consola en el panel, con V2), AJ-10 (tres proveedores por configuración), P-1 (aprobada). Sin respuesta, con su rama: P-4 (arriba) y P-6 (la interfaz web, sólo `docker compose config`, SIN VERIFICAR). P-2, P-3, P-5 y P-7 no tocan la pieza.
- La revisión aplica G4 como lectura crítica, umbral PROPUESTA (PP-2).
- **Cotejo con TR §3 y §8** (9/12 10:3x): 9 capítulos, 32 temas más T-N12.3.6; 27 ejemplos (18 E, 1 Er, 8 AC), cada uno con su línea. EJ-N12.25 en dos fases (1219 y 1154); EJ-N12.26 y EJ-N12.23, sin modelo en la tanda 2 y con modelo en la 3.

## Para la presidencia

1. **EJ-N12.I no tiene de dónde partir.** RG/ no tiene etiquetas; `Integracion/ID-1-…` no tiene commit (1148, en curso) y su panel es el de EJ-N3.16, no el ABM V2. Fijar el commit al lanzar. Recomiendo el que deje la 1148, con la consola sobre EJ-N4.20 como delta declarado; si no, U-N12.8 a una fase después de la 1157.
2. **Hoja inferior de T-N12.9.3** (561 a 991 px, TR §9): ¿tercer ancho en EJ-N12.26, por errata 2.1.3? Si no, criterio del material, SIN VERIFICAR.
3. **P-4 vence a las 13:00, antes del lanzamiento (15:12):** elegir la rama; sin respuesta, se repite antes de la 1163.
4. **H7, H8 y H1,** corridas de la presidencia, pasan al ejecutor de U-N12.3: confirmar.
5. **Borrar `guias-ia-modelos`** deja sin modelo a la 1163 si necesita correr algo: confirmar.
6. **La apertura de la guía** (TR §2, con la LG-06) no tiene dueño: propongo la mesa de U-N12.1, con el frontmatter.
7. **Estimado** 2.320 ktok (9d, 09:0x), sin H7, H8 ni EJ-N12.23 ×3 con modelo a unos 4 tokens por segundo, que puede pasar la hora por capítulo: si la pasa, BLOQUEO y SIN VERIFICAR.
