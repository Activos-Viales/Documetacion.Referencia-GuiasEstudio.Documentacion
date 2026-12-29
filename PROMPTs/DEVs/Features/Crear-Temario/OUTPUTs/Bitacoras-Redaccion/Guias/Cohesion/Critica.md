Método: crítico (carta 037 §3.2 y decisiones 1-13; despacho 1163) · 2026-12-10 · sin editar
Leí los 10 `Cohesion.lector.md` y `ERR`; abrí capítulos, marco y `ART` sólo para comprobar. **A** APLICA, **NA** NO APLICA, **P** A LA PRESIDENCIA. Fila = la del lector. «Corrida» = a `COH/Corridas-Pendientes.md`.

## 0. Reglas para todas las piezas (A)
- **R1 Apertura** (primer capítulo de cada pieza; en la 5, la apertura del `TR5` §2), una línea: «**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.» Sin `ART`. La 6 suma E\* y Ext a su tabla (CL:L117).
- **R2** Ancla del Plan y de bitácora (`ART`, `PLAN`, `PC:L`, `SIGLA:L`, «anexos/cuerpo, L…»): a `<!-- etapa 6: … -->`, fuera de `~~~`. «ejecutor», «deuda del temario», «etapa 4», `RG/` en prosa: se reescriben.
- **R3 C5** = «estado de carga del dato» (marco L97). Manda el marco (1236).
- **R4 Marca única:** «EJ-Nx.y (<marca en su guía>, guía n)» (1149, dec. 1). **R5** La fila E1 de U-N5.4 cita HC-8 en una línea (1149, dec. 3).
- **R6 «quien pidió»:** prosa → «quien hizo el pedido». Queda la línea que reproduce literal uno de los 9 archivos de `RG/` (`grep -rn -i 'quien pidió'`: 9, no 1; todos del dominio, criterio del despacho §3). V1 los exceptúa por contenido.
- **R7 Copias:** archivo que está entero en `RG/` → ruta y el fragmento que enseña (carta 026 §3, l. 3). No se parte ninguna sección.
- **R8 Guía 7, parte 2:** todo `#u-n13-8`/`#t-n13-8-*` va sin enlace, con «A CONSTRUIR» (dec. 4). Guía 8: con enlace.
- **R9 «que van al glosario común»** sale; el término va al glosario (`Anexos/`). **R10 A/B/C:** «perfil B», «línea B»; el método, en palabras (marco L133). **R11** Revisión de Lab-Documentos: se unifica en `82b2fe1` sólo si `git show 82b2fe1:<ruta>` da el mismo contenido; si no, queda la suya.

## 1. Dueño único y glosario
| Concepto | Explica | Remiten |
| --- | --- | --- |
| Definición de terminado | T-N5.6.3 | T-N7.5.3 (guarda el incremento), U-N7.5:L431, 14.1:L445, guía 2 (enlace en 1.ª mención) |
| EJ-N1.17 | U-N1.9: órdenes y salidas; T-N5.1.4: por qué la prueba depende de la capa | U-N5.1:L527-578 remite; L578 se reescribe |
| Constitución / memoria | T-N8.2.1 (`.specify/memory/constitution.md`) / T-N11.3.2 | U-N11.3:L578, L752; U-N11.5:L207 |
| Doble / cliente guionado | T-N5.2.2 / T-N12.6.2 (glosa al 1.er uso, U-N12.1:L139) | U-N12.3, .6, .9; G1 |
| Herramienta; modelo y contexto | T-N11.1.2; T-N11.1.1 | U-N12.2:L705 (no T-N11.1.1); U-N12.3:L80 |
| `IChatClient`, bUnit, idempotente, ADR, `docker run` | T-N12.3.1, T-N5.5.2, T-N3.1.1, T-N1.7.2, U-N6.2 | lectores G4, G6, G7, Mapas X7, G1 |
| `paths` / check obligatorio | T-N6.6.2 / T-N14.6.4 | U-N6.6:L359 ↔ U-N14.6:L840 |
| Rol · SQLSTATE · permiso por columna | T-N2.2.2 · U-N5.4:L111 · T-N9.3.2 | U-N9.3, U-N9.1:L216 |
Glosario: outbox; SRC ≠ sistema de referencia del dominio; token ≠ token de diseño; bache ≠ bacheo; check; cascarón; tesela; cuenta de la aplicación; registro de avance; Encuentro de ampliación; AOT/IL; *harness*; convención de reparto; etapa I-n.

