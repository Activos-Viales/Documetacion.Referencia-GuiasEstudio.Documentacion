Método: revisor de costura del retrabajo de pruebas (039 §2.2), sin cómputo; fase 1397 · 2026-12-10

# Retrabajo de pruebas · revisión

**Veredicto: OBSERVADA** (tres puntos para la presidencia; el resto, conforme).

**Conforme**
- Las tres notas: todo hecho, con turnos 1514 a 1521, sin BLOQUEO. Los hallazgos 1 a 4 y 8 de ID-3, hechos.
- PdC-5: `rc final: 0` y «26 ✓ y 0 ✗». La cuenta de consulta no escribe («permission denied»). M2 compara `jq` contra `ST_AsGeoJSON`. Se esperan «19 0» con rc 0. La capa a mano sigue en ROJO 2 de 3 (`ROJO=2`). ID-3: las 6 imágenes van por digest.
- SALIDA en verde: PdC-1 (96/0, DesdeCero 5/5), EJ-N12.26 (18, `[rc=0]`), EJ-N5.13 (19, `[rc=0]`) e ID-3 §5 (`rc final: 0`). ID-3 §5 y PdC-5 declaran el árbol (`ec0b2e6` más los cambios).
- Las pruebas no se debilitaron. HC-9 toma el id de `Location` y sigue con el PUT y el GET. EJ-N12.26 sigue buscando «340» en el texto de la tarjeta. EJ-N5.13 sólo cambia el código, y lo siembra.
- `integracion.sh` y `compilar.sh` salen con 1: con la falla provocada, el viejo dio rc 0 y el nuevo, rc 1.
- Capítulos: lo cambiado en U-N12.9 y en U-N5.4 es igual a RG/ (`grep -F`). Contra el armado de `ec0b2e6`, ninguna otra línea de código o de salida cambió. Nada más copia lo cambiado. RG/`Guias/` y `00-Temario/`, sin tocar.
- Secretos: 0. `--filter name=guias-`: 0 contenedores, 0 volúmenes y 0 redes.

**Corregido (forma):** «turno 1514» en EJ-N12.26 `SALIDA.md` L65. En `SALIDA-I5.md`, «turno» y «prioritario» en L298, L304 y L312. Ningún capítulo los copia.

**Observado**
1. **I5: `informe: rc=1`.** Las 309 pruebas pasan, pero HC-7.3 no tiene caso, y HC-8.3, HC-9.1 y RNF-M.1 son parciales. Está declarado. Falta un caso o una decisión de alcance.
2. **`PdC-1/pruebas/desde-cero.sh` sale con 0 aunque fallen los pasos 5 o 6:** sólo imprime `rc=`. Es el mismo defecto que P2b. No es de forma.
3. **Queda el número de fase en salidas literales:** `r1397` en SALIDA-I5 (L302, L308, L384) y en PdC-1 SALIDA (L14, L56, L66), y `guias-g2-bloques` en EJ-N5.13.
- Además: los avisos `NU1903` de EJ-N12.26, y el rojo no provocado de las comprobaciones nuevas (declarado).

**Rutas de RG/ que cambió el retrabajo:** `README.md` `Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/{README.md,SALIDA.md,tests/EJ-N5.13.Tramos.Bloques.Tests/LaCuentaDeConsultaTests.cs}` `Ejemplos/06-Capa-IA/EJ-N12.26-Consola-Panel/{SALIDA.md,tests/EJ-N12.26.Consola.Tests/ReglasDeLaConsolaTests.cs}` `Integracion/ID-1-Compromiso-Desde-Cero/{INSTALACION.md,README.md,SALIDA-I5.md,pruebas/compilar.sh,pruebas/integracion.sh,tests/ID-1.Tramos.PostGIS.Tests/SistemaDesdeCeroTests.cs}` `Integracion/ID-3-Tramo-En-El-Mapa/sistema/{README.md,SALIDA.md,compose.yaml,imagenes/api/Dockerfile,imagenes/panel/Dockerfile}` `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/{README.md,SALIDA.md,pruebas/desde-cero.sh}` `Integracion/Pruebas-De-Concepto/PdC-5-Tramo-En-El-Mapa/{README.md,SALIDA.md,pruebas/probar.sh}`
