# U-N7.3 · ejecución (fase 1151, carta 019 §2.2)

2026-12-09 14:3x-14:4x. Sin contenedores ni turno (despacho, decisión 6): verificación con bash/awk/sed/grep/diff del host. `docker ps --filter name=guias-`: 2 encendidos, `guias-g7-1155-ej-n13-1` y `guias-g7-build-1155`, de la 1155, no míos; no toqué nada.

| Ejemplo | Tema | Estado | Dónde |
| --- | --- | --- | --- |
| EJ-N7.7 (AC) | T-N7.3.3, T-N7.3.4 (épicas: T-N7.3.1) | construido y verificado, sin ejecución | `RG/Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/`: `README.md`, `Historias-Tramo-Bacheo.md`, `SALIDA.md`; fila en `Ejemplos/README.md` |
| EJ-N7.3 (E) | T-N7.3.3 | existente; no se corre | `LD/Guides/Metodologia-Agiles/Scrum-Guide/Caso-De-Estudio-1-Guide.md` (`L39-L41` las US malas, `L85-L92` las corregidas); `git rev-parse HEAD` 19fa5b9b4edd; último commit del archivo 82b2fe1 (2026-09-28); archivo limpio en el árbol de trabajo (el clon tiene borrados ajenos en `Concepts/`); `hdcm-dev/Lab-Documentos`, público (`VIS`) |
| EJ-N7.6 (AC, paso «Épica») | T-N7.3.1 | lo construye el ejecutor de U-N7.2 | no estaba a las 14:4x |
| EJ-N7.5 (AC) | T-N7.3.2 | lo construye el ejecutor de U-N7.2 | `EJ-N7.5-Idea-Y-Descubrimiento/` ya existe |

**EJ-N7.7, para la mesa de escritura:**
- Texto de HC-1 a HC-9 copiado del caso 0.2.0 (sha256 9083e966…): `diff` vacío, 40 líneas (9 historias, 31 criterios). Sin copiar: los 3 enlaces internos (queda la palabra) y «Estado del código» (no es campo de la historia).
- Ficha con los 12 campos de `TR` §5 (la plantilla todavía no estaba escrita): los del cap. 3 completos; cap. 4, 5 y 8, «se completa en el capítulo n». Criterios numerados HC-n.k = `CA-k` de la plantilla, como EJ-N5.9 y EJ-N7.9.
- **Decisión técnica (avisada):** épicas según N7 §3.2: HC-1 a HC-6, «red vial e inventario» (objetivo 1 del Plan); HC-7 (permisos), HC-8 (objetivo 2, transversal) y HC-9 (objetivo 5, operación), sin épica. Si EJ-N7.6 rotula distinto, se alinea EJ-N7.7 a EJ-N7.6.
- **Hallazgos de la verificación** (no se corrigen: el texto es del caso):
  - HC-8 no tiene «para…»; queda como ejercicio en su nota;
  - técnica en la línea: HC-7 «panel», «API»; HC-9 «contenedores»; en criterios: HC-1.2, HC-7.2, HC-7.3, HC-9.1, HC-9.3;
  - el rol «organismo» (HC-7, HC-8) es quien pide, no quien usa.
- Fallas provocadas: A, «igual o menor» → «menor» en HC-2.4 (el diff lo muestra); B, «Como sistema, quiero un endpoint POST… PostgreSQL» (pasos 4 a 6 lo marcan).
- SIN VERIFICAR: render del `mermaid` de épicas; `\b` con grep BSD (macOS).
- `SALIDA.md` nombra el caso por versión, sin ruta de la bitácora.