## 2. Hilo, contradicciones e identidad
- Constitución (G4↔G5); T-12 → `RN99990020` (G4, G6 #8); HC-9 al Encuentro 4 (G3 #1, U-N7.6:L108); el panel no da de alta bacheos, EJ-N12.22 es API aparte (G6 #4); permisos (Mapas 1.1); I5 construida con aceptación en rojo, como `ID-1…/README.md`:L5 (U-N6.5:L23); hilo de G1 (t2, t7, t9): vale el capítulo dueño del T-N, o la `SALIDA.md`.
- **Rechazo por identidad (NA):** bache/bacheo (X11); «incremento I-n» en la guía 3, que choca con el Incremento de Scrum (G3 #7); un solo «Para quién» (G7 #13; PL §4); 14.3:L311; U-N11.6:L409; prompt estructurado dentro de la skill (§4).
- G7 #9 alineaba con `Insumos-*.md`, que el despacho §1 excluye: vale la `SALIDA.md`; si no, corrida.

## 3. Por pieza
| G1 | Decisión |
| --- | --- |
| V1 a la vista (23 cap.); `PC:L` en `~~~` 1.7:L403-415 | A, R2. «Falso del POST»: NA (`\bdel PO\b` no lo toma) |
| NE marcas, siglas, I0-I7, Bloques | A: R1; sigla al 1.er uso; `#mr-…` |
| VOC A/B/C · PAR E1-E7/C1-C5 (16) · «al glosario» (60) | A: R10; id + nombre corto + `#mr-escenarios`/`#mr-contextos`; R9 |
| Pregunta con respuesta (115) | A: sale la respuesta (1236); salvo «¿Cuándo no aplica?» (PL L212) |
| REM T-N13.8 · V5 | A: R8 · armador |
| PAR, `ITramoRepository.cs` ×4, `docker run` ×12 | A: R7; la interfaz una vez, 4.3:L1931 como diferencia; §1 |
| VOC/REP y t1-t12 | A: §1, R3, «`Ejemplos/…`»; §2 |
| PEND «Ext pendiente» de U-N3.7 | P |
| Vigentes: mermaid 1.2:L49 · H-1 H7, 4.7 H9 | NA (1165) · P |

| G2 | Decisión |
| --- | --- |
| REP EJ-N1.17 (5.1:L486/L578) | A, §1 |
| Marca única · Lab-Documentos en dos revisiones | A: R4 · R11 |
| 5.3:L18 · 5.1:L145 · «Falla provocada» · glosas ×6 · marco | A: U-N6.2 · «se comentan en T-N5.2.1» · se define allí · R1 y U-N5.1 · `#mr-…` |
| PAR | A: R7 (quedan los fragmentos que nombra el lector) |
| Resto de NE, DoD, ficha | A (lector; cifras y fechas, las de `SALIDA.md`) |
| Claves | A: «van en un `.env` que no se versiona; los valores de ejemplo son ILUSTRATIVOS» (5.4, 5.5, 5.6) |
| PEND vigentes | A (1221 dec. 2-4; R5) |
| 5.8 «la tercera unitaria» · 5.4:L1835 | A: SIN VERIFICAR hasta G2-1 (ya en `Corridas-Pendientes`) · a corridas |
| 5.6:L384 · REP · «pila del producto» · `/tmp/B` | A: R6 · §1 · «lista priorizada» · el montaje |

| G3 | Decisión |
| --- | --- |
| 1, 4-6, 8-16, 18-20, 22-25 | A: #4, U-N7.6:L437; #9 «la Scrum Guide»; #25, aplicador de G2 |
| 2 | A: «SDD (Spec Kit)» en los cuatro (dec. 13; el despacho nombraba uno) |
| 3 | P (marco, §5) |
| 7 | A: «etapa I-n» (§2) |
| 17 | A: «contraste con C: U-N8.1», más la línea de `ERR` §2 (L75) en U-N7.5 y U-N7.6 |
| 21 | A: una sigla por cosa; R11 |
| 26, 30 | NA (ya en corridas; existe) |
| 27 | A: LC-00 B8 rotula «Sprint» el subconjunto (el plan es el Sprint Backlog); armador, con generador y verificador |
| 28, 29 | A: armador |

| G4 | Decisión |
| --- | --- |
| Constitución (U-N11.3:L578, L752; U-N11.5:L207) | A: «es `.specify/memory/constitution.md` ([T-N8.2.1]); `CLAUDE.md` o `AGENTS.md` es la memoria (T-N11.3.2)» |
| VOC, NE, REM, REP | A (lector): L858 «el objeto no fija el escalón (U-N11.2)»; «practicante»; «carta» → «encargo escrito» |
| PAR | A: R7 |
| X·PAR U-N11.6:L409 · Largo T-N11.5.3 | NA (contraste; <30.000) |
| «quien pidió» | A: R6 (L650 reproduce `SKILL.md`: queda) |
| BMAD | A: «BMAD Method» en prosa, «BMAD» después; citas y `BMAD-METHOD`, literales |
| H6 · H8 U-N11.1 · `head -n 4` · `ERR` L76 | A: «salvo EJ-N11.10 a 12» · P · corrida · A |

| G5 | Decisión |
| --- | --- |
| Apertura y guía 8 | A: despacho §3 (Spec Kit, enlace a la guía 8, MIT) y `ERR` L73-74 |
| VOC marco L190 | P (§5) |
| U-N8.3:L224 · EJ-N8.10 | A: «es de la guía 8, [T-N14.5.3]» · enlace a `Integracion/ID-2…/Comparacion.md` |
| V1 U-N8.2:L235 | NA: reproduce `requirements.md`:L35 (R6) |
| NE | A: R1, R9; sin nombrar el temario; resto, el lector |
| Punto o guion | A: comando con punto (`/speckit.plan`); guion sólo en la carpeta de la skill; se dice en T-N8.0.4 |
| LG-05 · T-N8.1.3 «estándar» · Scrum (U-N8.1:L8) | A: «Variante: SDD continuo» · «El ciclo de Spec Kit» · se quita; remite a la guía 8 |
| PAR · REM plantillas | A: lector · armador |
| V3 `Password=tramos` | NA: ILUSTRATIVO; V3 lo exceptúa |
| `VIS` | P (§5) |
| U-N8.0:L156 · U-N8.2:L46 · `00-Frontmatter.md` | A: «el prompt estructurado suelto, T-N11.3.4, A CONSTRUIR» · nueva PI (§4) · frases al día y `related` con la guía 8 |
| Enmienda · 400/422 | NA (ya no aplica; hecho) |

| G6 | Decisión |
| --- | --- |
| 1 | A: nombre del marco; la cabecera de .3 sigue `ART` (E2) |
| 2 | A: los de U-N12.2, «plantilla» y «anclaje»; .9 glosa «respuesta fija» una vez |
| 3-11, 13-16, 36-43 | A; 24 → T-N11.1.2 |
| 12 | A en prosa (L42); L452 y L791 quedan si copian el ADR de `RG/` |
| 17-35 | A: R7 y §1 |
| 44, 46, 48 · 45 · 49 | NA · corrida · armador |
| 47 | NA a subdividir (§4); bajan con 17-35 |
| 50 | NA: es de la 1397; se marca |

| G7 | Decisión |
| --- | --- |
| 1, 2, 4, 5, 8, 10, 12, 14-21 | A. 6: dueño T-N13.1.3; U-N13.7:L62 remite. 12: «outbox (cola de envío)». 20: U-N13.2 |
| 3 | A: R8 |
| 7 | A: siglas en U-N13.1 |
| 9 | A: con la `SALIDA.md` (§2) |
| 11 | A: las marcas internas salen de la prosa; queda lo que dicen |
| 13 | NA (§2) |

| G8 | Decisión |
| --- | --- |
| NE | A (lector); los meses, con `ERR` L72 |
| «quien pidió» (26) · claves 1390 · GE-F705-707 | A: despacho §3 · citarlas · «entera» según `IS` |
| VOC | A: §1; «Cómo se lee» en U-N14.1; `TR8`:L90; R1 |
| PAR (scripts, citas) | A: R7 y dueños del lector |
| 14.3:L311 · 14.7 >30.000 | NA (§2; por diseño) |
| Dos rutas de «Approving…» | A: la de `IS`; si no la da, SIN VERIFICAR |
| T-N14.2.2 en cuatro · «complementario» · PPS | A: una PI (la de `TR8` §3); RL-4 (§4); 18 «sin fuente» |
| LG-08 (analista, EQ-8) · avisos 14.6 | P |
| U-N6.1:L268 | A (aplicador de Entorno) |

| Entorno | Decisión |
| --- | --- |
| NE | A: R1, `#mr-…`, «Lab-Documentos, revisión `19fa5b9`»; sale «(GHA)» |
| Pistas U-N6.1-6.3 | P (contenido) |
| REM U-N14.6 y T-N14.6.4 · temario | A: `ERR` §1 L42 · `00-Temario/` |
| REP `paths` · VOC check, cuenta, SRC, guion | A: §1 |
| `'RN-0001-A','asfalto'` | A: corrida |
| T-N6.5.1 (35.747) | NA a subdividir (§4) |
| I5 · «menos de un minuto» · `ci.yml` | A: §2 · «depende de la carga» · el límite y T-N14.6.4; cambiarlo, corrida |
| `95c5fdd` o `HEAD` · EJ-N6.2 | P |
| E-CENT.2, E-CENT.3 | A (§4) |

| Mapas | Decisión |
| --- | --- |
| 1.1 + X1 | A: «por tabla» y remite a T-N2.2.2 y T-N9.3.2; EJ-N5.8, corrida |
| 1.2-1.11, 2.1-2.10, 3.1-3.6, 3.8-3.12, X1-X10 | A (lector). 2.3/X2: el armador (`git log`). 3.1: R6. 3.2: R8 |
| 3.7 | A: U-N9.5:L13 sigue `ART` §8 (RL-6) |
| X11 | NA (identidad) |

## 4. `ART` 2.1.3
| Fila | Decisión |
| --- | --- |
| `ERR` §1 y §2 | A enteras; L28 rige sobre «estándar» de L12-13 |
| §3 subdividir (y T-N12.3.5, T-N6.5.1) | NA: no se parten secciones (carta §1); un id sin sección pone V6 en rojo; bajan con R7. Lo que quede >40.000, a la 2.2 |
| §3 niveles de aislamiento | A: **T-N2.9.4 Niveles de aislamiento** («qué ve una transacción de lo que escribe otra»), A CONSTRUIR; no se escribe (`grep -c 'T-N2\.9\.4'`: 0) |
| §3 G4 de U-N4.1 | A: T-N4.1.1 acepta «Blazor Server» y lo separa del hospedaje anterior (= `ERR` L50); PI de T-N4.1.2: «¿Qué pieza reutilizable, sin dirección propia, recibe datos por parámetro y avisa por evento?» |
| §3 G4 de U-N4.3 | NA: las PI de `ART` siguen; sus preguntas guía las cubren |
| §3 notas 1325 | A: armador, con generadores; lista vacía da rojo |
| Prompt estructurado (§1) | A: **T-N11.3.4**, tema nuevo (`grep`: 0), A CONSTRUIR. Dentro de T-N11.3.1 le quitaría lo que la distingue (la carpeta con `SKILL.md`) y obligaría a escribir |
| T-N8.2.1 (L1142) y ciclo (L1091) | A: constitución = `.specify/memory/constitution.md`; PI: «¿Qué principios valen para todas las funcionalidades y contra cuáles se evalúa cada fase?», que no responde `CLAUDE.md` |
| T-N8.1.3 · `TR5` §2 · `PLAN` §4.2 | A: «El ciclo de Spec Kit» · ídem · sale «el mapa en dos niveles» |
| E-CENT.2 · E-CENT.3 | A: U-N2.6 pide U-N6.2 · la evidencia de la base desde cero es de EJ-N2.12; EJ-N6.12 remite |
| RL-4 y N14 | A: «complementario» en T-N14.2.1, T-N14.2.4, T-N14.6.1-3 (`ERR` L38) |

## 5. A la presidencia
1. **Marco:** la línea C (L190, L192, L246) contradice las guías 3 y 5 (texto: `ERR` L15); L61; 80 anclas de bitácora a la vista (`grep -c`). Va a `RG/` y ningún rol lo edita.
2. **`VIS`:** faltan BMAD, Kiro, Uvik, Panaversity, MoureDev, Asana y Microsoft Learn: V2 da rojo.
3. Las P de §3.
4. «quien pidió» en `RG/`: 9, no 1 (R6).
