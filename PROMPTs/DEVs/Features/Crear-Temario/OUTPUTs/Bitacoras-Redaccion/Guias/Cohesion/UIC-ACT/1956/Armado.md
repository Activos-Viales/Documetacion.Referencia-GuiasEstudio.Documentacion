# Armado · guía 7 a UICascaron 0.5.3 (1956)

Sáb 19/12, 18:32-18:5x. RG `construccion/2.3`, HEAD `62f9f15`; status al empezar: 13 entradas de los aplicadores. Respaldo: `scratchpad/g7e-respaldo/1956/armado/`. **HECHO.**

## Scripts (en orden)
- armar.py rc 0: «documentos: 27 · copias: 12 · remisiones sin destino: 0 · ambiguas 0 · ids rep. 0 · revisiones cambiadas: 171; D10: 6». En RG sólo cambió G7 (84+/72-); renglones que cambian sólo en «revisión `h`»: ninguno.
- laminas_rg.py rc 0, sin BLOQUEO, 14 láminas con `generador_reproduce_svg` true. Cambian LG-07 (la 2.2 del aplicador B).
- temario.py rc 0: «176444 caracteres · ids sin destino 6 · V1 0 · V2 {} · siglas 6 · restos 0 · reescrituras 6». Diff: sólo T-N13.2.2, T-N13.4.2, T-N13.6.5. Versión 2.2 sin subir: el CHANGELOG («Sin publicar · temario 2.2», con las tres filas) no se tocó.
- prueba_identidad.py rc 0: «comparados 26 · distintos 0 · etapa 6: 0 · comentarios: 0 · Blazor 8 (BR 6)».
- comprobar.py rc 1: «V1: 7 en 3 archivos · V2 {repo privado: 3} · rotos 0 · repetidas 0». Igual a la anterior: Agentes.md «quien pidió» 2, Desarrollo-Con-SDD.md 1, Complemento-Entorno…md «ancla» 4; V2 en Presentacion-001/Guion.md (D13). Ninguna en G7.

## V1 global (D87, correr_todo.py, V1-V9 VERDE)
12 por excepción, todas «quien pidió», iguales a las de antes: Guias/04-Agentes/Agentes.md (2), Guias/05-Desarrollo-Con-SDD (1), registrar-bacheo (SKILL.md y formato-del-registro.md), los 5 `checklists/requirements.md` de EJ-N8.6/7/8/9/17, EJ-N14.4 `concept.md` e Integracion/ID-2…/C-Con-SDD. V2: 3 por excepción D13. Sin nuevas. Presidencia: comprobar.py cuenta 7 (su alcance); correr_todo 12: D11 va con 12.

## git status --porcelain al cerrar (19)
M 00-Temario/README.md, CHANGELOG.md; G7: .md, LG-07.png, LG-07-pantalla.png, LG-07.svg, LG-07.def.json; 07-Movil: Directory.Packages.props y README de EJ-N13.1, .3, .6, .7, .9, .10, .14; D capturas 22 y 28 (.png/.txt). En Guias/ y Ejemplos/, nada fuera de G7 y 07-Movil.
