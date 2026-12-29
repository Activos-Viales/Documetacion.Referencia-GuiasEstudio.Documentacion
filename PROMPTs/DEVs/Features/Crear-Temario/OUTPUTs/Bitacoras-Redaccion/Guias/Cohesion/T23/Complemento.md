# T23 · complemento (CDD como temario 2.3) · 2026-12-20 17:2x

RG al empezar: rama `construccion/2.6`, HEAD `565c482`, status vacío. Al terminar: sólo `?? Guias/Complemento-CDD/`.

## Corte (N15, marca PPS opcional en todo)
- U-N15.1 Qué es CDD y qué problema ataca: T-N15.1.1 Para qué sirve (§1) · T-N15.1.2 Tres nombres (§2) · T-N15.1.3 El problema que ataca CDD (§3).
- U-N15.2 Cómo trabaja CDD: T-N15.2.1 Las palabras (§4) · T-N15.2.2 El ciclo (§5).
- U-N15.3 Un mismo pedido, cuatro maneras: T-N15.3.1 (§6) · T-N15.3.2 La tabla comparativa (§7) · T-N15.3.3 Preguntas (§8) · T-N15.3.4 Lo que no cubre (§9).
Porqué: qué es / cómo trabaja / contraste; cada sección del autor es un tema, sin partir ni mover texto. Títulos de unidad, míos.

## Cambios al texto (renglón de la entrada → fuente)
- L1-15 frontmatter → 00-Frontmatter.md: 0.5.0, audiencia de consulta opcional, prerrequisitos con ids, traces, nucleos [N15]; L8 y L14: «SDD ágil».
- L19 aviso → en U-N15.1, con U-N8.0 y U-N14.1. L21-31 índice → lo arma armar.py.
- Encabezados `## n.` → ancla + `### T-N15.x.y` + «Marca PPS: opcional»; L109/121/135/148 → `####`.
- L35 → spec.md T-N8.2.2, plan.md T-N8.3.1, tasks.md T-N8.3.2. L37, L59, L179, L188: «sección n» → T-N15.3.1, T-N15.3.2, T-N15.2.1.
- L45 → + T-N8.1.1. L46 → «**SDD ágil**», «el dueño de producto del caso (*product owner*…)», + la línea del porqué del nombre, + T-N8.0.6, lámina «Variante: SDD ágil».
- L135 y L166 → «SDD ágil». L133 → + T-N8.2.3 y T-N8.4.2.
- L174 `tasks.md` → + T-N8.3.2; L175 «La persona con su agente» → + T-N14.5.1. L182 → + U-N14.1.
- Pie nuevo «Fuentes.» al final de U-N15.3.

## armar.py (respaldo en scratchpad t23-respaldo/complemento/)
PIEZAS `'Complemento-CDD': ('Complemento-CDD','Complemento-CDD',[],False,'.')`; AGREGADOS con U-N15.1-3 (no está en el despacho); `seccion_lamina` devuelve '' si no hay láminas; `_nucleo_de_doc` 15; PUBLICADOS ('0.5.0','2026-12-20').

## Salida
`documentos: 28 · copias: 12 · remisiones sin destino: 0 · ambiguas: 0 · ids repetidos: 0`. Escribe Guias/Complemento-CDD/Complemento-CDD.md (248 renglones); los otros 27 quedan idénticos. V3, V4, V5, V6, V7, V8, V9 VERDE; prueba_identidad 0 distintos.

## Para la presidencia
1. V1 ROJO (antes VERDE): «en la 1203» del ejemplo del autor (L156, bloque de código) entra en «fase (número suelto, posible)». Falso positivo; V1 sólo exceptúa «quien pidió». Pide excepción por contenido o que el autor cambie el ejemplo.
2. V2 ROJO (antes VERDE): 28 coincidencias «repositorio u organización privada», todas en los renglones de RG que nombran el método por su sigla, además de la ruta. Hay que decidir si la sigla del método es pública (excepción tipo D13) o cómo se nombra.
3. Choque: entrada L133 «Si la regla cambia más adelante, se crea otra carpeta de funcionalidad» y L173 «Una carpeta de funcionalidad nueva». Guía 5 L853: «Una spec nueva o una spec revisada»; guía 8, T-N14.4.3: «a una spec nueva o a la que existe, según la convención que el equipo elige · no hay valor por defecto».
4. Matiz: L45 «la herramienta que creó y mantiene GitHub»; T-N8.1.1: mantenido «by GitHub staff and the community».
5. D111: L187 «Este complemento es sólo para leer y comparar» encuadra por la práctica; no lo toqué.
6. Paso «nombre»: «SDD continuo» sigue en armar.py (seccion_lamina, LG-05), en la guía 5 y en la LG-05; el rótulo «Variante: SDD ágil» que cito depende de ese paso. Faltan también la fila N15 del temario/ART, README, glosario, CHANGELOG y la Presentación 001.
