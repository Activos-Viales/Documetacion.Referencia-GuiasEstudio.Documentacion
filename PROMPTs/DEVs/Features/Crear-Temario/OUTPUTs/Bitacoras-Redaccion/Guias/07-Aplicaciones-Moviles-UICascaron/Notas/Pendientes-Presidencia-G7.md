# Pendientes de la presidencia · guía 7 (aplicaciones móviles con UICascaron)

Lo que las mesas de la guía 7 dejaron para la presidencia. Cada punto dice quién lo toma: la **1328** (costuras: corridas y cambios en `RG/`), la **1163** (cohesión) o **UICascaron** (lo que es del framework). Fuente de cada punto: `Notas/<capítulo>.aplicacion.md`, `EJ-N13.7.emulador.md` y `Verificacion-Fase.md`.

## 1155 (U-N13.1 a U-N13.7, la parte 1), cerrada a las 15:42 del 9/12 · commit `e22d41d`

Son 30 agentes: 1365,9 contra 1400, 0,98×. El verificador da CONFORME en los cinco puntos. La vuelta atrás de EJ-N13.7 corrió completa en el emulador con la 0.1.3, con cinco capturas, y el turno kvm 1294 está cerrado. T-N13.6.5 sigue la rama sin cuenta (P-8). No quedó nada encendido en i9dev ni en hpdev.

### Decisiones de la presidencia (15:4x)

1. **T-N13.5.3, parte 4, se queda en la parte 1** y no pasa a la 1180. La corrida con la 0.1.3 está hecha. Falta pasarla a la `SALIDA.md` (el P0 de abajo), y eso es trabajo de costura.
2. **Las cabeceras siguen `TR` §3** («Escenarios: E5», E5·C2), con el criterio de las guías 2 y 3. El hallazgo 12 de U-N13.5 y la celda E4 de U-N13.3 quedan como están.
3. **El H4 de la plantilla 0.1.3** (`publicar sin-listo` avisa «Listo» de todos modos) es de UICascaron: se le reporta. La guía documenta la adaptación de dos líneas en `MainLayout.razor` como lo que hace el lector hasta que el framework lo corrija.

### Para la 1328 (corridas y `RG/`)

- **P0 · EJ-N13.7, `SALIDA.md` §7: la corrida con la 0.1.3.** Se arma con lo que quedó registrado; no se vuelve a correr:
  - la nota `Notas/EJ-N13.7.emulador.md`;
  - los registros de `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/g7emu-1155/` (`receptor.log`, `build.log`, `ev/`, con los logcat tapados);
  - la transcripción del agente «emulador EJ-N13.7» del run `wf_34e8c99f-67a`.

  Lleva las órdenes como las corre el lector, con la adaptación del H4, y las cinco capturas «0.1.3-*». Después, T-N13.5.3 parte 4 pasa a citarla como corrida. Si un dato no está en esos registros, queda SIN VERIFICAR.
- **EJ-N13.1:**
  - la `SALIDA.md` §6 todavía tiene los rótulos del H2 (U-N13.1);
  - sumar el `diff` y el `sha1sum` de `MauiProgram.cs` y `AndroidManifest.xml`, y la vuelta de segundo plano (U-N13.2);
  - el `grep` de `RunAOTCompilation` (H4 de U-N13.1), pendiente de corrida.
- **EJ-N13.3:** las dos búsquedas `git grep` (`BlazorWebView` y `rendermode`; hoy rc 1) en la `SALIDA.md`. Opcional: un logcat que muestre el 403.
- **U-N13.4:** la captura de «No disponible» (H4) y la prueba del contrato después de sumar una pregunta (H6).
- **EJ-N13.6 y EJ-N13.7:** el paso 1 con token no es igual en las dos `SALIDA.md`. Se alinea con la receta de UICascaron (`Insumos-UICascaron.md`).
- **EJ-N13.14** (U-N13.6):
  - las corridas del token vencido (H7), del token sin `sub` (H8) y del `docker run` del README con montaje de escritura (H3);
  - `envios.db` va a `.gitignore`;
  - las tres órdenes que faltan en la `SALIDA.md`.
- **EJ-N13.10** (U-N13.7): las órdenes de comparación del H4 y la salida de `patch -p1` con `patch --version` (H8). Sólo hacen falta `git`, `patch` y `diff`.

### Para la 1163 (cohesión)

- **Sección de más de 30.000:** T-N13.6.3 (39.796), por dos archivos enteros y las órdenes.

### Para UICascaron

- **H4, plantilla 0.1.3:** `publicar sin-listo` avisa «Listo» igual. El `#if !CONTENIDO_SIN_LISTO` está en `BridgeSession.cs` del paquete `Content.Kit`, que se distribuye compilado, y la app define la constante sólo en su proyecto de contenido. Reportado.

### UICascaron responde la consulta 48 (15:4x), cerrada

- **La causa es la que se vio, y la falla es más amplia:** «sin Listo» también falla en la PoC del framework. UICascaron la registró como **R-0012** y la corrige en la **0.1.4**, en la fase 1385, que todavía no tiene fecha.
- **Decisión de la presidencia: la adaptación de `MainLayout.razor` va como rodeo declarado.**
  - En `RG/` se escribe «falla conocida de la 0.1.3, que se corrige en la 0.1.4; este rodeo se quita al subir a la 0.1.4».
  - **No se nombra `UICascaron.Documentacion` ni la ruta del reporte**, porque es privado y no está en `VIS` como público. El número R-0012 queda en esta nota y en las notas de la 1328.
  - Lo aplica la 1328 en T-N13.5.3 y en el §7 de EJ-N13.7.
- **El paso 1 con token** se alinea con `Insumos-UICascaron.md`, como se pensaba.
- **Para la 1163:** sumar `UICascaron.Documentacion` a la lista de términos privados de V2.
- **Cuando salga la 0.1.4,** UICascaron avisa. Entonces se quita el rodeo y se vuelve a correr EJ-N13.7, con el turno kvm de 3 CPU y 7 GB.
