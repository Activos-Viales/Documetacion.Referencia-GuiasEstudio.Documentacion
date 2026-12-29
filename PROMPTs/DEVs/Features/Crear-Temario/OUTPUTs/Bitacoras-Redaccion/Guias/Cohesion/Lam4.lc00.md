# Lam4 · LC-00 (lc00) · 2026-12-12 08:00 · HECHO

**Al empezar:** HEAD `68cd591`, status vacío. `version-2.1/` completa (siete archivos idénticos, cmp).

**Entrega 1 · D39: HECHO.** G5 «SDD (Spec Kit)», sin N9 (Prerreq. L351, L365–L368: ninguna U-N9); N9 «3 y 7». Encabezado y LEY-3/LEY-4: 8 guías, 2 complementos, 98 unidades. Obrador: **«200 ejemplos; 117 con su salida»**. Regla: ids distintos del temario, listas y rangos del mismo núcleo expandidos, sin paréntesis; con salida, carpeta «EJ-N<n>.<m>» o «EJ-N<n>.<m>-…» con SALIDA*.md. Sólo con guion da 109: ocho carpetas llevan el id solo (EJ-N6.3, 6.6, 6.10, 6.12, 6.15, 12.8, 12.11, 12.12). Regla en el LEEME; control 12 (`cifras()`). Guardada en `lam4-respaldo/lc00-entrega1/`.

**Entrega 2 · D40: HECHO.** Medido con maquetar(): sin ID-2 quedan **258,4 px** entre G5 (y1 2503,2) y G7 (y0 2761,6). Hacen falta 106 de caja + 36 de camino + ~70 por las insignias de G7 = 212. ID-2 a 700 px mide 248,8; Z3 da 925 (248,8 + 40 + 563,6). G8 (122,4 px, una línea, N6 adentro) va a 36 px de G5, con el camino C14; G7 queda a 100 px y no se movió. LEY-14 en el hueco de la grilla, la frase de la ruta en LEY-1. Las placas RL-1 y RL-2 siguen iguales. Parador N6 «…, 7 y 8».

**Lo que se movió:** ID-2 [3420,2563–4500,2702] → [3800,3896–4500,4145]; OBRADOR y0 3896 → 4185. Carriles: B x 4527 → 4581, C x 4553 (bajan a ID-2); RL-6 x 4581 → 4527 (un solo cruce, como antes). Z6: LEY 3734–4170 → 3734–4202, SIG 4184–4656 → 4214–4670, ROTULO 4674–4841 → 4682–4841. Z1: ETAPAS 212–364 → 220–372, T2 372–442 → 388–458, PIEZAS 450–655 → 474–679. Nuevo: G8 [3420,2539–4500,2662]. Los rectángulos de Z0 a Z6 no cambian.

**Aire:** Z1, de 8 a 14 px entre bloques; 100 px de G8 a G7; 40 px de ID-2 al obrador. Z6 pierde aire (de 14 y 18 a 12 y 12 px) por el renglón que se suma en LEY-1.

**Verificadores:** `verificar_todas.py LC-00-Conjunto` «salida 0 · == verificación: verde» (E1 y E2); `--vacia` «salida 1 · ROJO (1)». Copias en rojo, rc 1: «G8 no toca a G5 (separación 80 px; máximo 40)», «Z0-CTA no dice «98 unidades» (temario y repo)», «ID2 y OBRADOR se superponen». Copias borradas.

**Recortes mirados** (`recortes/a22-*`): satelite-y-camino, id2-lugar-nuevo, leyenda, encabezado, obrador, paradores-n6-n9, aire-z1, aire-col3-y-obrador. **En 30 s:** primero, el título y las siete ciudades grandes numeradas; después, la 8 como una franja chica colgada de la 5. Detalle: en el obrador, «salida» queda sola en un renglón.

**README del mapa:** fila 5 «SDD (Spec Kit)» y fila 8 satélite; N6 suma 8; N9 sin la 5; ID-2 pasa al tramo; obrador; leyenda; RL-1 y RL-2 a la 8; lámina 2.2. LEEME: versión 2.2 y A32–A34.

**Para la presidencia:** (1) según la columna Prerreq., piden N6 las guías 1, 2, 5, 6, 7 y 8 (la 3 no; la 6 por U-N6.2), pero G3 lleva N6 y G6 no. Las U-N9 las pide sólo la 7 (el README dice que la 3 las toma por T-N7.3.2). (2) El README del mapa cita el «temario 2.1.2» (L204); el vigente es el 2.1.3.
