Método: armador de las láminas del cierre (carta 037 §3.5), vuelta 1 · 2026-12-10 · Sin copiar a `RG/` · Diff: `diffs/cierre-armador-laminas.diff`

## Por lámina (en `LAM/<carpeta>/`; SVG con su generador; PNG con `armado/laminas/render.sh`)

| Lámina | Qué | SVG |
| --- | --- | --- |
| LG-01 | Paso 24 + T-N2.9.4; verificador: 124 temas | cambia |
| LG-02, LG-07 | D16: rojo «SIN LISTA»; LG-07 lee `LG07_PRIVADOS` | no |
| LG-03 | D14: sin `fuentes.trazado`; el verificador lo recibe con `--trazado` (`verificar_todas.py` lo pasa); `lg03.py`:L320 sin «despacho de la 1151» | igual |
| LG-04 | Paso 3 + T-N11.3.4 y EJ-N11.17, con el texto de U-N11.3:L732 y L736; D16 | cambia |
| LG-05 | D14: 60 «ART §» de las anclas pasan a «temario, U-N8.0», «temario, N8»…; D15: la §2 de `TR5` menos sus «Nuevos» (§3), y el título con «Variante: SDD continuo»; D16 | igual |
| LG-06 | D14: «la historia del temario (N12)»; `lg06.py`:L329-L331 sin «la 1325» | cambia |
| LG-08 | D8: «en lo leído, la trata un solo analista» (U-N14.1:L471); EQ-8: los PR contra la rama de la spec quedan sin regla (U-N14.6:L720). El control 14 lo compara con el capítulo | cambia |
| LG-ENT | D14: «Versión fija: postgis/postgis:18-3.7» (capítulo L889); D16 | cambia |
| LG-MAP | D14: «(temario, N9)» y las 7 «ART, T-N9…» sin sigla; D16 | cambia |

Cada LEEME suma su línea. `laminas_rg.py` (L101-L113): la poda y el control del generador público suman lo que mide V1 (número suelto, «ART §», la mesa, rutas). Con un generador con bitácora, BLOQUEO.

## Pruebas

- `verificar_todas.py`: 12 verdes. La LG-05E necesita `LG05E_SPECKIT`; con un clon en `37ab63b`, verde. Con `--vacia`: 12 rojas.
- **Fallas plantadas**, en copias fuera de `LAM/` (`plantar.py`, en el scratchpad): 14 rojas por su motivo y 6 copias sin cambio verdes. Las rojas:
  - quitar T-N2.9.4 o T-N11.3.4;
  - la lista vacía en LG-02, 04, 05, 07, ENT y MAP, y un término de la lista en la LG-07;
  - el título de la LG-05 sin su alcance, o sin T-N8.1.2;
  - la LG-03 sin `--trazado`, o con la ruta en la definición;
  - la LG-08 con el texto viejo, o EQ-8 sin la rama.
- **V1 y V2 sobre una simulación de lo que lleva `laminas_rg.py`** (36 archivos):
  - antes: V1 da 59, las mismas del relevamiento;
  - ahora: 0 y 0;
  - el `laminas_rg.py` nuevo, contra las láminas viejas, ve las 8 dibujadas y los 2 generadores.
- Recortes de los PNG de LG-01, 04, 08 y MAP: sin pisadas.

## Abierto

- No subí versiones. La LG-08 no puede: su rótulo lo fija la §6 del trazado.
- La LG-03 conserva `fuentes.art` (`../../../ARTIFACTs/…`). V1 no lo marca y D14 no lo nombra.
- El armado tiene que volver a correr `laminas_rg.py` para que esto llegue a `RG/`.

Sin corridas pendientes, BLOQUEO ni commit.
