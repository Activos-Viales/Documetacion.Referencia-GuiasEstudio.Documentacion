# G7B-4b · corridas D102 (fase 1180)

corridas-d102, dom 20/12, 10:33 a 10:40. GE: construccion/2.4, 027f662; status al empezar: el del armado (14 M y 2 ??, ajenos). Turno 2464 activo (hasta 15:57). Sin g42, sin guion.sh ni fc-demo. v0.5.3 = 48fd43b, feed local de paquetes.sh (rc 0), sin token.

| Punto | rc | Línea de salida |
| --- | --- | --- |
| 1 EJ-N13.12 | 0 | «10 comprobaciones, 0 fallas»; «OK el sobre: hallazgos.alta, alertaPlaneamiento true, sin ubicacion» |
| 2 EJ-N13.14 fotos | 0 / 0 | dotnet test «Total tests: 14» (10 + 4); curl PUT: 201 «recibida», 200 «repetida», 415, 413 «pasa de 10 MB», 422 «no es un JPEG entero» |
| 3 PdC-8 | 0 | correr.sh paso 4: 201 «nuevo» → 200 «repetido» (misma recibidoEl) → GET /envios 1 registro, agente.norte |
| 4 EJ-N4.18 §6 | — | No se volvió a correr: la salida de capacidades está entera (build -v q; tail -n 5 del registro; termina en «== FALLAS: 0»). SDK 10.0.403 declarado |

## Archivos de GE

- Cambiados: `Ejemplos/07-Movil/EJ-N13.12-Un-Toque/{tests/recorrido.mjs, SALIDA.md, README.md}` (§2, §4, §5 y §6 con la corrida nueva; la compilación nativa queda de la corrida anterior, declarada); `EJ-N13.14-Envio-A-La-API/{src/…/Program.cs, README.md (14 pruebas, curl PUT), SALIDA.md (índice nuevo + «La ruta de fotos»; CRLF de líneas sueltas pasado a LF, como lo deja git)}`; `Ejemplos/01-Clean/EJ-N4.18-Modulo-JS-Aislado/SALIDA.md` (§6 al final; no tiene índice).
- Nuevos: `EJ-N13.14…/src/EJ-N13.14.Hallazgos.Receptor/Fotos/RecepcionDeFotos.cs`, `tests/…/RutaDeFotosTests.cs`; `Integracion/Pruebas-De-Concepto/PdC-8-Captura-Sin-Conexion/{README.md, SALIDA.md}`.
- Capturas de EJ-N13.12 sin cambio (la UI no cambió).
- Control V2: 0 por clase en los 11 archivos. Repos nombrados con API private false: UICascaron-Framework/UICascaron, hdcm-dev/Lab-Documentos.

## Para el texto

- El receptor de fotos no revisa lo que sí el de UICascaron: respuesta previa que nombre la foto (404/422) y ubicación en EXIF (422). Declarado en README y SALIDA.
- PdC-8 deja SIN VERIFICAR el salto outbox → API (el simulador no envía).

## Docker (filtro av-1180)

Antes: vacío. Creados: volúmenes av-1180-corridas-nuget, -home, -npm; contenedores --rm (-fotos, -navegador, -receptor, contenedor.sh). Borrados los volúmenes sin -f. Después: vacío; diff vacío. Carpeta g7b-corridas vaciada. Respaldo de lo editado en g7b-respaldo/corridas-d102/GE/.
