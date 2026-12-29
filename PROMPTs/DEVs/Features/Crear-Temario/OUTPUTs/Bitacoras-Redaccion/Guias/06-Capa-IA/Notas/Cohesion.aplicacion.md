# Cohesión · aplicador · 06-Capa-IA · 1163 · 10/12

Filas A de `COH/Critica.md` (§0-§2, tabla G6). `Notas/diffs/cohesion.diff`. Sin commit.

**Caracteres (`wc -m`):** CL 20.297→21.038 (+3,7 %); .1 102.276→97.159 (−5,0); .2 107.709→102.009 (−5,3); .3 154.839→151.038 (−2,5); .4 53.465→53.738 (+0,5); .5 130.191→121.447 (−6,7); .6 110.138→109.217 (−0,8); .7 93.983→87.019 (−7,4); .8 83.292→75.321 (−9,6); .9 203.272→186.479 (−8,3). Ninguno pasa el 10 %.

**Aplicadas**
- R1: tabla de CL con E\*, Ext y el Er de R1; la marca PPS con sus cuatro valores (CL «La marca PPS»). R9: .5 «que van al glosario común» sale. R10: «línea B/C» y el método en palabras (CL, .1-.9). R2, R3, R6, R8: 0 casos a la vista (`visible.py`, sin comentarios ni bloques).
- 1: E1 con el nombre del marco en CL y .1-.7, .9; cabeceras de .3 «Escenarios: E2» (4). 2: «plantilla» y «anclaje» en .9 (glosa una vez); 3: Product Owner (.1, .2, .6); 4 y 5: alta de tramos y «EJ-N12.22 es una API aparte» (.5 ×3), «el asistente del panel» (.6); 6, 7, 8 (RN99990020), 9 (ventana de contexto, T-N11.1.1), 10 (.4), 11, 13, 14, 15 (Blazor, cliente guionado en .7 y .8), 16 (`AIL` en .6, CDF sin código en .1).
- 17-35 (R7 y §1): `verificar.sh` (.2, .7), `integracion.sh` y `navegador.mjs` (.8), csproj, slnx, `TramosEnMemoria` y dominio (.1, resumido con remisión a U-N1.4), `ClienteGuionado` (.1, .5: fragmento y remisión a T-N12.6.2), `HttpEspia`/`QueViajaTests` (.3: quedan las dos pruebas con sus `Assert`), apoyos y `AsistenteApiTests` (.5: quedan las tres de la falla 1), `Texto.cs` (.6), csproj, `Montaje`, `Dobles`, `consola.css` (capas y `@media`) y `EstadosDeLaConsolaTests` (E03 y E04) en .9; batería y glosario de .2: quedan las filas que se comentan; `IChatClient` con dueño T-N12.3.1; AIL y CDF definidos una vez en CL 0.3; marcas, una vez (remisión a `#g6-como-leer-3`); 24 → T-N11.1.2; bUnit → T-N5.5.2 y U-N5.5 en prerrequisitos de .9; `${VAR:-valor}`, `127.0.0.1`, `--wait`, `depends_on` → T-N6.5.1/2; U-N8.1; T-N8.2.1 (×3); dato de Ollama → T-N12.3.5; plantilla ADR → T-N1.7.2.
- 36-42: tareas T-10, T-12 a T-14; intención, falso amigo, juez, PR, `num_ctx`; cuarta ronda, 40+1 capturas, «no se midió» sale; oráculo, orden de T-N12.3.4; ventana efectiva, conjunto de oro, sin «PD-2»; `LE/` → Lab-E2E.WebBlazor `1f02f40`, R-D9, 18 órdenes, huella; `ART` → «el temario».
- 12: ya estaba (L42 = título de .6); L452 y L791 copian ADR de `RG/`: quedan.

**No hechas / de otro rol:** R4: 0 casos (`EJ-N(?!12.)… \((E|Er|AC…)`). R11: en `82b2fe1` no existe `Guides/IA/Dot-Net-Integration-AI-Layer-Guide/` (`git diff --name-status`: D): queda `19fa5b9`. 43 y 49: armador. 45: ya está como G6-2. 50: 1397, sin tocar. .6:L502 (segunda definición del cliente guionado): queda, es un punto clave.

**Líneas nuevas para `Corridas-Pendientes.md`:** .1 L1300→1102; .3 L1210→1105; .5 L1063→926, L1922→1648, L1924→1650; .6 L1207→1189.
**Remisiones:** 973 `](#…)` en la pieza, 0 rotas en capítulos (11 en `Trazado.md`, anteriores).
