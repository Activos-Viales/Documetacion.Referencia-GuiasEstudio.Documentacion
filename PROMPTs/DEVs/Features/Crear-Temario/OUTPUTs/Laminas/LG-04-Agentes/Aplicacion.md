# Aplicación de la revisión de la LG-04 2.0 · pizarra (carta 018, §3)

Aplicador de la LG-04, 2026-12-08. La aplicación de la 1.1 está en `version-1.1/Aplicacion.md`.

## Hallazgos

| H | Decisión | Qué se hizo y por qué |
| --- | --- | --- |
| H1 | Aplicado | Paso 4: «En el caso», el mismo asistente en los tres marcos, con `consultar_defectos` y `registrar_defecto` como herramientas; en MAF la herramienta llama al caso de uso de la guía 1 (trazado §4: «La operación de la aplicación que la herramienta llama», T-N11.4.3). Paso 5: el ejemplo reemplaza la línea suelta de E7 y muestra `consultar/SKILL.md` y `registrar/SKILL.md` (trazado §3, EJ-N11.15). Los dos, ILUSTRATIVO |
| H2 | Aplicado | La grilla escribe sólo lo que `ART` §5.4.1 ya da: versión de las seis filas, orquestación (LangGraph; handoffs; los cinco patrones de MAF), memoria (Sessions; `AgentSession`), «se apoya en» (Microsoft.Extensions.AI; el CLI skills) y skill (`SKILL.md` en BMAD y Agent Skills). El resto sigue punteado y la nota lo dice. El generador ahora acepta `celdas` y calcula el alto de cada fila; los anchos de columna se reequilibraron para que ningún nombre de paquete se salga |
| H3 | Aplicado | El caso del paso 2 da una decisión: «Escalón 1, con herramientas: alcanza con que el modelo pida registrar_defecto. No hace falta un agente ni un segundo agente.», revisada por un compañero (evaluación de U-N11.2 y «Guías» de `ART`). ILUSTRATIVO |
| H4 | Aplicado | T-N11.3.3 abre con «Elegir el mecanismo» y la lista de mecanismos (`ART`), sigue con quién, cómo y de dónde, y conserva textual «MCP: de dónde vienen las herramientas» (elemento 11) |
| H5 | Aplicado | La pregunta 3 nombra los siete conceptos, según el «Propósito» de `ART` §5.4.1 |
| H6 | Aplicado, con un cambio | La leyenda suma las siglas E1, E2, E7, B, C y PPS. No se usó «B y C, las dos formas que compara la guía 3»: según `ART` §2.2 (C1), B es el método tradicional (guía 3) y C, SDD (guía 5) |
| H7 | Aplicado | El arco termina en «y cómo lo arma o lo organiza cada marco»; ya no repite la pregunta de apertura |
| H8 | Aplicado | Las dos remisiones que explicaban quedan con el nombre corto del tema: «→ guía 3, U-N7.3 (la historia de usuario)» y «→ guía 6, T-N12.5.2 (caso de uso como herramienta)», tomados del trazado §4 y de `ART`. Las demás ya eran nombres cortos |
| H9 | Aplicado | En el generador, el id de la unidad va siempre en el renglón de abajo del título, en los seis pasos |
| H10 | Rechazado | Es opcional y el revisor deja la decisión al compositor. Las dos aperturas ya están dichas en la línea del tema (efímero y definido; la de la conversación y la del proyecto), y el molde de ramas lo cumple la bifurcación de las familias. Dibujarlas pide un tipo de bloque nuevo y no agrega contenido. Queda para la revisión de quien pidió |

## Regeneración y comprobación

- `python3 Generadores/lg04.py`: 2.400 × 7.680, 179 cajas, 437 renglones, 87 trazos.
- `verificar_lg04.py`, con `LG04_PRIVADOS` (hosts, MyAI, PushDispatch, IA.Knowledge.Base): **verde en los diez controles**. Son 25 ids de §2 y 32 entradas de inventario.
- Render con la regla 5: 1,58 s la pantalla (2.400 × 7.680) y 2,76 s la impresión (3.600 × 11.520). No hubo bloqueo.
- Miré con Read la cabecera, el paso 2, el tema T-N11.3.3, las dos ramas y la grilla, en recortes con `magick`: no hay texto fuera de su caja ni superpuesto, y los paquetes caben en sus columnas.
- `LEEME.md`: medidas, arco, zonas, D7 y D11 al día, y la fila 2.0 en el «Control de cambios».

## Archivos tocados

`LG-04.def.json`, `Generadores/lg04.py`, `LG-04.svg`, `LG-04-pantalla.png`, `LG-04.png`, `LEEME.md` y este `Aplicacion.md`.
