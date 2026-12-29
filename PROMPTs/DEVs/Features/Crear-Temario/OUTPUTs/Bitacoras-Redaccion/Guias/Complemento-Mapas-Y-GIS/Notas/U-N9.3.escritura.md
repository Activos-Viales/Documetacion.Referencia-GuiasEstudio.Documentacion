Método: mesa de escritura (carta 019 §2.3; despacho 1150; carta 026 §3), fase 1150, tanda 2
Fecha: 2026-12-09 · Voces: V-GIS, V-ACA, V-EDM, V-NOV

# U-N9.3 · escritura

**Caracteres (`wc -m`):** apertura 5.420; T-N9.3.1 22.796; T-N9.3.2 32.975; T-N9.3.5 14.101; T-N9.3.3 25.997; T-N9.3.4 26.601; total 127.890 (trazado: 30.000). **Alarma (026, l. 13):** T-N9.3.2 pasa de 30.000 (se señala); T-N9.3.4 queda apenas sobre 26.000. Motivo: M4 y la línea 1, con ocho archivos enteros (cuentas, permisos, datos, consulta de permisos, `editar-como-tecnico.py`, `comprobar.sql`) más el fragmento del disparador. Cuatro definiciones: no llega a cinco.

**Lo que `PL` no resolvió:**
1. `capa-y-reglas.sql` sirve a dos secciones: va partido (cabecera, 1 y 4 en T-N9.3.3; 2 y 3 en T-N9.3.4), y juntos forman el archivo entero, como `medir.sql` en U-N9.2.
2. `correr.sh` y `paso-qgis.sh` no van enteros: son el lanzador, no lo que el tema enseña. Se describen y se remiten. Si la revisión lee la línea 3 de la 026 como «enteros», van al anexo.
3. T-N9.3.5 no tiene ejemplo propio. Usa EJ-N9.3 por remisión y un borrador ILUSTRATIVO de la sección C, sin `SALIDA.md`.

**V-NOV marcó:** rol y `NOLOGIN`, disparador, `session_user`, SQLSTATE, `capabilitiesString`, el aviso `XDG_RUNTIME_DIR`, «acepta en la capa» frente a «guarda», vista, `LEFT JOIN`, `SECURITY DEFINER`, las horas en UTC y la extensión de la captura de EJ-N9.5. Todos quedaron glosados en su primer uso. «QGIS acepta: False · commitChanges: True» se explica en T-N9.3.2.

**Decisiones técnicas (se avisan):**
- La capa es `"Tramos"` (caso, EF Core) y no la tabla `tramo` de U-N9.2, como hizo el ejecutor. Una línea lo dice en T-N9.3.1, y la ficha de capa de T-N9.3.3 lo repite.
- La marca de la unidad queda partida (esencial conceptual · complementario práctica). T-N9.3.3 y T-N9.3.4 van «complementario».
- Las cláusulas 4, 5, 6, 9 y 11 se cuentan en el orden del Anexo B, y la tabla de «Qué deja» dice qué muestra y qué no cada ejemplo. No se corrieron el elemento con geometría, el código desde QGIS, el código repetido, el cruce ajeno ni la lectura de las cuentas de la aplicación.
- Quedan SIN VERIFICAR: `SET ROLE` del técnico, que las cuentas de vía no puedan apagar el disparador, la línea sobre el borde y los menús de QGIS de escritorio.
- Límite declarado: la aplicación todavía puede dar de alta con línea (el `INSERT` de EF Core).
- El Plan se cita por anexo, con `FPT` en comentarios de etapa 6. No se nombra la provincia ni la fuente de sus capas.

**Para la presidencia:**
- Deuda del temario: ninguna unidad enseña Python, y PyQGIS se da por sabido.
- La «prueba de acceso de consulta» y las reglas pendientes (formato, prefijo, progresivas, autocruce) siguen en EJ-N5.13 (1221) y en los Bloques.
- `RG/…/Mapas/` está sin commit: «Dónde» no cita revisión.

**Fuentes abiertas hoy (R3):** PostGIS *ST_CoveredBy*, que no muestra la versión del manual; PostgreSQL 19 *CREATE VIEW* y *System Information Functions*.
