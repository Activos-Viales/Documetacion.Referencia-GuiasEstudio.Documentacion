# Verificación final de la guía 3

## Fase 1151 (2026-12-09, sin cómputo)

**1. Capítulos y notas: CONFORME, con una salvedad.** `ls`: U-N7.1 a U-N7.7, `G3-Pruebas.md`, `00-Como-Leer.md` y `00-Frontmatter.md` están, y en `Notas/` hay un `.aplicacion.md` para cada capítulo, también para G3-Pruebas y 00-Como-Leer. La salvedad: `00-Frontmatter.md` no tiene nota de aplicación. La carta 019 §3 no le asigna mesa: queda asentado. El largo, medido con `awk` por `###`/`##` y con `wc -m` sobre la sección mayor: el máximo es T-N7.5.1, con 24.848; le siguen T-N7.3.3, con 21.369, y T-N7.7.3, con 15.362. **Ninguna sección pasa de 30.000**; las notas lo dicen: U-N7.1, U-N7.3, U-N7.4, U-N7.5 y U-N7.6 `.aplicacion.md` («ninguna pasa de 30.000»). Las secciones que quedan debajo de 11.000 están declaradas por la decisión 8 (U-N7.1 y U-N7.6).

**2. RG sin rastros de bitácora ni secretos: OBSERVADA.** `git status --porcelain -uall` da 145 entradas en la rama `construccion/escritura`, de las cuales 120 son de otras guías (02-Pruebas y 07-Movil). De esta fase:
- `Ejemplos/03-Tradicional/` (6 ejemplos, 19 archivos);
- `Ejemplos/README.md` (+6 filas EJ-N7);
- `02-Mapa-Conceptual/mapa-simple.png`.

Busqué con `grep -E` fase NNNN, turno, sesión, nombres de host, workspace-dev, K-/P-/PN-/AJ-/PP-n, presidencia, carta 0nn, INFRA, bitácora y rutas /vm_ext y /home. Las coincidencias son contenido del caso («la sesión» de trabajo y el «turno» de integrador del Plan) o la orden de autochequeo de cada `SALIDA.md`. No hay ids de la bitácora. Tampoco hay secretos (password, token, key, ghp_, cookie) ni ningún `.env` o archivo de cookies en estos archivos. `Ejemplos.sln` no trae EJ-N7 (0 coincidencias). **Lo observado:**
- En la raíz de RG quedaron tres residuos de trabajo del EJ-N7.10 (14:51), sin seguimiento:
  - `plan.md`, idéntico a `Plan-Por-Horas-Porcion-B.md`;
  - `porcionC.md`, una variante del `gantt`;
  - `simular.py`, que está truncado.

  No van en el commit. No los borro: decide la presidencia.
- Detalle menor: las `SALIDA.md` de EJ-N7.7 y EJ-N7.10 dicen «Quién: el ejecutor del capítulo U-N7.x». Es un rol, no un id.

**3. Contenedores: CONFORME.** `docker ps -a --filter name=guias-` no devuelve nada.

**4. Mapa y guía 5: CONFORME.**
- `file`: `02-Mapa-Conceptual/mapa-simple.png` es PNG de 2732 x 3068 RGB, de 378.996 bytes.
- Busqué «guía 5», «puente», «bajada/baja a spec», «elemento 20» y «hermana». Todas las líneas «Con C» contrastan B con C y remiten a la tabla B ↔ C por id (U-N8.1 y T-N8.1.1, marcados para la etapa 6). Ninguna dice que la historia baje a una spec.
- `00-Como-Leer.md`:58 describe la caja como «otra línea, como contraste» y aclara «La guía 3 se lee entera sin la 5».
- El frontmatter sólo lista la guía 5 en `related`.

Cierre: la fase queda conforme en 1, 3 y 4. El punto 2 queda observado por los residuos `plan.md`, `porcionC.md` y `simular.py` en la raíz de RG, que hay que dejar fuera del commit y retirar.
