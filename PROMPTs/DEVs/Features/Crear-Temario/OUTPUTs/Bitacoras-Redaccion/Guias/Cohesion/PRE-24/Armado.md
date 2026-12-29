# PRE-24 · Armado (dom 20/12, 11:15–11:4x)

**Comienzo:** rama `construccion/2.4`, HEAD `f7d8c0c`, `status --porcelain` vacío.

**Versión 0.4.0 · 2026-12-20** (temario sigue en 2.2: este ciclo sólo agregó enlaces a sus filas; 98 unidades y 347 temas, igual que main).
- `CHANGELOG.md`: «Sin publicar» → «0.4.0 · 2026-12-20 · temario 2.2», ancla `cl-sin-publicar-2-4` → `cl-0-4-0` (sin otros enlaces a la vieja); la frase del número pasa a «después de la 0.3.0».
- `README.md` L78: vigente 0.4.0, enlace a `#cl-0-4-0`, qué documentos la llevan.
- Fuentes del armado: `armar.py` PUBLICADOS (guía 7 0.3.0→0.4.0; 1-3-API, 1-4-Panel y Complemento-Mapas → 0.4.0) y BR `01-Marco-De-Referencia/Marco-De-Referencia.md` (0.3.2→0.4.0, last_review 2026-12-20). Respaldo en scratchpad/pre24-respaldo/armado/.
- No hay `00-Como-Leer.md` en RG.

**Scripts** (todos rc 0 salvo lo dicho):
- armar.py: 27 documentos, 12 copias, 0 remisiones sin destino; además reescribe en 1-4-Panel L9544 la revisión de EJ-N4.18 `aa7a889`→`f7d8c0c` (su última revisión).
- laminas_rg.py: 14 láminas, 0 BLOQUEO, generador_reproduce_svg true en las 14.
- temario.py: salida idéntica a la anterior.
- prueba_identidad.py: 26 comparados, 0 distintos.
- comprobar.py: rc 1 por V1 7 (Agentes 2 y SDD 1 «quien pidió», Entorno 4 «ancla», ninguno cambiado) = las de D87/D11 en su alcance (D11 corregida: 12 en correr_todo, 7 aquí); V2 3 en Guion.md = D13. No es BLOQUEO.

**Verificación:**
- correr_todo.py: V1–V9 VERDE (V1 12 por excepción, V2 3 por D13).
- probar.py: 16 de 16; carpeta borrada.
- verificar_todas.py LG-07: rc 0, 11 controles verdes; `--vacia`: rc 1, ROJO 1 (lo esperado). Pide el nombre de la carpeta, no la ruta (con ruta: KeyError).
- Presentacion-001 verificar.py: rc 0, RESULTADO ok.
- control-rg sobre los 7 cambiados: RECUENTO {} (sin avisos).
- armar.py otra vez: status y diff idénticos.

**Rojos:** 0.

**Aviso para redacción (no rojo):** el marco (BR y RG `01-Marco-De-Referencia/Marco-De-Referencia.md` L305) termina su historial en 0.3.2; con la 0.4.0 en el frontmatter falta su fila (cambio: «Son ocho» de PdC en §6, L181). L279 sigue con «temario 2.1.3» (de antes).

**Para el commit:** `PRE-24/lista.txt`, 7 rutas.
