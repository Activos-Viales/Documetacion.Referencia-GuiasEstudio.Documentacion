Método: aplicador de la fase 1159 (despacho 1159, rol 5; carta 019 §2.5; decisión 4), sin cómputo
Fecha-hora: 2026-12-10
Quién: aplicador de ID-3 y PdC-5

# ID-3 y PdC-5 · aplicación

**Pendientes de corrida (para la presidencia):** 1, 2, 3, 4 y 8. Sin cómputo.

1. **P1 · prueba de escritura de `tramos_consulta`.** Pendiente de corrida: el `UPDATE` en PdC-5 §5, que espere `permission denied`. Texto aplicado: en HC-13 (README de ID-3), «no se probó sobre esta base, que `db/80-id3.sh` cambia: EJ-N9.5 lo prueba sobre la suya».
2. **P1 · verde con EJ-N5.13 en rojo.** Pendiente de corrida: `probar.sh` L149-150, esperar 19 y 0. Texto aplicado: el «Resultado» del README de PdC-5 dice «pasa todo salvo EJ-N5.13, 13 de 19» y que su `rc final: 0` no es todo en verde. RN99980110 de EJ-N5.13: presidencia.
3. **P2 · árbol de la corrida.** Pendiente de corrida, con `id1-i5` fija (decisión 9). Texto aplicado: las dos `SALIDA.md` declaran el árbol (el repo en `id1-i5` con `sistema/` encima, y PdC-5 encima). La etiqueta trae EJ-N5.13, EJ-N9.4, EJ-N9.6 y EJ-N6.12 (`git ls-tree`). Sin «sin commit» en `RG/`: caduca con el commit.
4. **P2 · geometría publicada.** Pendiente de corrida: comparar en M2 las coordenadas con `ST_AsGeoJSON`. Texto aplicado: en «Lo que no prueba» de PdC-5.
5. **P2 · QGIS sobre un tramo dado de baja.** Aplicado en «Lo que ID-3 no muestra», como SIN VERIFICAR. Lo comprobé en `EJ-N9.4/db/geometria-y-permisos.sql` L13: `GRANT UPDATE ("Geometria", "RutaCodigo", "Codigo")`, sin filtro. Grep de `POLICY` y `CREATE TRIGGER` en `db/` de EJ-N9.4, EJ-N9.5, ID-1 e ID-3: sólo los de trazabilidad de ID-1. Va a `CDE` 0.3; una regla en `80-id3.sh`, a la presidencia.
6. **P3 · encabezado sin tope.** Aplicado en la viñeta de la lista sin dibujo, como «no se probó».
7. **P3 · horas.** Aplicado: «de 01:44 a 01:47» (`up`, 01:44:23) y, en «Qué se corrió», que las imágenes vienen de la caché (sección 1).
8. **P3 · digests en compose y Dockerfile.** Pendiente de corrida: cambia los archivos que corrieron. G2 ya se cumple (`SALIDA.md`).
9. **P3 · lo tocado fuera del encargo.** La presidencia asienta lo del rol 3: el README de EJ-N9.I y la frase de `CDE` §2. Aplicada la decisión 4 en `U-N9.4.md`, sólo dentro del bloque de EJ-N9.I: el comentario marcado (L2263) y la viñeta «El panel Blazor» (L2328) apuntan a `Integracion/ID-3-Tramo-En-El-Mapa/sistema/`. Corregí también «se arma sobre esta carpeta»: ID-3 no monta ningún archivo de EJ-N9.I (grep de `../api`, `../qgis`, `../mapa` y `../pruebas` en `sistema/`: 0): sólo toma el recorrido.
10. **P3 · G4, PROPUESTA.** Aplicado: una pregunta guía en «Qué demuestra», con enlace a PdC-5.

**Rechazos:** 0.

**Caracteres finales (`wc -m`):**
- `sistema/README.md`: 19.649;
- `sistema/SALIDA.md`: 22.156;
- README de PdC-5: 7.326;
- `SALIDA.md` de PdC-5: 26.412;
- el bloque EJ-N9.I de `U-N9.4.md` (L2259 al final): 8.844.

**Comprobado:** en los cuatro archivos de `RG/`, ninguna fase, turno, id K-/P- ni ancla `PA:`/`PC:` (grep).
