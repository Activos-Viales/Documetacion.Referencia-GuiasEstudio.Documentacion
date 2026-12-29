Método: ejecutor de corridas (carta 027 §2.1; despacho 1234), grupo G11 · 2026-12-09

# Costura G11 · ejecutor (U-N4.4, U-N4.5, U-N4.6)

Turnos: 1167 (sdk:10.0.403, 10:04-10:25), 1179 y 1192 (playwright:v1.62.1-noble, 2 CPU; la 1179 midió mal el resumen del paso 16 y la 1192 lo repitió). Copias en `/tmp` del contenedor, `RG/` montado de sólo lectura. La imagen de Playwright no trae el paquete npm: se instaló `playwright@1.62.1` dentro del contenedor.

| Pendiente | Estado |
| --- | --- |
| U-N4.4: `--primario` en oscuro | Hecho. Confirma 2,49:1 y 2,23:1 (<3:1); claro 6,54 y 7,33. EJ-N4.13 `SALIDA.md` paso 15; texto ~L1049 y tramo tras el bloque del paso 9 |
| U-N4.4: EJ-N4.6 con `-p` y `0.0.0.0` | Hecho. Desde el host: 5090 da 200; 5091 publicado pero en 127.0.0.1 da 000 (rc 56). EJ-N4.6 `SALIDA.md` paso 6; texto ~L142 |
| U-N4.4: `step="0.1"` (marca en el texto) | Hecho; **contradice en parte**: Chromium marca 1.85 inválido, pero no hay `<form>` y la página guarda 1.85 m². Texto corregido; EJ-N4.13 paso 16 |
| U-N4.4 L1843 (hoy ~L1934): baja y borrado | Hecho sin corrida: la «baja» de EJ-N4.20 borra la fila (`DarDeBajaTramo.cs`), que es lo que el caso prohíbe (§4.4); la baja lógica es de U-N2.5. Un párrafo antes de la salida y la pregunta («que no se puede borrar») |
| U-N4.5: digest de PostGIS (L22) | Hecho, con el de G5 (`Costura.G5.ejecutor.md`) |
| U-N4.5: `NotAuthorized` en navegador | No hecho. El texto ya no da salida sin corrida (L57 cita la fuente; «por construcción»). Para verlo hay que poner `@rendermode` en `Routes` de EJ-N4.12, que es de G8. Se anota y no se toca |
| U-N4.6 H9: `RN99990020` | Hecho. `UltimoTramoTests.cs` L38 y L48; 4/4 en verde. El README no cambia: ahora es cierto que los códigos son del caso. Texto L94 |
| U-N4.6: `ultimo-tramo.js` L1-L2 | Hecho, igual al capítulo (`diff` vacío). **Contradice a la nota del aplicador:** la salida cambia. Huella `zn5iyrx0gt` a `vqetzeaf1n` y `Content-Length` 582 a 563. Paso 3 vuelto a capturar (`docker exec` en el contenedor del turno 1167). Pasos 1 y 2 vueltos a correr. Capítulo: la huella (2 lugares) y los tiempos del extracto |
| U-N4.6: navegador (L269) | Hecho. El módulo se pide después del `WebSocket /_blazor`; la clave queda y sobrevive a la recarga. `SALIDA.md` paso 5, README L32, cabecera L21 |
| U-N4.6 H10 y U-N4.5 L26: hash y `<rev>` | No hecho: es de la presidencia, al commit |

**Fuera de la lista, para la presidencia:**
- U-N4.4 L350: la marca «La corrección del ejemplo está pendiente de corrida». Se refiere a «Ripio» y «Tierra» en `AltaDeTramo.razor` de EJ-N4.13. La lista no pide cambiar ese código.
- U-N4.4: el Escape del menú de EJ-N4.20 sigue SIN VERIFICAR. Pide la API y la base de EJ-N4.20, que es de G10.
- EJ-N4.20 (de G10): los comentarios de `DarDeBajaTramo.cs` e `ITramoRepository.cs` dicen «regla del diccionario: un tramo con bacheos no se da de baja». El caso dice «no se puede borrar». El mensaje de la API dice lo mismo que los comentarios. No se tocó.

**`RG/` tocado:** EJ-N4.18 (`ultimo-tramo.js`, `UltimoTramoTests.cs`, `README.md`, `SALIDA.md`), EJ-N4.13 `SALIDA.md` (pasos 15 y 16), EJ-N4.6 `SALIDA.md` (paso 6). Sin bitácora (`grep`).

**Al cerrar:** `docker ps --filter name=guias-` no muestra nada mío (quedan `guias-g9-*` y `guias-id1-db-1`, ajenos). La red `guias-g11-red` se borró. Sin BLOQUEO.
