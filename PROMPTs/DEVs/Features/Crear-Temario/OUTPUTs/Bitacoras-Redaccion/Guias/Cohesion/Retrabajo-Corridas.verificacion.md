Verificador global del retrabajo (carta 037 §3.7; D31 a D34) · 1400 · 2026-12-10 · no corrige

`python3 correr_todo.py` (rc 0, 42 s) sobre `RG/`, rama `construccion/escritura`, HEAD `f8544cf` y 43 entradas sin commit. Las excepciones son las del cierre (D10, D11, D13, D7). `probar.py <scratchpad>` (rc 0, 51 s): pasan las 16 pruebas (limpia, base, plantada y lista vacía).

| Control | Recuento sobre RG/ | Falla plantada (base → plantada) | Veredicto |
| --- | --- | --- | --- |
| V1 | 5.079 archivos: 0 coincidencias (12 exceptuadas) | 0 → 4; D14-D19, D11 copia y dominio: 0 → 3, 1, 1 | VERDE |
| V2 | lista: 0 en todas las clases (3 por D13); 26 repos citados, todos con respaldo público | 0 → 4; D13 otro y copia: 0 → 1, 2 | VERDE |
| V3 | 0 secretos; 456 claves de ejemplo en 194 archivos; 12 correos de ejemplo | 0 → 6 | VERDE |
| V4 | 618 .md, 12.336 enlaces (11.265 con `<a id>`, 297 por título, 774 externos); 0 rotos y 0 ids repetidos | 38 → 42 (la base no trae `Ejemplos/`) | VERDE |
| V5 | 986 citas en 50 documentos: 0 rojas (9 por D10), 720 en clones públicos, 33 externas SIN VERIFICAR, 28 sin carpeta, 4 que no son revisiones | limpia 0, plantada 2; D10 con el renglón cambiado: 0 → 1 | VERDE |
| V6 | 442 ids en 10 guías: 0 huecos (6 de la guía 7, parte 2, por D7), 0 sobrantes, 0 solapamientos; K de §4.6: 11 filas | 0 → 2; un id de la guía 7: 0 → 2 | VERDE |
| V7 | 102 capítulos: BR 7.797.169, RG 7.805.907; 0 rojos. Como alarma: 49 secciones pasan los 30.000 y 112 quedan fuera de 11.000 a 26.000 (D20) | 0 → 1 | VERDE |
| V8 | 6 de 6 rutas RL con 41 enlaces; árbol de 39 nodos; CHANGELOG con 46 enlaces y 0 rotos | 28 → 31 | VERDE |
| V9 | 7 preguntas (CON-1 y CON-2 con pasos; CON-4 a CON-8 con recorrido); 0 rojos | 0 → 2; sin el archivo: BLOQUEO | VERDE |

## Hallazgos rojos

Ninguno.

## V5 después del commit (descubre)

V5 da verde porque las carpetas de esta fase todavía no tienen commit. Con el commit, estas citas pasan a rojo y se resuelven después:
- `Arquitectura-NET-Clean-4-Panel.md` L3659, L8434 y L8572, y `Capa-IA.md` L4511: EJ-N4.20, `00047e9`;
- `Pruebas.md` L1861 y `Complemento-Mapas-Y-GIS.md` L331: EJ-N5.8;
- `Complemento-Mapas-Y-GIS.md` L2017 (EJ-N9.4), L5940 (EJ-N9.8) y L6417 (EJ-N9.9).

Las arregla el armador: `armar.py` y las pruebas, después del commit de la presidencia, como dice `Retrabajo-Corridas.armado.md` (Pendiente). Las citas a ID-1 (Entorno L2557, `95c5fdd`) y a EJ-N4.20 en `Capa-IA.md` L5468 quedan cubiertas por D10, que las exceptúa por contenido.

## U-N6.5

`compose.yaml`, `pruebas/probar.sh` e `INSTALACION.md` de ID-1 cambian en el árbol. Comparé las tres copias con `git show 95c5fdd:` y están completas, en `U-N6.5.md` y en `Complemento-Entorno-…md` de RG/.

Turno: ninguno, porque no se levantó ningún contenedor (python3 3.13.5 y git en i9dev). Saqué `docker ps -aq`, `volume`, `network` e `image ls -q` antes y después: 0 nuevos en cada una. Misma rama; sin commit ni push; sin fila en `Corridas-Pendientes.md`.
