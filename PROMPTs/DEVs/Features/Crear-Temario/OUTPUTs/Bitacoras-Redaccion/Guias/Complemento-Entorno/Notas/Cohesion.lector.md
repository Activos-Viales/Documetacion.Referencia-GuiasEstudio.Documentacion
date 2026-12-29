Método: lector (carta 037 §3.1; despacho 1163), sin cómputo · 2026-12-10 · leí U-N6.1 a U-N6.6 en orden, `TR` §1-§2, §4, §8-§9, `PLAN` §4.2, `Aplicacion-Cruces`, los pendientes, `Costura.barrido` y el marco §7-§9. No edité nada.

# Cohesión · lector del complemento de Entorno

## Los tres más graves

1. **NE · las siglas del marco no se explican donde entra el pasante.** U-N6.1 a U-N6.4 usan E1-E7, C1-C5, «PPS» y AC/E/E\* sin decirlas ni remitir al marco: `grep -o '#mr-'` da 0 en los cuatro (5 tipos en U-N6.5, 2 en U-N6.6). «PPS» se expande recién en U-N6.6:L6.
2. **PEND · el texto contradice a `RG/`.** U-N6.5:L23 dice «(etapa I5) queda A CONSTRUIR», pero `RG/Integracion/ID-1…/README.md`:L5 dice que I5 está construida y corrida el 10/12, con la aceptación en rojo. Además, U-N6.6:L550 da `ci.yml` como «la plantilla», y L359 muestra que bloquea los PR si el check es obligatorio.
3. **REM/REP · la guía 8.** La guía 8 remite 9 veces a N6 (U-N14.6:L15-L543), pero N6 no remite a la guía 8: `grep -c 'n14'` da 0 en los seis. La trampa de `paths` con el check obligatorio está explicada dos veces: U-N6.6:L359 y U-N14.6:L840.

## Filas

| Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- |
| NE | U-N6.1:L8, L19; U-N6.2:L19; U-N6.3:L8; U-N6.4:L8 | «(E7, antes de escribir código…)»; «(C3)» | Una línea en cada apertura, como U-N6.5:L8: «E4, demostrar en otra computadora ([escenarios](#mr-escenarios))»; C3 con `#mr-contextos` (carta 026 §3.9) |
| NE | U-N6.1:L4, L10 | «Marca PPS: esencial» | Expandir PPS la primera vez y remitir a `#mr-lectura` (marca PPS) |
| NE+PEND | U-N6.1:L19; U-N6.4:L32 | «(AC, con `SALIDA.md`)»; «(E\*, sin salida registrada)» | La línea común de apertura que decide el crítico (E, E\*, Er, AC, Ext) |
| NE | U-N6.2:L48, L54; U-N6.3:L67; U-N6.6:L332 | «(`GEN:L1353`)»; «En el laboratorio»; «`LD@19fa5b9`»; «(GHA)» | GEN y N5X se definen recién en «Fuentes» (U-N6.2:L164). `LD` no se define nunca: poner «Lab-Documentos, revisión `19fa5b9`». Quitar «(GHA)», que no se usa |
| NE | U-N6.1:L69, L132; U-N6.2:L538; U-N6.4:L24 | «la imagen `…sdk:10.0.403`»; «digest»; «publicó el 5432»; «ID-1 les sumó» | Se usan antes de definirse: imagen, digest y puerto (L540); ID-1 se define en U-N6.5:L22. Una glosa corta o una remisión |
| NE | U-N6.1, U-N6.2, U-N6.3, parte 5 | 0 `*Pista:*` (contra 13, 27 y 14 en U-N6.4 a U-N6.6) | Las preguntas de la 1143 no tienen pista (carta 026 §3.10): sumarlas |
| REM | U-N6.1:L208-L210; U-N6.6:L78, L359 | protección de `main`; check obligatorio | Faltan las remisiones de `ERR` §4 (L42): T-N6.1.2 → U-N14.6 (plantilla del PR, `CODEOWNERS`, ruleset) y U-N6.6 → T-N14.6.4. Las anclas existen: U-N14.6.md:L1 y L700 |
| REM | los seis | 70 ids `](#…)` | Todos resuelven (`grep -rl 'id="<id>"'` sobre `BR/`, sin `Notas/`). Sólo se repiten en `Preliminar/` y `00-Forma/`, que no se arman |
| REM | U-N6.2:L192 | «(temario, §3.1, «Versiones»)» | Enlazar a `RG/00-Temario/` (decisión 7) |
| REP | U-N6.6:L359; U-N14.6:L840, L972 | «…checks… will remain in a "Pending" state» | Un solo dueño: `paths` es de T-N6.6.2 y `required_status_checks`, de T-N14.6.4. El otro resume en una línea y remite |
| VOC | U-N6.6:L78, L341; U-N14.6:L728, L742 | «check», «workflow», «trabajo» frente a «comprobación de estado», «flujo de trabajo» | Un solo nombre, al glosario común |
| PAR | U-N6.5, T-N6.5.1 | 35.747 caracteres (`Costura.barrido` §3) | No se parte (carta 037 §1). Proponer subdividirla en la 2.1.3 (`ERR` §3) |
| PAR | U-N6.3:L41 frente a U-N6.2:L54 | «fijó sistema operativo, glibc… SDK y git» | Repite EJ-N6.4 y vuelve a definir glibc, aunque U-N6.3:L67 dice «no se repite». Dejar una línea y remitir a T-N6.2.1 |
| PAR | U-N6.2:L48; U-N6.3:L134 | «Es mutable: el publicador la mueve» (`GEN:L1353`) | La etiqueta se define dos veces con la misma cita. En U-N6.3, remitir |
| PAR | U-N6.4:L25; U-N6.5:L28; U-N6.6:L24 | «Entorno de las salidas de este capítulo» | No cambia: la carta 026 §3.6 lo pide una vez por capítulo. Compose (U-N6.2:L597, U-N6.5:L54): ya remite |
| VOC | U-N6.5:L180, L674; U-N6.4:L418 frente a U-N6.6:L104, L256 | «La cuenta de la API (tramos_app)»; «la cuenta de la aplicación» | Usar el término del marco §9, «cuenta de la aplicación» |
| VOC | U-N6.2:L269 frente a U-N6.5:L636 y el marco §9 | `'RN-0001-A', 'asfalto'` frente a `RN99990040`, `Pavimentada` | Alinear con el caso. El cambio pide una corrida de EJ-N6.6, así que va a `COH/Corridas-Pendientes.md` |
| VOC | U-N6.2:L277 | «`4326` es el sistema de coordenadas» | Usar «SRC» y remitir a T-N9.2.3 |
| VOC | U-N6.5:L17, L220 frente a L72 | «script idempotente» frente a «guiones de inicio» | Usar un solo término, «guion» |
| PEND | U-N6.5:L23, L369, L1039 | «queda A CONSTRUIR» | Vigente: alinear con `README`:L5. No da la aceptación por verde: no va a la 1397 |
| PEND | U-N6.4:L24; U-N6.5:L27 | «se transcriben como están en la revisión `95c5fdd`» | Vigente: ¿`95c5fdd` o `HEAD`? Es de la presidencia (`Costura.barrido` §4) |
| PEND | U-N6.6:L359, L550, L574 | «un PR que sólo cambia una guía queda bloqueado» | Vigente (H1 de `ci.yml`). La plantilla contradice su propia lista de verificación |
| PEND | U-N6.6:L209 | «menos de un minuto» | Vigente: decir que depende de la carga, o quitarlo |
| PEND | `Trazado.md` §9 | E-CENT.2, E-CENT.3, EJ-N6.2 en `ART` §5.8.1, `PL` §10 | Vigente: `ERR` sólo trae E-CENT.1 (L62). Va al crítico |
| PEND | `Pendientes-Presidencia-ENT.md`:L17 | «T-N6.5.1 mide 35.747…: va a la cohesión» | Vigente: es la fila PAR de arriba |
| PEND | `Pendientes`:L13-L15; `Corridas-Pendientes.md`:L49-L64 | H4 a H10 de U-N6.5; EJ-N6.15 en GitHub | Hecho: ya están en `COH/`. Las ocho filas de ID-1 siguen con la presidencia |
| PEND | `Pendientes`:L16 | «U-N6.4, H5: …Lo toma ID-1» | Ya no aplica |

## Las ausencias

- `grep -n '1163\|1390' Notas/Pendientes-Presidencia-ENT.md`: 0. La pieza no tiene secciones «Para la 1163» ni de la 1390.
- V1 y V2 del despacho, sin los comentarios: 0 coincidencias en los seis.
