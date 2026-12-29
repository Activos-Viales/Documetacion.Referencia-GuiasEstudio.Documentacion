Lector, tramo 2 de 2 · `04-Agentes` · U-N11.5, U-N11.6 · 1163 · 2026-12-10
Leído antes: `TR` §1, §2 y §4; `PLAN` §4.2; `Aplicacion-Cruces.md`; `Pendientes-Presidencia-G4.md`.

## Hallazgos

| # | Tipo | `archivo:L` | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | VOC (V1) | U-N11.5:L650, L690; U-N11.6:L376, L427, L463 | «`autorAlta` con el nombre de la cuenta de quien pidió. Si no sabés quién pidió» | Lo marca V1 (despacho §4). El despacho §3 dice que en `RG/` aparece una vez, pero `grep -rn --exclude-dir=.git 'quien pidió' RG` da 9: `Ejemplos/04-Agentes/06-Agent-Skills/registrar-bacheo/SKILL.md:18`, `.../references/formato-del-registro.md:15`, 6 en `Ejemplos/05-SDD/` e `Integracion/ID-2…`. A LA PRESIDENCIA: «quien hizo el pedido» en el capítulo y en el ejemplo (el ejemplo, a `Corridas-Pendientes.md`), o dejarlo con el sentido del dominio y excluirlo de V1 |
| 2 | PAR | U-N11.6:L381 | «Aquélla elige entre siete mecanismos» | U-N11.3:L708 dice «CG-GEN reúne los ocho mecanismos». Cambiar a «ocho» |
| 3 | VOC + PEND | U-N11.5:L6, L36 y toda la sección; guía 5, U-N8.0 | «BMAD Method», «BMAD», «BMAD-METHOD» | Página del fabricante, abierta hoy (https://docs.bmad-method.org): título «Build Software with BMad \| BMad Method»; cuerpo: «BMad adds a set of named commands, called skills…». La cita salió del extractor web: el crítico la vuelve a cotejar. Propuesta: «BMad Method» en las guías 4, 5 y 8, y `BMAD-METHOD` sólo como nombre del repositorio |
| 4 | NE | U-N11.6:L68 | «`AIL` resume la idea de fondo…» | La sigla se define recién en «Fuentes» (L200). Va completa la primera vez del capítulo (carta 026 §3, línea 5) |
| 5 | NE | U-N11.6:L350 | «[en el commit `e892e61`](…)» | No se dice qué es. Sumar «la rama `main`, donde el perfil tampoco trae estándares», como en `Comparacion.md:L44` |
| 6 | NE | U-N11.6:L64 | «Que en el Agents SDK el registrador recién llamara…» | Una oración de unas 90 palabras con dos paréntesis anidados. Partirla en dos |
| 7 | VOC | U-N11.6:L253 | «la skill `bmad` asesora» | U-N11.5:L68 y L204 dicen «el que coordina» y «El coordinador». Unificar en «coordina» |
| 8 | PAR | U-N11.6:L424-L427 | Los pasos 1, 2 y 4 de `registrar-bacheo/SKILL.md` | Ya está entero en U-N11.5:L645-L652, en el mismo documento. Mantenerlo para el contraste, o dejar el paso 2 y remitir |
| 9 | Largo | U-N11.5, T-N11.5.3 | 28.864 caracteres | Supera la alarma de 26.000, no los 30.000. Sin acción |
| 10 | REM | Ambos capítulos | 47 anclas únicas `](#…)` | `grep -rl 'id="<id>"' Guias/ 01-Marco-De-Referencia/`: todas resuelven, 0 rotas. Las `#mr-…` y `#u-n12-8` cambian de documento: las reescribe el armador |

V1 y V2: `grep -i 'SDD estándar\|estándar de la industria\|del PO'` da 0. V2, con la lista del despacho leída desde el archivo, da 0 en todas las clases. Nada para la 1397: `grep -c 'ID-1\|EJ-N12.26\|EJ-N5.13'` da 0.

## PEND (de `Pendientes-Presidencia-G4.md`)

- **1152, EJ-N11.14 en `v3.0.0`, contado como lo que hace la herramienta:** hecho (U-N11.5:L449; U-N11.6:L268, L271).
- **1152, H5 de U-N11.5 (EJ-N11.8 con la CLI):** hecho (U-N11.5:L816-L834; `06-Agent-Skills/SALIDA.md:L20`).
- **1152, H8 de U-N11.5 (`head -n 4` de los roles de BMAD, opcional):** vigente. `grep 'Mary, the Business Analyst' 04-BMAD/SALIDA.md` da 0. El texto lo declara en L170. Va a `Corridas-Pendientes.md`.
- **1220, H8 de U-N11.6 (el resumen de la corrida 1):** hecho (U-N11.6:L96).
- **1220, H1 y H2 de U-N11.6 (el cotejo y la orden `:ro`):** hechos. `Comparacion.md:L106`, «Cotejo», trae la orden y la salida, y el capítulo remite a él (L135, L243).
- **1220, el nombre de BMAD:** vigente; es la fila 3.

## Los tres más graves

1. **Fila 1:** el recuento del despacho §3 no coincide con `RG/` (9 contra 1), y V1 va a marcar las guías 4 y 5 y la integración.
2. **Fila 2:** la guía se contradice a sí misma sobre cuántos mecanismos hay.
3. **Fila 3:** el nombre de BMAD no coincide con el que usa el fabricante, y las guías 4 y 5 lo escriben de tres maneras.
