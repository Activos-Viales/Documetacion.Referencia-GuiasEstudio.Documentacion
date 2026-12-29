Método: lector, tramo 1 de 2 (carta 037 §3.1, dec. 2; despacho 1163 §2), sin cómputo ni ediciones · 2026-12-10
Leí U-N13.1 a U-N13.4 en orden. Antes, `TR` §1-§2, `PLAN` §4.2, `Aplicacion-Cruces.md`, `Pendientes-Presidencia-G7.md` y `Costura.barrido.md` §5.
Controles: 55 `](#id)` con `grep -rln 'id="<id>"' BR/Guias/` (faltan 2); los 4 a `MR` existen. Sobre el texto sin `<!-- -->`, regla 1, V1 y V2: 0. `DG`, `MFG`, `T01`, `T02` y `KUIC` son fuentes públicas. Ninguna sección pasa de 30.000 (la mayor, T-N13.1.2, tiene 22.565).

| # | Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | NE | U-N13.3:L57 | «La página de Play la consultó el equipo del framework; esta guía no la abrió» | Contradice U-N13.1:L461 y L610, que la citan abierta el 2026-12-09. Poner: «la cita, en T-N13.1.3». |
| 2 | VOC | U-N13.1:L397; U-N13.2:L248; U-N13.4:L41, L76, L433 | «la compuerta» | En el marco, «Compuerta» son G1-G5 (glosario, L261). Acá son las pruebas del framework, y no se definen hasta U-N13.7. En el primer uso: «la compuerta del framework (sus pruebas antes de integrar, T-N13.7.1)». |
| 3 | REM | U-N13.2:L305; U-N13.4:L18, L143, L238 (`#t-n13-4-4`); U-N13.3:L652 (`#u-n13-8`) | grep: 0 (parte 2) | Decisión 4: sin enlace y con «A CONSTRUIR» hasta la pasada de la parte 2, o que los liste el armador. Sólo L305 lleva `etapa 6`. |
| 4 | VOC | U-N13.1:L519; U-N13.2:L84, L208, L458, L460, L512, L513, L617, L637, L708 | «`RG/Ejemplos/07-Movil/…`» | 10 con `RG/` y 26 sin él. Quitar `RG/`. |
| 5 | PAR | U-N13.1:L52, L78 ↔ U-N13.3:L45 | «There's no offline support», «Razor components, their dependencies…», WebAssembly y runtime | Dueño, T-N13.3.1. En T-N13.1.1 queda la limitación sin red y se remite. |
| 6 | PAR | U-N13.1:L461, L467 ↔ U-N13.3:L57, L560 | `DG` L134-L136, «P1 — SIN AOT…», AOT e IL definidos dos veces | Dueño, T-N13.1.3. U-N13.3 lo dice en una línea y remite. |
| 7 | PAR | `MS-HOST` U-N13.1:L52, U-N13.3:L45; `DG`, `MFG`, `KUIC` U-N13.1:L201, L207, L78 y U-N13.3:L57, L51, L57 | «en adelante `DG`» | Armado, se definen dos veces. Opciones: lista de siglas en la apertura o dejarlas por capítulo. |
| 8 | PAR | U-N13.1:L189, L285; U-N13.4:L336 | token de GitHub Packages SIN VERIFICAR | Una vez en T-N13.1.2, y se remite (barrido §5). |
| 9 | VOC | U-N13.1:L267-L271 ↔ U-N13.4:L326-L329 | paso 1 con `dotnet nuget add source` en U-N13.1, sólo `export` en U-N13.4 | Alinear con `Insumos-UICascaron.md` (barrido §4). Si pide corrida, va a `Corridas-Pendientes.md`. |
| 10 | NE | U-N13.2:L23; U-N13.3:L24; U-N13.4:L170, L314, L329 | «con la plantilla 0.1.2»; `Templates::0.1.2` | La guía usa la `v0.1.3` y no dice por qué EJ-N13.7 usa la 0.1.2. Una línea: «corrió con la 0.1.2; su `SALIDA.md` §7 lo repite con la 0.1.3». |
| 11 | NE | U-N13.1:L513; U-N13.2:L265, L586; U-N13.3:L81, L227, L234; U-N13.4:L289, L317 | «(P8)», «P12», «C-1 de E01», «Folio 038, P4» | Son códigos del framework sin explicar. En la primera cita, una línea que diga qué son. |
| 12 | VOC | U-N13.1:L72 «cola local»; U-N13.2:L137, L156 «Outbox»; 12 «cola de envío» | — | Glosarlo una vez: «la cola local (outbox en el framework; aquí, cola de envío)». |
| 13 | PAR | «Para quién» de U-N13.1:L8, U-N13.2:L10, U-N13.3:L10, U-N13.4:L8; método B/C, U-N13.1:L16, U-N13.4:L16 | la frase de E5 repetida | Dejarla en U-N13.1 y remitir desde los demás, o NO APLICA si se quieren capítulos autónomos (barrido §5). |

**REP:** no hay. DI (U-N13.2:L44-L50; U-N13.3:L730-L736) e interop (U-N13.4:L41) remiten a U-N1.10, T-N1.3.3 y U-N4.6. «Captura sin conexión» es de la guía 7 (`PLAN` §4.2).

**PEND** («Para la 1163»):
- T-N13.6.3 de más de 30.000: vigente, pero del tramo 2.
- `UICascaron.Documentacion` en V2: hecho (despacho §4).
- Barrido §5: filas 8, 9 y 13.
- 1397: nada en este tramo.

**Los tres más graves:**
1. La 1: dos afirmaciones opuestas sobre la misma fuente.
2. La 2: un término del marco con otro sentido.
3. La 3: cinco enlaces rotos si se arma sin la parte 2.
