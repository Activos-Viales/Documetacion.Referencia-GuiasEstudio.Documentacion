# LG-01E · Composición (paso 5, §2.6) · compositor

Jue 17/12/2026 02:06. Sin contenedores: Python, generadores e Inkscape (`taskset -c 21`, tope de 60 s). Todo en `LG-01E/`: definición, `lg01e.py`, `verificar_lg01e.py`, SVG, PNG de 7016 × 4961 (2,4 s) y de 2400 × 1697 (0,7 s), `recortes/comp-11` a `comp-33` y `LEEME.md` (1.0). No edité archivos ajenos, así que no hubo respaldo.

**Hecho.** C1 con sus injertos: pórtico de 4 paneles literales, un carril por panel, 13 postes (escudo, caso, ejemplo vial, dueño · placa de código · calzada · corte con disco o rombo · notas), panel blanco para 1 y 3, banquina rayada para la 13, tablero 1 → 13 con la letra del carril, R1 vacío de 657 px.

**Apartamientos** (16, en el `LEEME`). La especificación quedaba corta: C terminaba en 4363 y la leyenda en 5389. Los que más pesan: base a 48 (la 1.ª medida de 4.8), cabeza con interlínea 1,15, pórtico a su alto natural, leyenda en tres columnas, código a 62 en 2, 11 y 12, y 8 dueños contados donde la Carta dice 9 (9 ids con T-N2.7.5). Rótulo sin «en revisión» (lección de la LG-06E 1.1).

**Verificador.** VERDE · 21 controles, con `--anexo` y `--png`. Cada control se vio en rojo con su falla plantada; con la lista vacía, rojo en el 14. Lo publicable, probado con las funciones de `laminas_rg.py`: sin bitácora, y SVG idéntico byte a byte sin `fuentes`. La lista privada se usó en memoria.

**30 s.** 1) El pórtico verde con las cuatro necesidades A-D; 2) las columnas de postes: código gris arriba y corte beige con discos y rombos; 3) el tablero arriba a la derecha y la banquina rayada.

**10 s.** «Repetido»: panel A → poste 2, 23505 (unos 3 s). «Dados de baja»: panel D → 12, `HasQueryFilter`, «QGIS, ve 2» (unos 3 s). «Enum como texto»: panel C o celda 10 → poste 10 (unos 6 s). «Herencia sin tabla base»: no hay panel; tablero, tres herencias → 7, «No hay tabla `Elementos`» (unos 10 s, el límite).

**LG-06E: lo que no se repite.** El vínculo se dibuja y el control 4 lo mide (H1). La posición afirma: la 13 y el filtro van fuera de la base (H2). Toda figura va en la leyenda (H2, A7). Las condiciones se conservan (H3) y lo literal va marcado (H7). El verificador dice lo que no corrió (H8). Los altos se midieron antes de fijar (A1, A3, H6), y también el contraste de todo texto (A10). El rótulo, sin estado (1.1).
