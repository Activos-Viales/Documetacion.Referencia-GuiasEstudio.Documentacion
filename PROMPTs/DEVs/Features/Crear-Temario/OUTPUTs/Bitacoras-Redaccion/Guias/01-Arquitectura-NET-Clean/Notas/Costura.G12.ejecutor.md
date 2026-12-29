Método: ejecutor de corridas (carta 027 §2.1; despacho 1234), grupo G12 · 2026-12-09

# Costura G12 · ejecutor (U-N4.10, U-N4.7, U-N4.8, H-1, Anexo-Mapeos)

| Pendiente | Estado | Dónde |
| --- | --- | --- |
| U-N4.10 H1/H4: viaje en navegador, panel y anfitrión HTML, `__internalId` | **Hecho.** Chromium 151 (Playwright v1.62.1-noble, 2 CPU): 2 líneas, 2 clics, acuses en `#recibido` y `#acuse`; el WebSocket lleva `{"__internalId":…}` y `{"__dotNetObject":2}`. `navegador/viaje.cjs`, 2 capturas | SALIDA §11; capítulo alineado |
| U-N4.10 H3: tramo con `codigo: null` | **Hecho.** Fixture, `VistaDelFixture()` y `Mapa.razor` con un 2.º tramo; batería 7/7 (la 4 cuenta 2 líneas), .NET 6/6 (`"codigo":null` igual al fixture); en navegador «(sin código)». Copias del capítulo (fixture, `Mapa.razor`, batería) iguales a `RG/` (diff) | SALIDA §2, §6, §10, §11 |
| U-N4.10 H12: `Ejemplos.sln` y README | **Hecho:** 3 proyectos con `dotnet sln add` (sólo altas, 54 líneas) y fila EJ-N4.21. **No hecho:** la revisión de L21, que sale del commit de cierre | presidencia |
| U-N4.7 H1: `tabindex` acotado | **Hecho.** Condición `(nativo \|\| eventos.Length > 0)`; punto 2 de `ACCESIBILIDAD.md`. Falla 2 sigue (1 de 3); aviso con `tabindex="-1"` pasa; con la condición vieja falla (falso positivo medido) | SALIDA EJ-N4.14, 2.ª corrida 9.1-9.5 |
| U-N4.7 H9: comentario de `DelPuntero` | **Hecho** en `RG/` | `Requisitos.cs` = copia (diff) |
| U-N4.7 H10: dos aserciones del 400 | **Hecho;** pasa (10/10; panel sin base 61/61) | prueba = copia (diff) |
| U-N4.7 H12: digest de PostGIS | **Hecho** con el de G5 (`sha256:d15ce495…f21269`). Que la corrida de 08:12 usó esa imagen es inferencia: misma imagen local a las 02:14 (EJ-N2.15) y al medir | SALIDA EJ-N4.14, «Imágenes» |
| U-N4.8 H3: `SALIDA.md` de lectura EJ-N4.15/16 | **Hecho,** sólo `git` (clones nuevos de GitHub): carpetas nuevas (README, SALIDA; el clon atrasado de `LE/` no se usó); filas en `Ejemplos/README.md`; órdenes de la parte 4 de la SALIDA. Confirma la tabla; L2 de `ContenidoPage.xaml` es un comentario (se crea en `.xaml.cs` L41): corregido | U-N4.8 parte 4 |
| H-1 H1: marca en U-N4.5 L456 («se construye en la ola 3») | **No es del ejecutor:** remisión, y archivo de G11. Para el revisor de G12 | revisor |
| Anexo H5: `ST_SRID` de la línea con SRID 0 | **Hecho:** queda en 4326 (el de la columna) | SALIDA EJ-N2.15 paso 18; anexo nota 4 |
| Anexo H10: redirección de los pasos 4/7/8 | **Hecho:** nota en «Qué se corrió» y pasos 13-16 a la vista; `anexo-a.txt` = paso 4 (diff), `diff` = paso 8 | 3.ª corrida |
| Anexo H1: TPC con `LogTo` | Lo corrió G4 (pasos 9-12); alineé la nota 2 del anexo con esa salida | anexo nota 2 |

**Turnos** (workspace-dev-9d, prioritario, i9dev, todos terminados): 1152 y 1174 (sondeos de imagen), 1189 (Node), 1196 (SDK y panel), 1197 (EJ-N4.14), 1199 (base del anexo), 1206 (Playwright), 1207 (anexo: el `sed` del paso 15 falló por las comillas; no cambió nada), 1208 (repetida), 1210 (`psql`), 1213 (`sln`). ≈ 20 min.

**Avisos.** EJ-N4.21: la matriz sigue siendo criterio (ninguna falla provocada pasó por el navegador); F1 en navegador y el comando único, SIN VERIFICAR. Leaflet pone su propia atribución («Leaflet») en el mapa: el README dice «sin atribución de terceros» (para la cohesión). EJ-N4.21 tiene `navegador/` y `capturas/` sin commit.

Sin BLOQUEO. `docker ps --filter name=guias-n`: vacío (nada propio encendido).
