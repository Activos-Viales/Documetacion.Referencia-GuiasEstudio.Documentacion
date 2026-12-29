# PdC-9 · Recibido (etiqueta levantar)
Inicio 2026-12-22 12:54:28 · Fin 2026-12-22 13:02. Turno 2660 = `activo` antes del primer contenedor (salidas/15). Clon /vm/wt/pdc9/repo en id1-i5 = e06c32b, push a SIN-PUSH.

## Pasos (salidas en /vm/wt/pdc9/notas/salidas/)
| # | Orden | Resultado |
| --- | --- | --- |
| 15 | turno, imágenes tramos-*:ETIQUETA_ID1 y volúmenes previos | activo, 0, 0 |
| 16 | A) PdC-1 `desde-cero.sh /vm/wt/pdc9/repo id1-i5 /vm/wt/pdc9/cero viales.env -f limites.yaml`, INTEGRACION_EXTRA=limites-integracion.yaml | rc 0: base migrada y sembrada; probar.sh 96 bien, 0 mal; integración 110/110 + DesdeCero en verde; paso 7 (volumen cargado) da rojo como se espera; baja con -v y borra imágenes |
| 17-19 | B) INSTALACION §8, `-p guias-pdc9`, limites.yaml al final: previo, build --no-cache, up -d --wait | 0 volúmenes; build rc 0; up rc 0 al primer intento (sin unhealthy) |
| 20 | etiquetas y límites | db 2 CPU/3 GiB, api y panel 1 CPU/2 GiB, infra.dueno=Activos-Viales, infra.tarea=turno-2660, sin GPU |
| 21 | `COMPOSE_PROJECT_NAME=guias-pdc9 probar.sh <API_PUERTO> <PANEL_PUERTO> viales.env` (puertos leídos del archivo, sin imprimir) | 96 bien, 0 mal, rc 0 |
| 22-23 | down -v; up -d --wait (base nueva) | rc 0, 0 |
| 24 | aceptación con integracion.yaml + limites-integracion.yaml, informe en /vm/wt/pdc9/informe | rc 1; suites 57+31+13+121+69+13 = 304 en verde, 5 ignoradas, 0 en rojo; no aceptadas sólo por HC-7.3 (sin caso), HC-8.3, HC-9.1 y RNF-M.1 (parciales) |
| 25 | down -v final | 0 contenedores, 0 volúmenes; quedan tramos-api y tramos-panel con la etiqueta de viales.env |

A y B en serie. Cambios a ordenes.sh: no se borraron las imágenes al final (las pide la parte siguiente); los registros se guardan sin los valores de claves (trabajo/correr.sh).

## Contra el traspaso
- §4 punto 3 y firma 1: PdC-1 rc 0 y 96/96. Coincide.
- §4 punto 4 y firma 2: aceptación sobre otra base nueva, 0 en rojo, rc 1 por los 4 criterios de D1. Coincide.
- §1 «309 pruebas en verde»: son 304 en verde y 5 ignoradas (pregunta 3, confirmada).

## Firma de recibido (sobre id1-i5)
- [x] 1. PdC-1 desde clon limpio: rc 0, probar.sh 96/96 (salidas/16; además 21).
- [x] 2. Aceptación sobre base nueva: 0 en rojo, rc 1 por HC-7.3, HC-8.3, HC-9.1, RNF-M.1 (salidas/24).
- [x] 3. D2 y D3 (parte preparar, salidas/05, 06).
- [x] 4. grep de claves sólo nombres (salidas/09).
- [x] 5. ADR de §2 y fuentes de §3 abiertas (salidas/04, 12).

## Preguntas
8 en total, ninguna nueva en esta parte; la 4 (corrida sobre e06c32b) queda resuelta probando. 2 datos inexactos o viejos y 6 faltas de una línea (notas/preguntas.md).
