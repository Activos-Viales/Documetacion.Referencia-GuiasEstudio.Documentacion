Método: ejecutor de corridas, grupo ent-g8 (carta 019 §2.2; 039 §2.1) · 2026-12-10 06:3x

# Corridas 1398 · ent-g8

| Fila | Estado | Turno | rc y línea |
| --- | --- | --- | --- |
| ENT-C1 | hecho | 1555, 1557, 1559, 1561 (prioritario 2/4) | rc 0; «1 \| RN99990040 \| Pavimentada \| … \| 5094» en A y B; D, `relation "tramo" does not exist` |
| G8-C1 | hecho | 1541 (prioritario 1/1) | rc 0; «OK specs/001-alta-tramo: revisan Bruno y Carla, que no son quien la lleva»; 0 faltas, 3 avisos; mala, 9 faltas |
| MAP-5 | hecho | 1549, 1553 (prioritario 2/4) | rc 0; «pedidos de teselas al anfitrión: 12 {"404":12}», 0 afuera |

**ENT-C1, primer intento:** turnos 1523, 1530, 1537 y 1547. A: `pg_isready` «no response» a los 90 s (psql rc 2). D, en «syncing data to disk» a los 15 min: lo paré (1547 cancelado); borré `guias-ej-n6-6`. Era presión de disco (PSI io ~26 %). Corrección: `paso.sh` espera hasta 600 s. Reintento, 7 min.

**G8-C1:** `comprobar.py` comparaba la celda «Revisa» entera. Con dos nombres, «Ana y Bruno» en la spec de Ana daba OK (lo verifiqué con la versión de `HEAD`). Ahora mira cada nombre: la falla provocada da 1 falta. No pide sesión del agente.

**MAP-5:** script nuevo, sin tocar el código del mapa. Las teselas TMS (filas 6509-6512 en z14, contra 9871-9874 en XYZ) se montan sobre `dist/teselas`: fondo gris, tramo encima. `tms: true` no se corrió.

## Archivos cambiados

`RG/Ejemplos/`:
- `Complementos/Entorno/EJ-N6.6/`: `crear.sql`, `paso.sh`, `README.md`, `SALIDA.md` (§8)
- `08-SDD-En-Equipo/EJ-N14.6-Reparto-E1-E2/`: `reparto.md`, `comprobar.py`, `README.md`, `SALIDA.md` (§6)
- `Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/`: `README.md`, `SALIDA.md` (§7); nuevos: `orden-tms.sh`, `tests/orden-tms.cjs`, `capturas/5-orden-tms.png`

Capítulos:
- `Complemento-Entorno/U-N6.2.md`: copia de `crear.sql`, el párrafo del tramo, el extracto de B y las remisiones a §8
- `08-SDD-En-Equipo/U-N14.5.md`: copia de `reparto.md`, Python 3.13.18, viñeta de E1
- `U-N14.6.md`: fila E1 de T-N14.6.3
- `Complemento-Mapas-Y-GIS/U-N9.5.md`: L146, sale el SIN VERIFICAR

## Para la presidencia

1. EJ-N9.8 dice que su tramo es «`RN99990020` de EJ-N6.6» (`generar.py` L4, `SALIDA.md` §1, `tramo.geojson`). EJ-N6.6 usa ahora `RN99990040`: hay que alinear uno de los dos.
2. EJ-N1.1 (G1) sigue con `RN-0001-A` (`SALIDA.md` L39).
3. G8: Carla revisa el PR `#24`, que lleva sus tareas (`#18`). Con tres personas, la regla del Plan lo hace inevitable. ¿Lo dice la guía? (contenido)
4. U-N6.2 L642 y la etapa 0 siguen citando §5: el motor es el mismo.
5. `RG/Guias/` (armado) todavía tiene `RN-0001-A` y «Revisa: Bruno».

Contenedores, volúmenes y `dist/teselas-tms`: los borré. Sin commit.

`docker ps --filter name=guias-`: guias-1398-g58-e2e guias-id1-cero-panel-1 guias-id1-cero-api-1 guias-id1-cero-db-1 (ajenos; ninguno mío)
