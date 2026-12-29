Método: ejecutor de corridas (carta 039 §2.1; despacho 1328), fase 1328, grupo G4-b
Fecha: 2026-12-09 20:2x · Capítulos: U-N11.5, U-N11.6

# Costura G4-b · ejecutor

Lista: `Pendientes-Presidencia-G4.md` («Para la 1328» y corridas de la 1152) más los «pendiente de corrida» de `U-N11.5.aplicacion.md` y `U-N11.6.aplicacion.md`. Imágenes ya en i9dev, nada traído: `node:26.14.0-slim` (la fija el despacho 1152 para la guía 4, digest `0266f6c9…`) y `python:3.13.18-slim`.

| Pendiente | Estado | Qué se hizo |
| --- | --- | --- |
| U-N11.5 H5: `skills@1.9.1 add /ej/07-Skill-Del-Caso --list` | Hecho, turno 1431 (rc 0) | La salida confirma: «Found 1 skill», `redactar-historia-de-usuario`. Paso 4 de T-N11.5.3: la fila pasa a «La encuentra con `--list`», orden y tramo pegados, y la lectura corregida («la CLI lee su encabezado y la lista; que la instale queda SIN VERIFICAR»). En `RG/`: sección «La skill de EJ-N11.8 con la CLI» y una fila en «Resultado» de `06-Agent-Skills/SALIDA.md` |
| U-N11.5 H8 (opcional): `head -n 4` de los seis roles | No hecho, con motivo | La aplicación de la 1152 tomó la otra dirección de H8: roles anclados en los `SKILL.md` públicos @ `v7.2.1`, con URL y fecha. Correrlo pide reinstalar BMAD (red, `apt-get` de `git`) y no cambia el texto; la fase corrige y no agrega |
| U-N11.6 H2: orden con `:ro`, sin modelo | Hecho, turno 1432 (rc 0) | La orden del capítulo, tal cual: Tarea 1 y Tarea 2 PASA (0 errores), `[rc=0]`. El SIN VERIFICAR se quitó y se pegó la salida; la salida completa va en `Comparacion.md`, «Cotejo» |
| U-N11.6 H1: cotejo a `RG/` y L231 remite | Hecho, sin corrida | Sección final «Cotejo» en `Ejemplos/04-Agentes/Comparacion.md`: revisión contra la lista de la plantilla (T-N11.6.2, parte 7), con fecha. Lo cotejé yo con `grep` contra cada `SALIDA.md` y su código (elementos 4 y 8, mensajes 5 y 9, 24 + 2 skills, `809fb4e`, versiones). L231 remite al cotejo. La línea de arriba de `Comparacion.md` («no tiene `SALIDA.md` propia») se ajustó al cotejo |
| Sincronía de la celda Memoria de Agent OS (H7 de la revisión, que el cotejo de la 1220 marcó como diferencia) | Hecho | `Comparacion.md` suma «(según el script y el README, leído, no corrido: la corrida no llega a crearlos)», igual que el capítulo |
| U-N11.6 H11: nombre de BMAD | No es de esta fase | Decisión 2 de la 1220: lo unifica la 1163. Sigue «BMad Method» en `RG/` y «BMAD Method» en los capítulos |
| U-N11.6 H8: registro de la corrida 1 | No es de esta fase | Decisión 1 de la 1220: rama «no queda» |
| EJ-N11.14 completa (escritura de U-N11.5) | No es de esta fase | Decisión 11:22 de la 1152: queda en `v3.0.0` |

**Para otros grupos (no tocado):** el pedido de la escritura de U-N11.5 sobre la lista de T-N11.3.1 («y la CLI `skills add --list` la encuentra») es de U-N11.3 (G4-a), y suma texto: va a la cohesión.

**Caracteres (`wc -m`):** U-N11.5 78.776 → 79.311; U-N11.6 55.436 → 55.602. `Comparacion.md` 15.429 → 18.536.

**Encendido:** `docker ps --filter name=guias-` al cerrar: sólo contenedores de otros grupos (`guias-g2a-*`, `guias-g6e-sdk0`, `guias-id1-i5-migrar`). Los dos míos iban con `--rm` y sus turnos quedaron cerrados (terminado).
