# UIC-ACT · Crítica independiente del plan

2026-12-11 16:5x. Crítico sin parte en la mesa. Sólo lectura: RG, Láminas, UICascaron (`origin/main` = `492255b`, última etiqueta `v0.1.5`, sin 0.1.6) y la base de INFRA. Siglas como en `Inventario.md`; P = `Plan-Actualizacion-UICascaron.md`.

**Recuento:** P0 0 · P1 6 · P2 5. Faltan en el inventario 39 de 90 archivos: 17 son copias `version-*` de las láminas y 5 son de diseño (`conceptos/`, `insumos/`, `Actualizacion-2-1.md`). **Faltan 17 vigentes.**

## 0. Mi búsqueda contra el inventario

`grep -rli uicascaron` da 56 archivos en RG y 34 en Láminas. Faltan los siguientes:
- **Anclas a la guía 7:** `Guias/01-…/Arquitectura-NET-Clean-1-Clean-Y-Arranque.md:L1797` (`#t-n13-2-1`); `Complemento-Entorno-Contenedores-Git-CI.md:L724, L3863` (`#u-n13-5`, `#u-n13-7`); `02-Mapa-Conceptual/Rutas-De-Lectura.md:L29, L273`. La fila de anclas (Inventario L32) nombra sólo las partes 2 a 4 de la guía 1, la guía 2 y Mapas.
- **Títulos y rutas:** `Ejemplos/README.md:L35`; `Arquitectura-NET-Clean.md:L15`; `tools/laminas/LG-07/lg07.py:L25`; `Laminas/LG-07-…/Generadores/verificar_lg07.py:L36`. Las dos rutas fijan la carpeta `07-Aplicaciones-Moviles-UICascaron`.
- **EJ-N13.14 más allá del `.props`:** `README.md:L11` (diseño de red en `b5a215a`, L408-L418), `L29` (el receptor de UICascaron da 428 en `v0.1.3`; el ejemplo da 409), `L37`; `Program.cs:L8` y `Envios/Contratos.cs:L7`.
- **Láminas:** `LG-07-…/Aplicacion.md:L12` (la declaración literal del paso 4), `LG-07.svg`; `LG-MAP-…/LEEME.md:L92`, `LG-MAP.svg` (en Láminas y en RG); `LC-00-Conjunto/LEEME.md:L146`, `LC-00.svg`.

## 1. Lo que el ciclo no cubre

- **P1 · El contrato de EJ-N13.14.** En la matriz (P L57), EJ-N13.14 se revisa sólo con `Directory.Build.props`. Una versión B que cambie las rutas, los cuerpos o el receptor (P L41: «cambia por dentro») deja el ejemplo desfasado y nada lo detecta. Propuesta: la fase 1 hace `git diff` de `Demo/DISENO-RED-Y-AUTENTICACION.md` y de `Demo/tools/UICascaron.Receptor/` en cada versión.
- **P1 · Tres bases, no una.** AM cita `e63fe48` en 216 renglones (258 veces), `c7b7ff4` 21 veces (L333, L522…) y `b5a215a` 17 veces (L3719, L4027…; el capítulo U-N13.6). P L55 e Inventario L29 tratan sólo `e63fe48` como base fija. La regla del diff por archivo citado tiene que valer para las tres bases.
- **P1 · Nunca se prueba lo que instala el lector.** Las corridas arman un feed local desde la etiqueta (EJ-N13.1 `SALIDA.md:L70, L80`: «la corrida no usó GitHub Packages»; P L77). El disparador de P L93 («si la versión que cita la guía deja de poder instalarse») no tiene quién lo detecte. Un modelo malo pasaría la compuerta: una etiqueta sana con el paquete publicado roto, o sin publicar. Falta una prueba de instalación desde `nuget.pkg.github.com`. Pide un token `read:packages`: va como pedido al PO o a INFRA, no se resuelve en la fase.
- **P2 · `verificar_lg07.py:L100`** lee la §6 de `G7/Trazado.md` y espera 18 elementos. La 1180 edita `Trazado.md` (P L113). Conviene correrlo en esa fase.

## 2. Lo que no se puede hacer así

Lo que está bien: el emulador sólo en hpdev con turno de KVM (P L78), los contenedores con turno, nada publicado sin el PO (P L18, UA6-6) y tipos de fase que existen (`espera`/`ninguno` aparece 38 veces en la base; `sello`/`opus`, 16).
- **P2 · UA6-1 depende de que cierre la 1494, no de que exista la etiqueta.** La 1494 incluye «paquetes 0.1.6» al final de una fase de arreglo y puede cerrar sin publicar. La fase 1 tiene que comprobar primero la etiqueta y su publicación.
- **P2 · La clase A de la 0.1.6 es una hipótesis.** La 1494 usa el *post action* `chmod` de `dotnet new`. Que pida confirmación o un argumento nuevo está [SIN VERIFICAR]: no lo dicen ni learn.microsoft.com/dotnet/core/tools/dotnet-new ni la wiki de dotnet/templating (Post-Action-Registry). Si cambia la orden del lector, la versión es B o C. UA6-1 lo confirma en la corrida, no en la nota.

## 3. Estimados

Las sumas cierran (A 200-305, B 290-560, C 655-1075; ciclo de la 0.1.6, 265/325). Por fase quedan debajo de lo medido:
- **P1.** UA6-3 (emulador) estima 60 y la única fase igual, la 1222, gastó 86,5 con 3 agentes. UA6-5 (revisión) estima 40 y las revisiones de esta tarea dieron 117,5 (1504) y 143,8 (1505); la mediana de las `revision` de la tarea 189 desde el 9/12 es 131. La fase 9 se ancla en 70 (P L86) y su rango A es 35-50, debajo de su propia ancla. Falta declarar cuántos agentes lleva cada fase; sin eso, la cuenta de 29 a 39 por agente no se puede aplicar.
- **P2.** «Listo al día siguiente» (P L9) no tiene ancla: va [SIN MEDIR].

## 4. «Para el PO»

- **P1.** La decisión 1 («¿Vale la regla de la sección 5?», P L23) obliga a leer la §5. Hay que traer la regla en dos renglones: «sale enseguida si quita un tropiezo del camino principal; si no, se junta; tope de dos versiones o 30 días».
- **P2.** Sin la mesa no se entiende «el mapa con la guía 8» (P L20): falta «el mapa de todas las guías». «Rodeo» y «compuerta» se entienden.

## 5. Lo de ahora

- **1499: bien.** Según la base, depende de la 1504 y la 1505 (hechas); de ella dependen la 1164, la 1165 y la 1501; corre el sáb 12/12 de 08:00 a 10:00, igual que la 1494, y no tiene ningún vínculo con UICascaron.
- **1180: los bloqueos son correctos.** Esperan la 1372 y la 1191; la 594, la 1153, la 1155, la 1163 y la 1230 ya están hechas.
- **P1 · La dependencia que se le suma a la 1180 está mal puesta.** Que dependa de UA6-4 (P L110, L137) la deja escribiendo mientras UA6-5 a UA6-7 revisan y publican «guías 0.1.1», y eso choca con el congelado (P L96). Además, la dependencia fija contradice el plan B de P L112 («si la 0.1.6 se atrasa, corre con la 0.1.5»): la dependencia la bloquearía. Y la rama «R-0020 sigue abierto» (P L119) no dice qué pasa con UA6-4. Propuesta: la 1180 depende de UA6-7, o de la baja de UA6-2 a UA6-7 si la guía no adopta la 0.1.6. El plan B se escribe como una alternativa de dependencias que INFRA pueda cargar.
