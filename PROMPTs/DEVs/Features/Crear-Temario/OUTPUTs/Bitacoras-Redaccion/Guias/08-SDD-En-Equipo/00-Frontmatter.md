---
doc_id: guia-08-sdd-en-equipo
doc_type: study-guide
title: "SDD en equipo"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo citado de fuentes oficiales (GitHub Docs y el repositorio de Spec Kit en v1.4.9, commit 37ab63b, cada cita con su página y su fecha) y en lo capturado en SALIDA.md (EJ-N14.1, EJ-N14.3, EJ-N14.5 y la parte (a) de EJ-N14.6); media en lo rotulado «Inf.» y «convención de la guía» (el reparto de una spec, un issue y un dueño con su agente es convención, no prescripción de Spec Kit ni de GitHub), en T-N14.1.3, que es una hipótesis con una sola fuente, y en lo que lleva los rótulos «autopublicado», «proveedor», «parte interesada» o «sólo el resumen»; los datos del caso son ILUSTRATIVOS. Las ausencias valen para las fuentes leídas, con su búsqueda: no son un «no existe». Lo de GitHub en vista previa lleva su fecha y puede cambiar. NO SE CORRIÓ para esta guía, y ningún capítulo muestra su salida: EJ-N14.4 (assess con el agente, A CONSTRUIR), la parte (b) de EJ-N14.6 (la numeración de dos specs en dos clones, A CONSTRUIR) y EJ-N14.7 (lo que pide un repositorio en GitHub: se captura con la publicación del repositorio de guías). Las cuatro plantillas (requerimiento.yml, pull_request_template.md, CODEOWNERS y ruleset-rama-principal.json) se escribieron con las páginas leídas y no se probaron en un repositorio. SIN VERIFICAR: lo que cada sección marca así, entre otras cosas si GitHub acepta el formulario y si importa el ruleset tal como están, si pone sola la plantilla de PR cuando se abre con una orden, qué columnas trae un tablero nuevo, la palabra de cierre de un PR apilado al reapuntarlo, qué se hace cumplir en un repositorio privado gratuito más allá de lo que dicen las páginas citadas, si la numeración por fecha y hora evita el choque de números, qué pasa con las tareas hechas al regenerar tasks.md, y la cuenta de EJ-N14.1 en Windows"
owner: "<responsable del repo de guías>"
last_review: 2026-12-09
audience: [practicante que ya usó la guía 5 y ahora trabaja con otros sobre el mismo repositorio, quien coordina a ese grupo]
prerequisites: ["Guía 5: U-N8.0 a U-N8.3; U-N8.4, para U-N14.6", "Complemento de Entorno: U-N6.1; U-N6.6, para T-N14.6.4", "Guía 4: U-N11.2, por la guía 5", "Recomendada, no requisito: guía 3, U-N7.3 para U-N14.3, y U-N7.5 y U-N7.6 para T-N14.1.3, que se puede saltear sin perder el hilo"]
sdk_validado: "Spec Kit: el clon de github/spec-kit en la etiqueta v1.4.9 (commit 37ab63b4bd3040d66dbdabfe212007500bf34b9d), leído con git 2.47.3, GNU bash 5.2.37 y Python 3.13.5, sin instalar Spec Kit (EJ-N14.1, 2026-12-09); Python 3.13.5 y PyYAML 6.0.2, en Linux (EJ-N14.3 y EJ-N14.5, 2026-12-09); Python 3.13.5 y PyYAML 6.0.2, en Linux (EJ-N14.5, vuelta a correr el 2026-12-10); Python 3.13.5, sin paquetes, en Linux (EJ-N14.6, parte (a), 2026-12-10); specify-cli 1.4.9 (commit 37ab63b), con las extensiones assess 1.0.3 y git 1.0.11, instalado en python:3.13.18-slim con uv 0.13.13 y git 2.47.3, y Claude Code 2.1.310 con el modelo claude-opus-5-5, sin interfaz interactiva y sin acceso a la web (EJ-N14.4 y EJ-N14.6, parte (b), 2026-12-10). Ninguna salida capturada salió de GitHub: sus versiones se anotan cuando se capture EJ-N14.7; GitHub, a la fecha de cada página citada (2026-12-09)"
# traces: los ejemplos que existen al 2026-12-10. EJ-N14.2 es externo (se cita con URL y etiqueta); EJ-N14.6 tiene sus dos partes.
# No se traza, hasta que exista: EJ-N14.7 (se captura con la publicación).
traces: [U-N14.1, U-N14.2, U-N14.3, U-N14.4, U-N14.5, U-N14.6, U-N14.7,
         T-N14.1.1, T-N14.1.2, T-N14.1.3,
         T-N14.2.1, T-N14.2.2, T-N14.2.3, T-N14.2.4,
         T-N14.3.1, T-N14.3.2, T-N14.3.3, T-N14.3.4,
         T-N14.4.1, T-N14.4.2, T-N14.4.3,
         T-N14.5.1, T-N14.5.2, T-N14.5.3,
         T-N14.6.1, T-N14.6.2, T-N14.6.3, T-N14.6.4,
         T-N14.7.1, T-N14.7.2,
         EJ-N14.1, EJ-N14.2, EJ-N14.3, EJ-N14.4, EJ-N14.5, EJ-N14.6]
related: [Guias/05-Desarrollo-Con-SDD/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Ejemplos/08-SDD-En-Equipo/, "Ejemplos/05-SDD/ (el repositorio de EJ-N8.5, del que parte EJ-N14.4)", "Spec Kit en v1.4.9 (github/spec-kit, 37ab63b; EJ-N14.1 y EJ-N14.2)"]
guia: 8
nucleos: [N14]
escenarios: [E7, E1, E2]
---
