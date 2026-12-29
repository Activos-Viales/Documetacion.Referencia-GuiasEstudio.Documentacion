Método: carta 037 §3.7 y decisiones 11 y 13; despacho 1163 §1, §3 y §4 · Fecha: 2026-12-10 · Quién: verificador global (fase 1163)

# Verificación global de `RG/`

No corregí nada. Los controles están en `COH/armado/verificar/` (`V<n>_*.py`, con base propia en `comun_v.py`, sin importar el código del armado). `python3 correr_todo.py` los corre y deja `salida/V<n>.json` y `salida/resumen.json`, con archivo y renglón de cada hallazgo. Python 3.13.5 y git 2.47.3, sin contenedor ni instalaciones; `git status` de RG/ sigue con sus 36 entradas.

**La prueba aislada** (`probar.py <dir>`; `salida/pruebas.json`) corrió en una copia de RG/ sin `Ejemplos/`, `Integracion/` ni `.git`, más un clon `--shared` para V5. Usé el temporal de la sesión, no `/tmp` (regla del entorno). Cada control pasó por cuatro corridas: la limpia (verde), la plantada (rojo, con el hallazgo hallado por archivo y renglón), la de la lista vacía (`--vacia`: rojo) y la base. **Pasaron los nueve.** En la base, V4 y V8 dan más rotos porque la copia no tiene `Ejemplos/`.

Fuentes, leídas hoy: los tokens de V3, de https://raw.githubusercontent.com/gitleaks/gitleaks/master/config/gitleaks.toml; el ancla de título de V4, de docs.github.com, «Basic writing and formatting syntax», «Section links» («Letters are converted to lower-case»).

| Control | Recuento sobre RG/ | Falla plantada (base → plantada) | Veredicto |
| --- | --- | --- | --- |
| V1 | 5.060 archivos: 222 coincidencias, más 1 que exceptúa el despacho §3 | `PC:L…`, carta, presidencia, quien pidió: 188 → 192 | ROJO |
| V2 | lista: 3 de la clase «repositorio u organización privada»; las demás clases, 0. Repos citados: 25, todos públicos (7 en `VIS`, 18 por `ls-remote` sin credenciales) | un término de dos clases, leído del despacho al correr, y un repo inexistente: 3 → 7 | ROJO |
| V3 | 0 secretos; 448 claves de ejemplo de valor bajo, en 191 archivos; 12 correos reservados o de rol | token, URL con usuario, clave de alta entropía y correo: 0 → 6 | VERDE |
| V4 | 613 .md, 12.262 enlaces: 11.210 con `<a id>`, 294 sólo por título y 753 externos. 5 rotos; 0 `<a id>` repetidos | archivo, ancla e imagen faltantes y un id repetido: 41 → 45 | ROJO |
| V5 | 983 citas en 50 documentos (sin `Ejemplos/` ni `Integracion/`): 16 rojas, 717 en clones públicos de `VIS`, 33 externas SIN VERIFICAR, 28 sin carpeta en el renglón y 4 que no son revisiones | una revisión vieja y una inexistente: limpia 0, plantada 2 | ROJO |
| V6 | mapa: 442 ids en 10 guías. Huecos: 4, más 5 de la guía 7 parte 2, que el despacho exceptúa. Sobrantes 0, solapamientos 0. K de §4.6: 11 filas, todas con sección | un ancla renombrada: 4 → 6 (hueco y sobrante) | ROJO |
| V7 | 102 capítulos: BR 7.706.328, BR sin comentarios 7.603.027 y RG 7.715.160; RG/BR entre 1,002 y 1,168; ninguno pierde texto | la mitad de T-N5.3.1 quitada: 0 → 1 | VERDE |
| V8 | RL-1 a RL-6 con 41 enlaces que resuelven; árbol de 39 nodos, todos existen; CHANGELOG: 2.1.3, las 10 piezas y 40 enlaces sanos | RL-6 quitada, un ancla rota y un nodo inexistente: base +3 | VERDE |
| V9 | CON-1 (3 pasos) y CON-2 (7 pasos, el mínimo es 5), y CON-4 a CON-8 con recorrido; ninguna sección de destino tiene menos de 2.000 caracteres | un enlace roto y CON-7 quitada: 0 → 2; sin el archivo, BLOQUEO | VERDE |

