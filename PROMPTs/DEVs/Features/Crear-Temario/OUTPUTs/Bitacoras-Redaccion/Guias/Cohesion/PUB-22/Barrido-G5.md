# Barrido G5 · publicación 0.2.0 (temario 2.2) · g5

**PASA.** HEAD auditado: `031cf01` (construccion/2.2, status vacío), contra origin/main tras fetch. Sáb 19/12/2026, 09:00 a 09:20.

| Punto | Qué se miró | Cuántos | Resultado |
|---|---|---|---|
| 1 V1–V9 | correr_todo.py | 9 | verde los 9. V1: 12 por excepción, todos «quien pidió» del dominio (D11) y en archivos que la publicación no toca (ya en main); el encargo decía 7. V2: 3 (D13) |
| 2 Mensajes | git log origin/main..construccion/2.2, V1 + lista V2 (en memoria) + hosts, IP, rutas, tokens | 11 commits | 0 hallazgos; autor genérico |
| 3 Imágenes | name-status *.png/jpg/svg | 12 (4 A + 2 svg A, 6 M) | ninguna captura en Ejemplos/ ni Integracion/; todas láminas generadas. Nuevas abiertas: LG-01E-pantalla y LG-06E-pantalla (también nueva, no estaba en el encargo): sin hosts, IP, rutas, personas ni cuentas; única URL, platform.claude.com |
| 4 Tamaños | cat-file -s de lo agregado o cambiado | 119 archivos, 0 borrados | mayor 15,7 MB (LG-01.png), ninguno de más de 50. Sube 54,5 MB (49,8 PNG); neto sobre main +13,3 MB (+12,4 PNG) |
| 5 Etiquetas | git grep id1-i*, id2c-i*, v*; tag; ls-remote | 8 propias | las 8 en local y en origin, mismo commit. Las v* son de terceros; v0.2.0 de UICascaron = 252f9ca, confirmado en el clon |
| 6 README/CHANGELOG | diff y lectura | 2 | «0.2.0 · 2026-12-19 · temario 2.2», guías 1, 6 y 7; sin «Sin publicar» ni nada de la construcción |
| 7 Guía 7 | diff Guias/07-* y Ejemplos/07-Movil, más todo el diff agregado | 16 archivos, 1161 renglones (+16294 en total) | 0 de V1/V2. IP: 127.0.0.1, 0.0.0.0 y números de versión. Contenedores fc-demo-build, fc-demo-receptor, fc-npm, fc-content-navegador, FC_NUGET: los nombra UICascaron v0.2.0 (guion.sh, contenedor.sh, probar-en-navegador.sh), no la construcción. «Bitacora» es una clase del ejemplo de EF. Usuario como `<usuario>` |

## Observaciones (no frenan)
- `id1-i1` → fd95a76 no es ancestro de main ni de construccion/2.2: llega sólo por la etiqueta, que ya está en origin con el mismo commit. Ya estaba así antes de esta publicación y la citan 5 archivos de main (Integracion/ID-1-Compromiso-Desde-Cero/README.md:L14, L27). Si se quiere que la alcance una rama, lo decide quien lleva ID-1.
- V1: el aceptado de D11 dice 7 y la corrida da 12; las 12 son de la misma clase y de archivos sin cambios. Conviene alinear la cifra en D11 (presidencia).

Sin cambios en el repo. Cierre: `status --porcelain | wc -l` = 0; `rev-parse --short HEAD` = 031cf01.
