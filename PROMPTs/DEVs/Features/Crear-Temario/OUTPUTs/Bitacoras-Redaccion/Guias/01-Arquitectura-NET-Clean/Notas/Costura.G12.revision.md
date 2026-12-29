Método: revisor de costura, sin cómputo (carta 027 §2.2; despacho 1234), grupo G12 · 2026-12-09

# Costura G12 · revisión (U-N4.10, U-N4.7, U-N4.8, H-1, Anexo-Mapeos)

**Veredicto: CONFORME.** Hice dos ediciones de forma. Lo que queda abierto es del commit o de la cohesión.

**Remisiones (lista):**
- **H-1, H1.** `U-N4.5.md` L456 decía «(H-1), que se construye en la ola 3». Ahora dice «([H-1](#h-1)), que se construye en I5», el reemplazo de `H-1.aplicacion.md` §1. Existe el ancla `h-1`, y H-1 da «Incremento: I5».
- **Digest de PostGIS (lista 1214, «en todos los capítulos»).** U-N4.7 L22 nombraba `postgis/postgis:18-3.7` sin digest. Le sumé `sha256:d15ce495…f21269` con la forma de U-N4.2 L22: el de G5 y de `SALIDA.md` de EJ-N4.14.

**Pendientes:** coteé las 11 filas de la nota del ejecutor con la lista (1145, 1147 y 1215). Hay 10 hechas. La otra es H-1 H1, que pasó al revisor y está resuelta arriba. Tampoco está hecha la revisión de U-N4.10 L21, que sale del commit de cierre: el motivo vale.

**Cotejo de código y salida** (script que busca cada línea de cada bloque en los archivos de `RG/`):
- U-N4.10 contra EJ-N4.21: los 24 bloques son iguales a `RG/`. Sólo cambia la línea de ruta, y los extractos de `SALIDA.md` llevan «…». El fixture, `Mapa.razor` y la batería traen el 2.º tramo con `codigo: null`. El viaje en Chromium (L271-L281 y L665-L680) está en `SALIDA.md` §11.
- U-N4.7 contra EJ-N4.14: `Requisitos.cs` (L628, condición acotada en L684), `AccesibilidadDelAltaTests.cs` y `AccesibilidadContraLaApiTests.cs` son iguales a `RG/`, salvo la línea de ruta. La regla de `tabindex` (L569, L743 y L1164) es la misma que la de `ACCESIBILIDAD.md` punto 2.
- U-N4.8: las órdenes de L104 son las de `SALIDA.md` de EJ-N4.15. En EJ-N4.16, `ContenidoPage.xaml` L2-L3 (comentario) y `.xaml.cs` L41 (creación) coinciden con su SALIDA.
- Anexo: la fila 11 da SRID 4326 (nota 4 y L59, igual que el paso 18 de `SALIDA.md`).
- `grep` de bitácora y de host (presidencia, despacho, fase, ola, Notas/, turno, i9dev, vm_ext) en las 5 carpetas de `RG/`: 0. («revisor» en `Revision-Heuristica.md` es contenido).

**Marcas de otra fase:** «ola N», «pendiente de corrida» y comentarios a la presidencia: 0 en los cinco archivos. Los SIN VERIFICAR que quedan marcan el alcance de lo medido: el comando único, las fallas en un navegador, la prueba con un usuario y el lector de pantalla. No son corridas pendientes.

**Para la presidencia y la cohesión (sin editar):**
- Las carpetas `navegador/` y `capturas/` de EJ-N4.21 están sin commit, y la revisión de U-N4.10 L21 sale del commit.
- Leaflet pone su atribución, pero el README de EJ-N4.21 dice «sin atribución de terceros». Va a la cohesión.
- Las órdenes del anexo (L63) difieren de las del README de EJ-N2.15: el anexo suma `dotnet build` y `--no-build` y llama «nota 2» a lo que el README llama «T-N2.7.4». Carpeta compartida con G4: no la toqué.

**Al cerrar:** `docker ps --filter name=guias-` sale vacío.
