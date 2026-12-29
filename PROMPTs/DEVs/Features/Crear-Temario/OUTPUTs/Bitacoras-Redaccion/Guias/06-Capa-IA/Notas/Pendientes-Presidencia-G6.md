# Pendientes de la presidencia en la guía 6

Lo que dejó la G6-0 (fase 1219, cerrada a las 09:38 del 9/12) para la 1154, que completa U-N12.3 sin reescribir T-N12.3.5 ni T-N12.3.6. Lo toma el despacho de la 1154.

## Corridas pendientes (`Notas/U-N12.3.aplicacion.md`)

- **H1:** la interfaz web por otra puerta. Sólo con la P-6 aprobada (`Notas/P-6.estado.md`). Hasta entonces, el perfil `web` del compose queda validado con `docker compose config` y SIN VERIFICAR.
- **H7:** `docker stats` del gateway, y la memoria del motor con 32k y 64k de contexto.
- **H8:** la herramienta por `/api/chat`, para tener las duraciones.
- **H4:** la variante sin gateway, en el puerto del motor, si se la quiere mostrar.

## En `RG/` (`Ejemplos/06-Capa-IA/EJ-N12.25-Tres-Proveedores/servidor-local/SALIDA.md`)

- «Qué se corrió» dice que la interfaz habla «con el motor por el gateway», pero el compose usa la dirección interna del motor.
- El paso 6 dice «sobre todo en leer los 282 tokens», y eso contradice la cuenta de H8.

## Otros

- `Notas/Lamina-Ecosistema.concepto.md`, elemento 8: la interfaz detrás del gateway. Se ajusta con H1.
- T-N12.3.5 mide 34.467, por encima de la alarma de 30.000 (carta 026, línea 13); ya estaba avisado.
- El volumen `guias-ia-modelos` (con `qwen3.5:4b`) queda para la 1220 y la 1154, y **se borra al cerrar la 1154** (P-1).

## 1154 (U-N12.1 a U-N12.9, la apertura y el frontmatter), cerrada a las 20:05 del 9/12 · commit `5550b64`

Son 38 agentes y un run con la pausa de la regla 12 en medio: 2552 contra 2320, 1,10×. El verificador da CONFORME en los cuatro puntos. Las corridas con modelo se hicieron con el servidor Ollama local: EJ-N12.26 pasa sin fallas, y EJ-N12.23 da NO ACEPTADA (17, 16 y 17 de 26), que es lo que la batería tiene que mostrar. Gemini y Claude quedaron en modo teórico (P-4, rama (a)). **Al cerrar se borraron los volúmenes `guias-ia-modelos` (condición de la P-1) y `guias-g6-id1_datos`.** No quedó nada encendido.

### Decisiones de la presidencia (20:0x)

1. **H6 de U-N12.3** (E1 en «Para quién» y en las cabeceras de .1 y .4): rige el criterio de las guías 2, 3 y 7, que la cabecera copia `TR` §3. Si `TR` trae E1, queda. Si no, la 1163 lo alinea.
2. **Sin modelo desde ahora.** El volumen se borró, así que una corrida que pida el modelo queda SIN VERIFICAR, con su motivo.
3. **La revisión de los ejemplos** en «Dónde» (H8 de U-N12.8 y los demás) es `5550b64`.

### Para la 1328 (`RG/` y corridas sin modelo)

- **U-N12.1:** copiar la salida de EJ-N12.2 a `RG/` (H1). H2, H3 y H12 están marcadas `<!-- etapa 6: pendiente … -->` y piden corrida.
- **U-N12.2:**
  - la `SALIDA.md` del H6;
  - las filas del mapa y el README de `RG/` como dice el capítulo (H4, H5 y la fila I-20 del H7), con `verificar.sh` corrido otra vez.
- **U-N12.3:** la prueba sin red con `ChatToolMode` (H3) y la salida del cuarto caso (H5).
- **U-N12.4:** la ruta de la `SALIDA.md` de EJ-N12.5 a EJ-N12.7 en `RG/` (H2), y `--fake --verificar` en 05 y 07 (H6).
- **U-N12.5:**
  - la ruta de la salida de EJ-N12.10 en `RG/` (H1);
  - la orden del README desde el host, con `curl` afuera, y la de la apertura con el montaje (H2);
  - una situación del guion que pida las dos herramientas juntas (H4).
- **U-N12.6:** fijar en `RG/` la salida de EJ-N12.15 (37 de 37) y su ruta en T-N12.6.2 (H3). La parte de `RG/` del H8. Opcional, el H2.
- **U-N12.7** (EJ-N12.24):
  - la revisión de compañero en `SALIDA.md`, sin vocabulario de la bitácora (H1);
  - L17, «Quién: verificación con asistencia de IA» (H11);
  - en «Fuentes» del ADR 0003, `Caso-De-Estudio.md` L54 y `Ejemplos/04-Agentes/00-Comun/ENUNCIADO.md` (H12);
  - el resto del H2.
- **U-N12.8** (EJ-N12.I):
  - el README, L50;
  - la tabla, a las 10 filas del capítulo;
  - el paso 9 de la `SALIDA.md`;
  - el comentario del `Dockerfile` del panel.
- **U-N12.9** (EJ-N12.26): el README (L12, L22 y «Lo que se suma»: `Consola:Redaccion=modelo` y la referencia a EJ-N12.25), y el título y el subtítulo de la `SALIDA.md`. Si cambian, se ajusta la cita de .3 (H9).
- **Las corridas con modelo:**
  - los README de EJ-N12.23 y de U-N12.6 dicen `guias-ia_publica`, y la red es `guias-ia-publica`;
  - el README de EJ-N12.26 no nombra el modo `modelo`.

### Para la 1163 (cohesión)

- **Secciones de más de 30.000** (14 en total, señaladas en las notas): T-N12.1.1 (33.126), T-N12.1.2 (32.804), T-N12.3.4 (41.000), T-N12.6.3 (34.741), T-N12.6.4 (30.938), T-N12.8.1 (38.304), T-N12.8.2 (32.798), U-N12.9 .1, .2, .3 y .5, y T-N12.7.1 y T-N12.7.4 en alarma.
- **La decisión 1.**
