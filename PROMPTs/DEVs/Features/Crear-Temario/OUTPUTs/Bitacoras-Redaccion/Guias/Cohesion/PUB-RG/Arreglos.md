# Arreglos antes de publicar (arr, sáb 12/12/2026)

Al empezar: RG en `02339a3`, rama `construccion/escritura`, status vacío.

1. **Marcas viejas.** U-N1.5 L736 y L805: «A CONSTRUIR» → «construido en EJ-N4.11 ([U-N4.3])», el puerto `IBacheoRepository` lo suma EJ-N4.11. U-N3.1 L53: PUT «A CONSTRUIR» → «la construye EJ-N4.20, en [U-N4.3]». U-N2.5 L91 y L638: «A CONSTRUIR» → ID-1 desde I4 (`SALIDA-I4.md`: cuatro columnas del bacheo y `/api/bacheos/{id}/trazabilidad`).
2. **LG-01 2.2.1.** E en laboratorio público: «existente(s)» → nombra Lab-Documentos (EJ-N1.6, 2.2, 2.3, 2.6) o Lab-E2E.WebBlazor (EJ-N1.8, 3.5, 3.8). EJ-N3.4 → «con lo de EJ-N3.4» en EJ-N3.6 (Bearer y Scalar, su SALIDA). EJ-N3.7 y 3.13 (sin carpeta ni cita en la guía) → «A CONSTRUIR». Pasos 11, 16, 17, 26, 29, 31. marcas.py: 8 marcas, 0 rojas.
3. **LG-08 1.2.** «Guía 8 · C en equipo» → «Guía 8 · SDD en equipo»; rótulo «… · borrador · …» → «LG-08 1.2 · pizarra · 2026-12-12»; aviso sin «Borrador de la lámina». Verificador (control 11) sin «borrador», probado con falla plantada: rojo. LEEME: fila 1.2, y su «Qué es» (lo copia la guía 8).
4. **Marco 0.3.2.** ART «temario 2.1.2» → «2.1.3»; fila 0.3.2 (2026-12-12): guía 8 como especialización, tres tipos de pieza, guía 6 con N6 como las insignias, «sin fuente en el Plan».
5. **Guion.** Cierre del bloque 3 «falta la parte 2, que está trazada» → «todavía no está la parte 2, la integración de la app de captura con la API de la guía 1»; también en 3.7 («y la parte 2 trazada»).
6. **D44.** U-N11.3 L689 «Hook: lo único que se cumple…» → «Hook y permiso: lo que se cumple aunque el modelo decida otra cosa; los dos los aplica el agente de código, mecánicamente.» Fuente comprobada: General-Guide.md L744 (`ee8228e`).

**Verificadores.** armar 27 documentos, 0 sin destino · laminas_rg: 12 reproducen el SVG · temario V1 0 · prueba_identidad 0 distintos · comprobar rc 1: V1 7 (D11) y V2 3 (D13) · preliminar y --comprobar rc 0 · correr_todo V1–V9 VERDE · probar 16 de 16 · verificar_todas: 12 verdes (LG-05E con su clon de Spec Kit).

**Commits.** `5593d63` «Arreglos antes de publicar: ejemplos construidos citados, LG-01 y LG-08 al día, el marco con el temario 2.1.3 y la errata de los permisos». armar.py después: sin cambios, sin segundo commit; correr_todo V1–V9 VERDE.

**No pude / quedó.** Nada pendiente. control-rg: 6 avisos, todos coordenadas del SVG. Sin push.

Cierre: `status --porcelain | wc -l` = 0 · `rev-parse --short HEAD` = 5593d63
