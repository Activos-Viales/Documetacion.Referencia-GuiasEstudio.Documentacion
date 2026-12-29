# U-N4.4 · Costura con EJ-N4.20 · Ejecución (fase 1215, pieza 6)

2026-12-09. Ejecutor (carta 019 §2.2; despacho 1215, pieza 6). No pisa `U-N4.4.ejecucion.md` (1146).

**No hubo nada que correr.** EJ-N4.20 ya existe, con `SALIDA.md` (corrida del 2026-12-09, 08:19 a 08:23; sdk:10.0.403 y postgis:18-3.7). Ruta: `RG/Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/`; revisión `73a6603` (`git rev-parse HEAD` en `RG/`: 73a6603388762ede85c8c4e319fe4eebd06f936d), carpeta sin cambios. Sin turno ni contenedores; sin volúmenes `guias-`.

| Ejemplo | Estado | Salida |
| --- | --- | --- |
| EJ-N4.20 (AC) | construido y corrido (1147): sin corrida nueva | `SALIDA.md`; ver abajo |

**Lo que el ejemplo muestra, con su tramo (para las cuatro marcas de T-N4.4.6, ~L1783, L1819, L1845, L1869)**
- La fila, en orden: `a:ver, button:editar, button:mas, button:baja` (paso 4, prueba `La_fila_ver_y_editar_con_iconos_y_la_baja_aparte_en_el_menu`, L165-L167; resumen L56). La misma prueba afirma que el panel del menú tiene `hidden` y que «ver» tiene `aria-label="Ver el tramo RN99990020"`. Ver es enlace; lo que cambia estado, botón.
- La baja en «⋮»: en el HTML del panel, cada fila dice «(menú «⋮»: Dar de baja, oculto)» (paso 10, L608-L640).
- La guarda que nombra el tramo: «¿Dar de baja el tramo RN99990030?», «Cancelar» `btn--secundario` y «Dar de baja» `btn--danger` (paso 4, L154-L158).
- Baja rechazada sin acuse: «No se dio de baja: El tramo RN99990020 tiene bacheos: no se puede dar de baja.» (paso 8, contra la API real, L560-L565).
- En curso: «Dando de alta…» con `disabled` y `aria-busy="true"` (paso 4, L185-L187); «Cancelar» también deshabilitado (L58).

**Lo que el ejemplo NO muestra (queda criterio del material, SIN VERIFICAR; PLAN:L366)**
- Los huecos inertes: todas las filas tienen las cuatro acciones. El tramo con bacheos conserva «Dar de baja» activo y es el servidor el que la rechaza (paso 8). La pregunta guía sobre «el hueco de la baja» no tiene respuesta medida en EJ-N4.20: la pista no puede apuntar a una salida.
- La primaria arriba y abajo en un editor largo: el modal de edición lleva «Guardar cambios» sólo en el pie (`AbmDeTramos.razor` L241-L243).
- Que en curso se deshabiliten también «editar» y «⋮» de la fila: está en el código (`disabled="@enCurso"`, L101 y L106), pero ninguna prueba lo mide.

**Para la mesa:** las cuatro marcas están todas en T-N4.4.6 (el despacho nombra también .4.3 y .4.4; el `grep` sobre EJ-N4.20 no da marcas allí). EJ-N4.20 es de U-N4.3: el enlace va por id.

`docker ps --filter name=guias-`: vacío; no levanté nada. Sin BLOQUEO.