## Hallazgos (archivo:L)

- **V1.**
  - `01-Marco-De-Referencia/Marco-De-Referencia.md`: 109 (98 anclas, entre ellas L51 «`IDEA:L21-L22`»; L20 «carta 022» y «fase 1136»; L287 «quien pidió»).
  - `Guias/05-Desarrollo-Con-SDD/LG-05.def.json`: 50 «ART §…» (L219 y siguientes).
  - `Complemento-Entorno-Contenedores-Git-CI.md`: 16 (L748 «`GEN:L1353`»).
  - `LG-06.def.json:L622` y `LG-06.svg:L411`, «ART §5.6.1», a la vista en la lámina; también `LG-MAP.def.json:L236` y `LG-MAP.svg:L190`.
  - `LG-03.def.json:L5`: ruta a `Bitacoras-Redaccion/`.
  - `00-Temario/README.md:L148, L333, L336`: «quien pidió».
  - `Integracion/`: 22 `<!-- etapa 6` (es de la 1328).
  - Posibles falsos positivos, para mirar uno por uno: 9 «quien pidió» en el sentido del dominio (`Agentes.md:L3747, L3787`; `Desarrollo-Con-SDD.md:L1527`) y `Pruebas.md:L3782` («la 1234», que es una revisión de Chromium).
- **V2.** `Presentaciones/Presentacion-001/Guion.md:L176` (dos) y `L186`, ya señalados por el armado.
- **V4.** `02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md:L82, L127, L173, L176` y `Rutas-De-Lectura.md:L273`: `#u-n13-8`, de la parte 2 de la guía 7, que todavía no está escrita.
- **V5** (la cita, y entre paréntesis la última revisión de su carpeta):
  - `Arquitectura-NET-Clean-1-…:L229` b2428a1 (883da15);
  - `-2-Persistencia…:L2732` aa7a889 (883da15), `L3507` y `L3913` aa7a889 (264647b), `L4621` 883da15 (aa7a889);
  - `-3-API.md:L666` 264647b (b2428a1) y b2428a1 (264647b);
  - `Pruebas.md:L6719` b2428a1 (aa7a889);
  - `Desarrollo-Tradicional.md:L2698, L4060, L4087, L4146` 8c097dc (dbde341);
  - `Capa-IA.md:L2680` e22d41d (dbde341), `L4511` y `L5468` e22d41d (aa7a889), `L11844` 95c5fdd (fa24733).
- **V6.**
  - H-1 tiene sección en la guía 1, pero no está en sus `traces`.
  - T-N2.9.4, T-N11.3.4 y T-N13.4.4 no tienen sección ni traces.
  - Abiertas en §4.6, declaradas y sin rojo: P-1, P-12, P-13, P-15 y P-16.
- **V7** (alarma, no tope): 48 secciones pasan los 30.000 caracteres (la mayor, T-N12.5.2, 59.632); 108 de 335 quedan fuera de 11.000 a 26.000.

**G5 por guía (V1 a V4):**
- Verdes: las guías 1, 7 y 8.
- Rojas por V1:
  - las guías 3, 5 y 6 y Mapas, por las láminas;
  - Entorno, por las anclas;
  - las guías 2 y 4, sólo por los posibles falsos positivos.

## Límites (qué modelo malo pasaría)

V1 y V2: el término fuera de la lista. V3: una clave real de palabras en minúscula con guiones. V4: 294 anclas por título, SIN VERIFICAR en GitHub (decisión 8). V5: 28 citas sin carpeta y 33 externas sin clon. V6: los EJ se analizan de forma aproximada. V7 cuenta caracteres, no identidad (la probó el armado). V9: una sección larga que no responde (`PLAN` §6.3).
