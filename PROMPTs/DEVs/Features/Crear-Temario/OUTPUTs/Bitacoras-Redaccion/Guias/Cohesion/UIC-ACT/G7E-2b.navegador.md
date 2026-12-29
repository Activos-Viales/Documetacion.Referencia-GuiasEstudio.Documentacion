# G7E-2b · navegador (1987)

Sáb 19/12, de 09:40 a 09:4x. v0.5.1 (tag 46cf931, commit 60bacf4), `git archive` a `g7e-2b-navegador/`. Turno 2408 activo hasta 11:39, comprobado antes de correr; los tres contenedores fueron en él, con 2 CPU, 4 GB y las etiquetas. No se pidió otro turno. Rama construccion/2.3. Puertos: no se publicó ninguno; el `.mjs` sirve en 5101 adentro del contenedor.

| Punto | Estado | rc y línea |
|---|---|---|
| 1 recorrido | hecho | publicar rc 0 «UICascaron.Content -> /trabajo/sl/»; recorrido rc 0 «171 comprobaciones OK, 0 fallas» (168 + 3 del menú ⋮) |
| 2 capturas | hecho | 35: 21 iguales; 13 con otro hash; 1 sin par (43, 412×520). Se reemplazaron 10, con su `.txt`: 41 con «Diagnóstico» y 9 con «2.3.0». Quedan 04, 12 y 13: cambian la hora o el momento, no la versión. No hay pantallas nuevas. Hay 37 PNG, todas de 412×915 |
| 3 `.mjs` | hecho | rc 0 ««Detalle técnico», abierto: Esta versión de la app no trae «camera.capture»…»; la 14 es igual byte a byte |

«Diagnóstico» se ve en el simulador: la opción la decide `MainLayout.razor:L61` (`PuedeAbrirDiagnostico`, `BridgeSession.cs:L157-158`, puente ≥ 2.3.0), y el simulador informa 2.3.0 por defecto (`puente-simulado.js:L72`). Con `?puente=2.2.0` no aparece: lo comprueba el recorrido, sin captura.

## Versiones
fc-demo-build:f327f6144f9b: la huella del Dockerfile de la v0.5.1 es la misma; no se construyó. Playwright v1.62.1-noble@sha256:dcc5531e…, playwright-core 1.62.1. Puente 2.3.0, que es el valor por defecto del simulador. El contenido no usa paquetes, así que no se armó el feed; `tokens.py` y la plantilla no se usan en este ejemplo.

## Archivos de RG cambiados
`EJ-N13.3/SALIDA.md`: §12 «Corrida con UICascaron 0.5.1» y su entrada en el índice. En `capturas/`, 10 PNG y sus 10 `.txt`: 01, 02, 07, 08, 10, 10b, 22-…-del-sistema, 27, 41 y 42.

## README de EJ-N13.3
v0.5.1 como la que instala el lector, con `git checkout -q v0.5.1`; 171/0; el menú ⋮ con «Diagnóstico» primero (41); «puente 2.3.0» en Inicio y en el mensaje de 08. El `.mjs` sigue como en la 0.5.0.

## Para UICascaron
- La versión hizo lo que anunciaba: la opción aparece con 2.3.0 y no con 2.2.0.
- `recorrido.mjs:L371`: el texto de la captura 41 sigue diciendo sólo «Versiones», pero la imagen ya muestra «Diagnóstico».
- La 04 depende del momento: en la v0.5.0 salió «se está enviando» y en la v0.5.1, «Enviado a las …».
- La cifra del recorrido es 171.

## Docker
Filtrado por av-1987-navegador, antes = después, con la diferencia vacía. Se borraron, sin -f, los volúmenes `av-1987-navegador-nuget` y `-home`. El filtro av-1987 muestra los `av-1987-lector-*`: son del otro grupo y no se tocaron. La carpeta del scratchpad quedó vacía.
