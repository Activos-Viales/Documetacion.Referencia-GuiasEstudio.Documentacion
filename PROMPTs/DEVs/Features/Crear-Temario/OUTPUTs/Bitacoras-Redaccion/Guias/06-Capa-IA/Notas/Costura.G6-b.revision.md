# Costura G6-b · revisión (fase 1328; U-N12.3 y U-N12.4)

**Veredicto: CONFORME**, con una corrección de forma hecha.

## Remisiones
La lista no pide remisiones para .3 ni .4. Cotejadas igual: los 47 `](#t-n12…|u-n12…)` de los dos capítulos tienen su ancla en la pieza, y todo `T-N12.x.y` escrito en el texto existe. La «cita de .3» del H9 de U-N12.9 es de T-N12.9.3, no de U-N12.3: no es de este grupo.

## Pendientes, contra la lista y la nota del ejecutor
| Pendiente | Comprobado |
| --- | --- |
| .3 H3, `ChatToolMode` sin red | Hecho. `ModoDeHerramientaTests.cs` (3 casos); 7+5+4+3 = 19 casos, igual a la salida (`Passed: 19`). Fila de la parte 7 de .4 (L1166) y `SALIDA.md` paso 3 coinciden. «La API nativa no tiene el campo»: confirmado en la página oficial, docs.ollama.com/api/chat (campos de `ChatRequest`: no hay `tool_choice`; `tools`: «Optional list of function tools the model may call») |
| .3 H5, cuarto caso | Hecho: bloque `claude-haiku-4-5` en `SALIDA.md`; el capítulo dice «tres primeros casos» y remite al paso 3 |
| .4 H2, ruta de la salida | Hecho: `RG/Ejemplos/06-Capa-IA/EJ-N12.5-a-7-SALIDA.md`, citada en L230, L251, L317, L428 y L513 |
| .4 H6, `--fake --verificar` | Hecho: el tramo de L251-L262 es igual al final del paso 2; L435 remite al paso 2 para 07 |
| .3 H1, H7, H8 (de la 1219) | Hecho: las cifras (3,47 a 5,43 GiB; 21 MiB; 1011 MiB; el 404) coinciden con `servidor-local/SALIDA.md`, pasos 7 y 12 a 15 |
| .3 H4 | SIN VERIFICAR con motivo (L1210, «variante SIN VERIFICAR»); sin modelo por la decisión 2 |
| `servidor-local/SALIDA.md`, «por el gateway» y «282 tokens» | Ya corregidos en la 1154; sin cambio |

## Marcas de otra fase
Ningún «pendiente de corrida», «A CONSTRUIR» ni `<!-- etapa 6: pendiente`. Los `<!-- etapa 6 -->` de remisión y de origen son la convención de toda la obra (599 en las guías): quedan para la cohesión.

**Corrección hecha:** U-N12.3 L10 («Qué deja») decía «las 16 pruebas sin modelo»; pasó a 19, como el paso 1, la apertura y el árbol.

## Código copiado frente a `RG/`
Cotejo exacto, bloque por bloque: los 12 bloques de .3 que vienen de `RG/` (EJ-N12.20 y EJ-N12.25, con `servidor-local/`) son iguales a los archivos, salvo la sangría en dos fragmentos. Los demás bloques de .3 y .4 son de Lab-Documentos (`19fa5b9`) o ilustrativos (el JSON de VS Code), y no están en `RG/`.

## Bitácora en `RG/`
`grep` de fase, turno, presidencia, mesa, despacho, carta, ejecutor, ids de fase y nombres de contenedor en los cinco archivos que tocó G6-b: no aparece nada (sólo «descarta»).

## Para otros
- U-N12.7 (G6-d): hoy no queda «16 pruebas» en el archivo; si G6-d lo cambió, conviene que el barrido lo confirme.
- `Notas/Lamina-Ecosistema.concepto.md`, elemento 8: es de la presidencia (paso 15: la interfaz no va detrás del gateway).
