Método: ejecutor de corridas (carta 039 §2.1; despacho 1328) · 2026-12-09 20:28–20:40 · grupo G7-a (U-N13.1 a U-N13.4)

# Costura G7-a · ejecutor

Lista: «Para la 1328» de `Pendientes-Presidencia-G7.md` y los pendientes de `U-N13.1` a `U-N13.4.aplicacion.md`. P0, EJ-N13.6/7 (token), EJ-N13.14 y EJ-N13.10 son de G7-b: no los toqué.

| Pendiente | Estado |
| --- | --- |
| EJ-N13.1 §6, rótulos (H2 de U-N13.1) | Hecho: las líneas `$` son las órdenes de `dentro.sh` (1155); la salida no cambió |
| EJ-N13.1, `diff` y `sha1sum` de `MauiProgram.cs` y `AndroidManifest.xml` (H1 de U-N13.2) | Hecho sin contenedor, sobre la app de la 1155 (intacta desde `dotnet new`): iguales a `v0.1.3`. `SALIDA.md` §7. U-N13.2: 2.1 y 2.2 sin SIN VERIFICAR, con el tramo |
| EJ-N13.1, `grep RunAOTCompilation` (H4 de U-N13.1) | Hecho: `20: …false…`. §7. U-N13.1 sin SIN VERIFICAR, con el tramo |
| EJ-N13.1, vuelta de segundo plano (U-N13.2) | Hecho en un emulador de hpdev (API 33, WebView 109) con el APK de la 1155: `app: reanudada` y el mismo pid. §8 y T-N13.2.4 punto 4. **El bloqueo de 5 min queda SIN VERIFICAR**: `AlVolverAlFrente` no hace nada si la app no usa cuenta |
| EJ-N13.3, dos `git grep` | Hecho, sin contenedor: rc 1 en `e63fe48` y `v0.1.3`, también con `-i`. `SALIDA.md` §9. U-N13.3 L95 y L566 citan la corrida |
| EJ-N13.3, logcat del 403 (opcional) | No hecho. Hace falta el contenido instalado y un pedido a otro origen provocado desde la página: es un ejemplo nuevo. Sigue SIN VERIFICAR |
| U-N13.4 H4, captura «No disponible» | Hecho. `camara-no-disponible.mjs` (nuevo, en EJ-N13.3), Playwright con el puente simulado sobre el v1 publicado de la 1155. Texto pegado en T-N13.4.2 punto 3; `capturas/14-…png` y `SALIDA.md` §8 |
| U-N13.4, «ninguna corrida ejecutó recorrido L160» | **Contradicho** por EJ-N13.3 §7, que muestra esa comprobación en OK. Corregido en T-N13.4.2 parte 4 |
| U-N13.4 H6, compuerta tras sumar una pregunta | Hecho: `e63fe48` con `git archive` dos veces (la base, sin tocar, y la copia con `v3.json` = v2 más `observaciones`, opcional), `FC_GATE_BASE=/base ci-local.sh --hasta 4` en `sdk:10.0.403`: 194/102/73 en verde, rc 0, `contrato.json` igual. Pegado en T-N13.4.3. **Sin lugar en `RG/`**: el tema no tiene ejemplo con id. La salida completa está en el borrador. Para la presidencia: sumarla a `EJ-N13.10/SALIDA.md` (de G7-b) o dejarla así. No se provocó un rojo |
| U-N13.4 H5 (menor), `dotnet new` con `contenedor.sh` | No hecho. `contenedor.sh` lanza su propio `docker run`, fuera de `correr-con-turno.sh` (019 §8). Sigue SIN VERIFICAR |

**Turnos.**
- 1445, i9dev, prioritario 2/4, H6: terminado.
- 1447, i9dev, prioritario 2/4, H4: terminado.
- 1456, kvm, hpdev, 3/7, emulador `guias-emu-1328a`: cerrado.

Para el emulador, emu-slot concedido y bajado con `recurso.sh emu bajar`; el contenedor y su volumen `-home` se borraron. Queda su `.env` de noVNC en `/vm/contenedores/emuladores-hpdev/`, como el de la 1155.

**Al cerrar (20:39).** `docker ps --filter name=guias-`:
- i9dev: sólo `guias-g2c-*`, que no es mío;
- hpdev: vacío; emu-slot en uso 0.

En `RG/` no hay host, turno ni fase (`grep`).

**Archivos en `RG/`.**
- `EJ-N13.1`: `SALIDA.md` (§6, §7 y §8) y `README.md`.
- `EJ-N13.3`: `SALIDA.md` (§2, §8 y §9), `README.md`, `camara-no-disponible.mjs` y `capturas/14-formulario-camara-no-disponible.{png,txt}`.

**Borrador:** `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/g7a-1328/`.
