Método: ejecutor de corridas (carta 027 §2.1; despacho 1234), grupo G7 · 2026-12-09

# Costura G7 · ejecutor (U-N4.1, U-N4.9)

Turnos 1183 (`sdk:10.0.403`, 2 CPU, 10:19–10:21) y 1194 (`playwright:v1.62.1-noble`, 2 CPU, 10:25–10:30), los dos con `--pull never`. En el segundo se bajó `playwright-core@1.62.1` de npm dentro del contenedor: la imagen trae los navegadores, no el paquete. Al cerrar, `docker ps --filter name=guias-` no muestra nada mío.

| Pendiente | Estado |
| --- | --- |
| U-N4.1: sacar «lo que escribiste sigue acá» del `<span>` de EJ-N4.4 | hecho, en `RG/` y en la copia del capítulo (L341); paso 4 corrido otra vez |
| `EJ-N4.4/SALIDA.md` y `Notas/U-N4.1.ejecucion.md` negaban su captura del paso 5 | hecho: SALIDA nueva; la nota, con una línea corregida |
| EJ-N4.4 en un navegador | hecho: el aviso aparece; con el mismo circuito, la página se conserva; con otro proceso, `rejected`, recarga y se pierde el dato. `failed` no llegó en 4 min (SIN VERIFICAR). Texto de U-N4.1 alineado (L25, L81, L318, L478, L495 y la lista) |
| EJ-N4.19: el menú no abre por foco, cierra al salir el foco, con su prueba | hecho: `Navegacion.razor` (focusin/focusout en la lista, 100 ms de espera); dos pruebas nuevas; falla provocada 6 |
| `HojaTests`: `*.razor.css`, colores con nombre, foco visible | hecho: 4 pruebas; fallas provocadas 4 (`teal` en un `.razor.css`) y 5 (`outline: none`) |
| Los tres bloques del capítulo, sin «todavía» ni «pendiente» | hecho: iguales a `RG/` (comprobado); salidas y cuentas actualizadas (35 del panel, 109 sin base, seis fallas) |
| U-N4.9 en un navegador, con captura (carta 026 §2.4) | hecho: 26 comprobaciones, 24 OK; 7 capturas. SIN VERIFICAR del capítulo: 22 → 9. Quedan el parpadeo, el lector de pantalla y siete que no dependen del navegador |
| El menú que el texto da por incorrecto (L71, L702) | hecho: el código sigue al W3C y el texto lo dice con lo medido; la pregunta de la parte 5 ya no pide corregirlo |

**Lo que la corrida contradice y no corregí** (el código que el capítulo copia sólo cambia si la lista lo pide):
1. EJ-N4.19, `panel.css`: el botón del cajón se ve a 1280 y a 992 px, con el menú anclado. `.topbar__menu { display: none; }` (L44) queda anulada por `.icon-btn`, que viene después. Arreglo propuesto: moverla después de `.icon-btn`. El texto ya lo dice (apertura y T-N4.9.2).
2. EJ-N4.4: el contador se pinta «en0segundos», sin espacios (captura `n4.4-1`). Causa probable: `display: inline-flex` en cada texto. Lo dicen la SALIDA y U-N4.1.

**No hecho (fuera de la lista o de otro rol):** el clic de EJ-N4.1 y la navegación de EJ-N4.2 en un navegador, los datos de EJ-N4.1 contra §3.1 y la variante del README con `-p` (U-N4.1 L114), que siguen SIN VERIFICAR. EJ-N4.4 tiene otro `@rendermode` que EJ-N4.1, así que su clic no cierra el de EJ-N4.1. También quedan las erratas a `ART` y `ENM-E`, las propuestas de G4, el repo de `ART` a `VIS`, H5 y H12 de U-N4.9 y EJ-N4.19 en `Ejemplos.sln`.

**Para el commit:** archivos nuevos en `capturas/` de EJ-N4.19 (7 PNG, `navegador.sh`, `navegador.mjs`, `navegador.txt`, el registro de los dos ejemplos) y de EJ-N4.4 (2 PNG). Cambiados: `Navegacion.razor`, `NavegacionTests.cs`, `HojaTests.cs`, `AvisoDeReconexion.razor`, y las `SALIDA.md` y `README.md` de los dos.
