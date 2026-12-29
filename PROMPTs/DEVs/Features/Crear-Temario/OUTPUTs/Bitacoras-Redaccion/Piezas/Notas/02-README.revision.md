# 02-Mapa-Conceptual/README.md · revisión (unidad 1, fase 1160)

Voces: un revisor de la especialidad (documentación técnica y láminas) que no escribió, V-EDL y V-NOV. Cubre G1 y G3, y G4 como lectura crítica. El umbral es PROPUESTA (PP-2): no aprueba ni rechaza. Sin cómputo: no levanté nada.

**Contra qué contrasté.**
- `LC-00.def.json` 2.1: extraje los textos de los nodos con `python3 -I` y miré los recortes Z5 y Z6 de `LC-00.png`.
- `LEEME.md` de LC-00 («Zonas») e `insumos/inventario-del-conjunto.md` L75.
- `ART` 2.1.2: §4.1.1 (L355-L366), §4.3.2 (L425-L436), §6 «Cuenta» (L1410) y §8 (L1524-L1531).
- `PLAN` §5.2 y §5.4, `TR-G5` L64, L149 y L201, el Profile y `PL` §5.1, §7 y §9.

**Lo que comprobé y está bien:**
- Las 7 zonas y su ubicación.
- Los textos de los carteles y de las rutas.
- El método, B1 a B8 y C1 a C6.
- El stack, la leyenda y las cuentas de unidades.
- La errata de N9: la lámina dice 3, 5 y 7; `ART` L365 y L436 dicen 3 y 7, y ningún capítulo de la guía 5 cita U-N9 ni T-N9 (`grep`).
- Que la guía 4 diga «sucesor» lo sostiene su capítulo.
- 10 ids remitidos, todos escritos, con su `<a id>`. Las anclas internas `mc-*` y las del marco (`mr-*`, `cde-resumen`) existen.
- En `RG/02-…` están `Mapa-De-La-Estructura-SDD.md` y su `.SALIDA.md`, y en `RG/03-…`, `Tradicional-Frente-A-SDD.md`.
- Fuera de los comentarios no hay lenguaje de la bitácora: ni fases, ni AJ-, ni `ART`, ni L…, ni hosts (`perl` sin comentarios más `grep`).
- 18.718 caracteres (`wc -m`).

## Hallazgos

**R-1 · P2 · G3 · L122 (el obrador).** «el catálogo vigente cuenta 196 ejemplos, de los que 97 se construyen». 196 y 97 son de `ART` 2.1.2 §6 (L1410). El rediseño de la guía 5, que según el despacho manda sobre `ART`, cambia el catálogo: según `TR-G5` L149 salen EJ-N8.1, 8.2, 8.3, 8.15 y 8.11, y entran EJ-N8.17 y 8.18, que `ART` no tiene (`grep -c EJ-N8.18` = 0). Además, «todos en una sola solución» se lee como los 196, y según el inventario (L75) son los que se construyen. *Dirección:* sin dar una cifra como vigente:
- o «las cifras de la lámina son de una versión anterior; el catálogo está en `Ejemplos/README.md`», con `<!-- etapa 6 -->` para la cuenta final;
- o «el temario 2.1.2 cuenta…», con su fecha.

Y «los que se construyen, uno por carpeta, en una sola solución».

**R-2 · P2 · G1, lector novato (`PL` §7) · §2.6 y §2.3.**
- El stack nombra sin explicar EF Core, Web API REST, OpenAPI, Blazor Interactive Server, MAUI, Blazor WebAssembly, `Microsoft.Extensions.AI`, Ollama, OpenStreetMap, Docker Engine y Compose. V-NOV, con C# básico, no sabe qué es ninguno.
- En §2.3, ID-2 y PdC-6 aparecen (L98) antes de que se definan (L119-L121), y Leaflet aparece en L94 antes que en L102.

*Dirección:* una glosa de pocas palabras en el primer uso: «EF Core, la biblioteca de .NET que guarda los objetos en la base», «OpenAPI, la descripción estándar de los puntos de una API», y así con los demás. Mover la definición de las integraciones y de las PdC al primer uso, o remitir allí al §2.4.

**R-3 · P3 · G3, fidelidad de la transcripción.**
- §2.5, paso 5 de la guía 5: la lámina dice «Código · implement» (C5-A) y el README, sólo «Código».
- La placa del método trae «N10 no es una guía: es el método con que se escriben todas» (Z4-SUB). El README no la da, y es la clave para entender que no hay una «guía N10».
- El parador de Mapas dice «Lo usan las guías 3, 5 y 7 · ID-3», y el README no nombra ID-3.

*Dirección:* sumar las tres cosas, cada una en media línea.

**R-4 · P3 · V-EDL · L94 y L129.**
- El punto del panel (L94) es una sola oración de más de 90 palabras, con dos listas adentro.
- El paréntesis de Spec Kit en L129 corta la oración que presenta la tabla.

*Dirección:* partir L94 en panel, consola y quién enseña cada uno. Llevar el paréntesis de Spec Kit a una oración propia, antes de la tabla.

**R-5 · P3 · G4 · §2.1, L62.** «abajo, a lo ancho, el tramo del caso»: según el LEEME, Z3 va de x=120 a x=4520, bajo la red, y no a lo ancho de la hoja (la columna derecha baja hasta 4841). *Dirección:* «abajo, bajo la red».

## Lo que no es hallazgo
- Que `LC-00.png` aparezca en la raíz de la carpeta y no en `Images/` (`PLAN` §5.2) ya va con su comentario de etapa 6.
- Las tres erratas de LC-00 van bien en comentarios.

## Quedan para la presidencia
- La cuenta final de ejemplos, después del rediseño de la guía 5 (R-1). Es de la cohesión, con la errata 2.1.3.
