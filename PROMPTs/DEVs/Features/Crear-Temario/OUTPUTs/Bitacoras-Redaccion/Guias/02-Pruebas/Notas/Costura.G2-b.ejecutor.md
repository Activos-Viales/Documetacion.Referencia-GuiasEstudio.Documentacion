# Costura G2-b (U-N5.4, U-N5.5) · Ejecutor (fase 1328)

2026-12-09, carta 039 §2.1 y despacho 1328. Turnos prioritario en i9dev: 1434 (EJ-N5.3 verde), 1451 (EJ-N5.3 falla; sale «cancelado» porque el rc 1 es el rojo buscado), 1452 (H-10), 1442 (EJ-N5.8); 1472 cancelado (abajo). Sin commit.

| Pendiente | Estado |
| --- | --- |
| EJ-N5.8, código de `LoQueLaCuentaDeLaAppNoPuedeTests` y paso 7c (U-N5.4, 1) | **Hecho.** `RollbackAsync` en un `finally`. SALIDA, paso 10: verde 10/10; falla 1, 5 rojas; 10c: tramo 1, bacheo 1, disparador `O` (los intentos se deshicieron). La fila 7c ya no dice «todo se deshace». Capítulo: clase copiada otra vez; T-N5.4.3 con la observación y la cita de `pg_trigger` (abierta hoy); L1135, «como en…». En 10b el `up` salió con 1 (la base se cortó al iniciar) y el `run` la levantó sobre el mismo volumen: está dicho en la SALIDA |
| EJ-N5.8, comentario de `compose.yaml` (U-N5.4, 10) | **Hecho**, en el archivo y en la copia. Además, la prosa «las mismas cuentas» de T-N5.4.3 |
| EJ-N5.3 como Er (U-N5.5 H-1) | **Hecho.** Nueva carpeta `EJ-N5.3-E2E-Laboratorio/` con README y SALIDA. `git archive 59399ba` y `scripts/pruebas.sh chromium` (pasó por el turno con un `docker` intermedio, sin tocar el script). SDK 10.0.405 del canal 10.0. 22/22 en verde; sin el `SaveChangesAsync` del alta, 2/22 en rojo en L59 y L166. Capítulo: dos SIN VERIFICAR quitados, cabecera «Er», tramo de salida. Fila en `Ejemplos/README.md` |
| EJ-N5.13, comentario de `compose.yaml` (H-6) | **Hecho:** «siete» |
| EJ-N5.13 `SALIDA.md` (H-11) | **En parte.** L60: dice cuál es la orden del lector y que Compose antepone `db-1  | ` (prueba: EJ-N5.8, paso 7b). L838: **BLOQUEO**. La consulta entera no quedó en ningún registro, ni en el log de la 1221, y repetirla pide una corrida |
| EJ-N5.11 README y `.env.example` (H-7) | **Hecho** en el README; `.env.example` ya estaba bien. El README también decía «primer restore» (H-6): corregido |
| EJ-N5.11 `SALIDA.md` (H-11) | **Hecho:** «con `--env-file …`, omitido en cada línea» |
| U-N5.5 H-10 (opcional) | **Hecho.** `dotnet list package --include-transitive` da `Microsoft.Playwright` 1.62.0 (SALIDA, paso 7). Se quita el SIN VERIFICAR |
| U-N5.4 H-2 y H-5, opcionales | **No hecho:** suman casos nuevos a EJ-N5.13, y esta fase corrige y no agrega |
| U-N5.5 H-2 y H-8, opcionales | **No hecho:** cambian el caso de EJ-N5.11 y piden su compose de tres servicios. El servicio de contenedores dejó de crear (abajo) |

**BLOQUEO, turno 1472.** La 2.ª corrida limpia de 10b y la de H-11 (n513) no corrieron. Desde las 20:56, `compose up` queda en «Creating» y no crea el contenedor. Pasó con el mío (15 min) y con el de INT (20 min o más). `docker ps` responde y no hay creaciones. Paré mi compose, cancelé el turno y borré la red. **Queda el volumen `guias-g2b-n58_datos`:** el daemon lo da «in use» por un contenedor `7f78ec219c7a…` que no existe, a medio crear. Lo tiene que ver INFRA. No lo rodeé.

**Cohesión (1163):** T-N5.4.3 suma unos 1.000 caracteres (el bloque de 10c) y T-N5.5.1 unos 1.000 (el tramo de la falla de EJ-N5.3). U-N5.4: 136.277 → 137.643. U-N5.5: 92.443 → 93.498.

**Fuera de mi grupo:** EJ-N5.12 (U-N5.8, G2-c) y la cabecera de T-N5.1.1 (G2-a). EJ-N5.11 sigue fuera de `Ejemplos/README.md` y de `Ejemplos.sln`; no estaba en la lista de la 1328.

**Encendido:** ningún contenedor `guias-g2b*`. La red se borró; el volumen, como arriba.
