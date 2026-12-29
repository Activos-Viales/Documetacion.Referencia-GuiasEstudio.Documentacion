Método: ejecutor del capítulo (carta 019 §2.2; despacho 1153, decisiones 1 a 17)
Fecha-hora: 2026-12-09T15:40-03:00
Quién: ejecutor de U-N8.1, fase 1153

# U-N8.1 · ejecución

**Sin contenedores ni turno.** Ningún ejemplo de U-N8.1 compila ni corre: EJ-N8.12 es un documento y EJ-N8.4 se verifica con git. Todo se hizo con `git` 2.47.3 en el host.

| Ejemplo | Estado | Dónde | Salida |
| --- | --- | --- | --- |
| EJ-N8.12 · AC | Construido | `RG/03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md` (5.791 car.) | `…/Tradicional-Frente-A-SDD.SALIDA.md`: 23 anclas, 0 «NO ESTÁ», en RG `b71537c` y Spec Kit `v1.4.9` (`37ab63b`) |
| EJ-N8.4 · E, contraejemplo | Publicado; Er no hace falta | `LD/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/` | Abajo |
| EJ-N8.10 · AC | A CONSTRUIR (1158) | `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md` | — |
| EJ-N8.16 · Ext | Lo cita la escritura | `https://github.com/github/spec-kit/blob/v1.4.9/README.md` (L105-L121, el ciclo mínimo), etiqueta `v1.4.9`, leída 9/12/2026 | — |

**EJ-N8.12.** La tabla B ↔ C de `RN8` §5, con `TR5` 2.3: la columna C se llama «SDD con Spec Kit 1.4.9», no «SDD estándar» (decisión 17). Suma §2, un ancla por fila (B: temas y ejemplos de la guía 3; C: archivo y línea de `v1.4.9`), y §3, lo que la tabla no dice. Decisiones técnicas, que se avisan:
- la fila «Verificación» pasa a «Comprobar que está hecho», y converge «contrasta» (despacho, línea 8);
- las anclas de `RN8` a `EQI` y `REF` (bitácora) se reemplazan por archivos de `SK` abiertos en el clon `v1.4.9`: «Un cambio» → `docs/how-to/evolving-specs.md:3` y `:28`; «Reglas de siempre» → `templates/constitution-template.md:4` y `README.md:105-106`, rotulada inferencia;
- la ausencia de «Lo que C no trae» va con su búsqueda (carta 019 §6): `git grep -i -w` de backlog, sprint y scrum en todo `v1.4.9`; 0 en `README.md` y `templates/`, 1 en `docs/` (`docs/community/friends.md:30`, comunidad); el resto, extensiones de terceros, un boletín y una prueba. Sinónimos no medidos: lo dice la SALIDA.
- El guion se probó también con un clon `--depth 1 --branch v1.4.9`, como lo correría el lector: salida idéntica.

**EJ-N8.4** (en `LD/`, `hdcm-dev/Lab-Documentos`, público según `VIS`):
- `git ls-files`: 10 archivos;
- `git rev-parse HEAD` = `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` (rama `main`, igual a `origin/main` local); último commit de la ruta: `4510b22744783386e623726eaac2e24d3716a634` (2026-11-04);
- publicado: `ls-remote` da HEAD remoto `ed622b1` (el clon está atrasado); en ese commit la API pública de GitHub lista la carpeta, y su último commit es el mismo `4510b22`. Se cita con `4510b22`, sin «Ext pendiente». `verificar.sh` no se corrió: el despacho pide sólo git.

**Al cerrar:** no levanté nada. `docker ps --filter name=guias-` muestra `guias-1154-ej20b`, de la fase 1154: es ajeno y no lo toqué. No usé el repo de trabajo de la cadena.
