# UIC-ACT · Inventario de lo que depende de UICascaron

2026-12-11 16:2x. Relevador de la mesa UIC-ACT. Sólo lectura. Base: RG en `68cd591`; UICascaron `main` = `origin/main` = `492255b` (v0.1.5); UICascaron.Documentacion `origin/main` = `5756613`.
Siglas: RG = repo de las guías; BR = `OUTPUTs/Bitacoras-Redaccion/`; G7 = `BR/Guias/07-Aplicaciones-Moviles-UICascaron/`; AM = `RG/Guias/07-…/Aplicaciones-Moviles-UICascaron.md` (5474 líneas).
Fuente → RG: `armar.py` copia los capítulos `G7/U-N13.n.md` en orden; el renglón de AM = renglón del capítulo + corrimiento (U-N13.1 +69, .2 +701, .3 +1411, .4 +2323, .5 +2896, .6 +3654, .7 +4831; lo comprobé en un renglón de cada capítulo). Las piezas salen de `BR/Piezas/…` y del marco `BR/01-Marco-De-Referencia/` (lista `OTRAS`); el temario, de `ART` con `temario.py`; las láminas, de `OUTPUTs/Laminas/` con `laminas_rg.py`. README y CHANGELOG de la raíz de RG, `Ejemplos/` y `Presentaciones/` no tienen fuente en BR: se editan en RG.

Recuento en AM: «0.1.5» 69 veces, «0.1.3» 138, «0.1.2» 26, «0.1.4» 2, «e63fe48» 216, «SIN VERIFICAR con la 0.1.5» 13.

## 1. El texto

| Lugar (RG) | Fuente | Tipo | Qué cambia cuando sale una versión |
|---|---|---|---|
| AM:L95-L101, «Versiones» y `git checkout v0.1.5` | U-N13.1:L26-L32 | cita de versión | La versión que instala el lector, su commit, y la regla («los conceptos en `e63fe48`; cada ejemplo, con la versión con que corrió») |
| AM:L262, Marca PPS de T-N13.1.2 | U-N13.1:L193 | cita de versión | Qué versión dice cada ejemplo |
| AM:L337-L345, órdenes del lector (`install UICascaron.Templates::0.1.5`) | U-N13.1:L268-L276 | cita de versión | El número, y `::` pasa a `@` (D38 b) |
| AM:L367-L372, «tres rodeos de la 0.1.3 que la 0.1.5 quita», el `chmod` | U-N13.1:L298-L303 | rodeo por un defecto (R-0020) | Con la 0.1.6, el `chmod` y su SIN VERIFICAR salen, o se muestra corrido (D38 a) |
| AM:L781-L852, `git show/diff e63fe48 v0.1.3` de `MauiProgram.cs` (27 registros en v0.1.3) | U-N13.2:L80-L151 | concepto con cita | Sólo si el diff de ese archivo contra la etiqueta nueva no es vacío |
| AM:L1658, L1680, L2230, L2251 (lo que suma la 0.1.3) | U-N13.3:L247-L269, L819-L840 | concepto con cita | Igual: un `git diff` por archivo citado |
| AM:L1992-L2061, EJ-N13.3 «SIN VERIFICAR con la 0.1.5» | U-N13.3:L581-L650 | cita de versión | Si EJ-N13.3 se vuelve a correr, cambia el recuento (en 0.1.5 `recorrido.mjs` suma un bloque) |
| AM:L2590, la declaración «igual en `v0.1.5`» | U-N13.4:L267 | concepto con cita | Comparar `declaracion-del-contenido.json` con la etiqueta nueva |
| AM:L2647-L2665, órdenes con `bash scripts/contenedor.sh … ::0.1.5` | U-N13.4:L324-L342 | cita de versión | Número y `@` |
| AM:L2924, L2988-L3048, EJ-N13.7 §8.3 y la deducción del `chmod` (L3039) | U-N13.5:L28, L92-L152 | cita de versión + rodeo | Número, capturas `0.1.x-n`, y la frase del `chmod` |
| AM:L3165-L3202, EJ-N13.6 (`::0.1.3` y `chmod +x`) | U-N13.5:L269-L306 | cita de versión + rodeo | Quedan como corrieron; si EJ-N13.6 se repite, salen |
| AM:L3415, L3523-L3570, la vuelta atrás con la 0.1.5 | U-N13.5:L519, L627-L674 | cita de versión | Número y capturas |
| AM:L4538, EJ-N13.9 «corrió con la 0.1.2» | U-N13.6:L884 | cita de versión | Nada, salvo que se vuelva a capturar |
| AM:L4913-L4930, la compuerta «con la 0.1.5» | U-N13.7:L82-L99 | cita de versión | Número y sección de SALIDA |
| AM:L4948-L4957, rojo `NU1903` y **lista de subida** | U-N13.7:L117-L126 | rodeo por un defecto + concepto | La lista se copia de la nota de UICascaron de la versión nueva (D38 c: desde la 0.1.3, también `VersionAspNetCore`) |
| AM:L5370, EJ-N13.3 en 0.1.3 | U-N13.7:L539 | cita de versión | Como L1992 |
| AM: las fuentes «UICascaron, commit `e63fe48`» al pie de cada tema; siglas `DG`, `MFG`, `KUIC` (L93) | U-N13.1:L24 y pie de cada capítulo | concepto | No cambian: `ART` fija `e63fe48`. Cambian sólo si la presidencia mueve esa base |
| `Guias/07-…/Plantilla-Publicacion-De-Contenido.md:L4-L13`, `Plantilla-Capacidad-Del-Puente.md:L4-L12` | `G7/Plantillas/` | concepto («en `e63fe48`») | Sólo si cambian las plantillas de UICascaron (`01-…` §7, `02-…` §7) |
| `00-Temario/README.md:L441-L489`; L454 (U-N13.8 sin enlace), L473 (U-1, cámara y GPS), L488-L489 (PROPUESTA, U-2) | `ART` §5.7, con `temario.py` | concepto + enlace | U-1/U-2 si UICascaron suma esas capacidades; los enlaces de U-N13.8 llegan con la 1180 |
| Guía 1 (`…-2-Persistencia…`: 10; `…-3-API`: 7; `…-4-Panel`: 12), Guía 2 (`Pruebas.md`: 7), Mapas (`L6145`) | `BR/Guias/01-…`, `02-…`, `Complemento-Mapas-Y-GIS/` | enlace a `#t-n13-*` | Nada, mientras no cambien las anclas |
| Mapas `Complemento-Mapas-Y-GIS.md:L6135, L6316, L6350-L6354` («lo decide UICascaron», teselas) | `BR/Guias/Complemento-Mapas-Y-GIS/` | concepto | Si UICascaron decide el canal de las teselas |
| `Anexos/Glosario.md` (15 entradas → T-N13.x) | `BR/Piezas/Anexos/Glosario.md` | enlace | Nada |
| `02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md:L61, L82` («U-N13.8 (A CONSTRUIR)»), `L114, L127` | `BR/Piezas/02-Mapa-Conceptual/` | enlace + estado | L82 con la parte 2 |
| `02-Mapa-Conceptual/README.md:L89, L102` («nueva · espera a UICascaron») | `BR/Piezas/02-Mapa-Conceptual/README.md` | estado | Cuando la guía deja de esperar (parte 2) |
| `01-Marco-De-Referencia/Marco-De-Referencia.md:L207` («8 unidades») | `BR/01-Marco-De-Referencia/` | concepto | Nada; es el archivo que toca D39 (1499) |
| `README.md:L71, L103`; `CHANGELOG.md:L17` («con la 0.1.5, la versión que instala el lector»), `L34` | se editan en RG | cita de versión | Entrada nueva del CHANGELOG por cada subida; L71 con la parte 2 |

## 2. Los ejemplos y las pruebas

| Lugar | Su fuente | Tipo | Qué cambia · cómo se verifica |
|---|---|---|---|
| `Ejemplos/07-Movil/Directory.Packages.props:L5, L17, L24, L26` (WebAssembly y `Bcl.Cryptography` 10.0.16, «UICascaron v0.1.5») | RG | cita de versión | Se alinea con `Demo/Directory.Build.props` de la etiqueta nueva. Prueba: EJ-N13.14 restaura sin NU1605 ni NU1903 y corre sus pruebas (SALIDA, «Tercera corrida», L489). Contenedor con turno, sin emulador |
| `EJ-N13.14/…/Hallazgos.Receptor.csproj:L20` | RG | cita de versión | Comentario: el número |
| `Directory.Packages.props:L90` de la raíz y 9 copias (05-SDD ×7, `EJ-N14.4`, `ID-2/C-Con-SDD`): «la que fija UICascaron en e63fe48» | RG | cita de versión | No cambia por UICascaron: D25 deja la subida de la raíz para la 2.2 |
| `global.json` (10.0.403); la app de la plantilla trae 10.0.400 | RG | concepto | Comprobar el SDK de la plantilla nueva |
| EJ-N13.1 (README L3, L10, L12; SALIDA §9 con 0.1.3, §10 con 0.1.5) | RG | cita de versión + rodeo | **Se vuelve a correr** (G7-2): volúmenes, `dotnet new install` y `dotnet new` en dos llamadas, permisos, `tokens.css`, `guion.sh verificar`, las dos piezas 0/0 y `ci-local.sh` sin `NuGetAudit=false`. Sección nueva al final; las anteriores no se tocan |
| EJ-N13.10, la compuerta (README L12, L19; SALIDA §9) | RG | cita de versión | **Se vuelve a correr** (G7-9): `ci-local.sh --hasta 4` en verde, el rojo provocado del contrato y desde la máquina. Sección nueva |
| EJ-N13.7 (README L3, L16, L20, L22; SALIDA §3 0.1.2, §7 0.1.3, §8 0.1.5; `capturas/0.1.x-n-*.png`) | RG | cita de versión | **Emulador** (G7-10): APK en i9dev con turno prioritario, `guion.sh servir` como receptor, emulador propio en hpdev con `recurso.sh emu levantar` (pide el turno KVM), cinco capturas del mismo tamaño, logcat tapado; al cerrar, `emu bajar`, `docker rm` y `volume rm`. Sección nueva |
| EJ-N13.9 (0.1.2, 5 capturas de la 1222) | RG | cita de versión | No se re-corre; queda SIN VERIFICAR con la nueva |
| EJ-N13.6 (0.1.3, `::0.1.3` y `chmod` en SALIDA §3) | RG | cita de versión + rodeo | No se re-corrió en la 1405. Es la candidata cuando el `chmod` desaparece (0.1.6) |
| EJ-N13.3 (0.1.3, 97 comprobaciones, Chromium) | RG | cita de versión | Sin emulador; un contenedor. Hoy SIN VERIFICAR con 0.1.5 |
| EJ-N13.2, 13.4, 13.5, 13.8 (E, lectura, sin carpeta) | capítulos | concepto con cita | `git diff <etiqueta anterior> <nueva> -- <archivo citado>`, sin cómputo |
| Parte 2 (1180): EJ-N13.11 («paquetes 0.1.0», `G7/Trazado.md:L99`), 13.12, 13.13 (espera U-1), 13.15 | `G7/Trazado.md` | cita de versión | La 0.1.0 del trazado ya no es la vigente: toma la que haya al lanzarse |

Después de cualquier corrida, sin cómputo: `armar.py` → `laminas_rg.py` → `temario.py` → `prueba_identidad.py` y `comprobar.py` → `Preliminar/armar.sh --comprobar`; `verificar/correr_todo.py` (V1 a V9) y `probar.py`; tras el commit, `armar.py` otra vez (revisiones) y V5. Ninguno de estos scripts mira una versión de UICascaron (grep de `0.1.` y `e63fe48`: 0 resultados).

## 3. Las láminas y la presentación

| Lugar | Su fuente | Tipo | Qué cambia |
|---|---|---|---|
| `Guias/07-…/LG-07.def.json` y `.svg` (L74 ficha, L252 WebAssembly, L334 U-1, L641 PROPUESTA, L646 U-2) | `Laminas/LG-07-…/LG-07.def.json` (L80, L258, L340, L344 «declaración (e63fe48)», L647, L652), `laminas_rg.py` | dibujo + concepto | No nombra ninguna 0.1.x. Cambia si cambia la declaración del paso 4 (literal de `e63fe48`), si U-1 o U-2 se resuelven, o con la parte 2 |
| `Laminas/LG-07-…/LEEME.md:L22, L55, L112, L121` | ídem | concepto | Metadato de fuentes |
| `02-Mapa-Conceptual/LC-00.svg:L664, L667`; `LC-00.def.json:L1958, L1974` | `Laminas/LC-00-Conjunto/LC-00.def.json:L1966, L1982` | dibujo + estado («AJ-2 · nueva · espera a UICascaron») | Con la parte 2, el rótulo. `verificar_lc00.py:L104` exige ese texto: cambia junto |
| `Presentaciones/…/fuentes/recortes.def.json:L21` (`LC00-G7`, zona `[3414, 2756, 1092, 930]`), `L22` (`LG07-paso1`) | RG, con `recortes.py` y `verificar.py` | dibujo | No por versión. Si la 1499 corre ciudades de LC-00 para la satélite, la zona de G7 se mide de nuevo |
| `Presentaciones/…/Guion.md:L135-L142` («Hoy está trazada») | RG (`presentacion_1163.py`) | estado | Ya es inexacto: la parte 1 está construida. No es de versión |
| `LG-MAP.def.json:L606-L607` («lo decide UICascaron») | `Laminas/LG-MAP-…` | concepto | Como el texto de Mapas |

## 4. Cómo sale una versión de UICascaron y cómo se entera la mesa

| Lugar | Tipo | Lo que dice |
|---|---|---|
| `Demo/versionado/paquetes.props` (origin/main) | número | `VersionDePaquetes` 0.1.5. «La etiqueta v{número} del repo tiene que coincidir (el workflow lo comprueba)» |
| `.github/workflows/paquetes.yml:L11-L15, L54-L59` | publicación | Corre en `push` de etiquetas `v*`: empaqueta, prueba que la plantilla se instancie y compile, y publica en GitHub Packages |
| `03-Integracion-Y-Versionado.md` §2.6 | concepto | Las líneas de versión de una app (cascarón, puente, contenido, definición…). No trata la versión de los paquetes |
| `06-Procedimientos-…md` §8.4-§8.5 | concepto | Qué línea sube cada cambio; publicar sólo desde una etiqueta alcanzable desde `main`, etiqueta anotada |
| Notas de versión | nota | No hay CHANGELOG ni sección de notas: la nota es el mensaje de la etiqueta anotada. v0.1.4: «Paquetes 0.1.4: “sin Listo” como dato del contenido (R-0012) y AspNetCore 10.0.16 por NU1903». v0.1.5: «…guiones ejecutables (R-0020)» |
| `Demo/plantilla/raiz/README.md:L34` | lista de subida | `VersionUICascaron` en `Directory.Build.props` y `.config/dotnet-tools.json`, más `versionado/puente.json` |
| `wiki/Instalar-los-paquetes.md:L37` | orden | `dotnet new install UICascaron.Templates`, sin versión |
| `UICascaron.Documentacion/Reportes/R-0001…R-0020` (21) y su `README.md` | registro | Ciclo: reporte → arreglo con prueba → feed local → «se publica una versión nueva de los paquetes» → «se cierra con la versión que lo resolvió». Sin tabla índice |
| Contradicción | registro | `R-0020-…md` dice «cerrado en los paquetes 0.1.5», y la etiqueta también. D38 (a) dice que UICascaron confirmó que sigue abierto y que lo arregla la 0.1.6. Ni el registro ni la etiqueta bastan como señal: hace falta la corrida |
| 0.1.6 | estado | A las 16:2x no hay etiqueta ni rama en origin (sólo `main` en `492255b`) |
| Cómo se entera hoy la mesa | canal | Por mensajes de la sesión de UICascaron: hasta la 0.1.3 en `G7/Insumos-UICascaron.md` (consultas 44 y 45; L83-L98, «Para subir la guía a 0.1.3»); la 0.1.4 y la 0.1.5, en `Decisiones-Presidencia.md` (ajuste de D35, L86, «segundo aviso de UICascaron»; D36; D38). Nadie mira las etiquetas: no hay sondeo ni suscripción |

## Lo que no pude comprobar

- Si hay GitHub Releases con notas: `gh` no está instalado en este host. [SIN VERIFICAR]
- Los renglones de fuente que doy por corrimiento salen de una muestra por capítulo (L95/26, L344/275, L370/301, L1680/269, L2656/333, L3028/132, L3174/278, L4538/884, L4919/88, L4950/119, L5370/539); el resto no lo comprobé uno por uno.
- Que las 9 copias de `Directory.Packages.props` sean iguales a la raíz: vi sólo la L90.
- Si la 1499 mueve la ciudad G7 de LC-00, y por lo tanto si el recorte `LC00-G7` cambia.
- Los README de la raíz de RG y el CHANGELOG se editan a mano: lo deduzco porque `armar.py` no los escribe; no busqué otro script que lo haga.
- Lo que la 0.1.6 cambia de verdad (R-0020 y la nota de subida de D38 c): no salió.

## 5. Agregado tras la crítica

2026-12-11 16:3x, en el ajuste del plan. Fuente: `Critica.md` §0, §1 y §2. La crítica contó 90 archivos con «uicascaron» (56 en RG y 34 en Láminas) y 39 fuera de este inventario: 17 copias `version-*` de las láminas y 5 de diseño, que no entran; **17 vigentes**, que van acá. Renglones según la crítica; comprobado en el ajuste sólo lo que dice «comprobado».

| Lugar | Tipo | Qué cambia cuando sale una versión |
|---|---|---|
| RG `Guias/01-…/Arquitectura-NET-Clean-1-Clean-Y-Arranque.md:L1797` (`#t-n13-2-1`) | enlace | Nada, mientras no cambien las anclas |
| RG `Complemento-Entorno-Contenedores-Git-CI.md:L724, L3863` (`#u-n13-5`, `#u-n13-7`) | enlace | Ídem |
| RG `02-Mapa-Conceptual/Rutas-De-Lectura.md:L29, L273` | enlace | Ídem |
| RG `Ejemplos/README.md:L35` | título y ruta | Nada por versión; cambia si se renombra la guía |
| RG `Arquitectura-NET-Clean.md:L15` | título | Ídem |
| `tools/laminas/LG-07/lg07.py:L25` | ruta fija a `07-Aplicaciones-Moviles-UICascaron` | Ídem |
| `Laminas/LG-07-…/Generadores/verificar_lg07.py:L36` y L100 | ruta fija; lee la §6 de `G7/Trazado.md` y espera 18 elementos (comprobado) | No por versión; se corre cuando la 1180 edita `Trazado.md` |
| RG `Ejemplos/07-Movil/…/EJ-N13.14/README.md:L11, L29, L37` | concepto con cita: diseño de red en `b5a215a` (L408-L418 de UICascaron); el receptor de UICascaron da 428 en `v0.1.3` y el ejemplo da 409 | Si cambian `Demo/DISENO-RED-Y-AUTENTICACION.md` o `Demo/tools/UICascaron.Receptor/` (rutas presentes en `origin/main`, comprobado) |
| EJ-N13.14 `Program.cs:L8` | concepto con cita | Ídem |
| EJ-N13.14 `Envios/Contratos.cs:L7` | contrato | Ídem |
| `Laminas/LG-07-…/Aplicacion.md:L12` | concepto: la declaración literal del paso 4 | Si cambia `declaracion-del-contenido.json` |
| `LG-07.svg` | dibujo | Como su `.def.json` |
| `Laminas/LG-MAP-…/LEEME.md:L92` | concepto («lo decide UICascaron») | Si UICascaron decide el canal de las teselas |
| `LG-MAP.svg` en Láminas | dibujo | Como su `.def.json` |
| `LG-MAP.svg` en RG | dibujo | Ídem |
| `Laminas/LC-00-Conjunto/LEEME.md:L146` | estado | Con la parte 2 (el rótulo «espera a UICascaron») |
| `LC-00.svg` en Láminas | dibujo + estado | Ídem, junto con `verificar_lc00.py:L104` |

**Las tres bases.** Además de `e63fe48` (216 renglones, 258 veces), AM cita `c7b7ff4` en 21 renglones (L333, L522…) y `b5a215a` en 17 (L3719, L4027…; capítulo U-N13.6). Recuento comprobado en el ajuste (`grep` sobre AM). Las dos están contenidas en etiquetas viejas (`c7b7ff4` desde `v0.1.3`; `b5a215a` desde `v0.1.0`). La fila «fuentes al pie» de la §1 vale para las tres: cambian sólo si el diff del archivo citado no es vacío o si la presidencia mueve una base.

**Lo que ninguna prueba mira.** EJ-N13.1 arma un feed local desde la etiqueta (`SALIDA.md:L70, L80`: «la corrida no usó GitHub Packages»). No hay prueba de que el paquete publicado en `nuget.pkg.github.com` se instale como lo hace el lector. Hacerla pide una credencial `read:packages`: es un pedido a INFRA.

**La señal de publicación.** La 1494 incluye «paquetes 0.1.6» al final de una fase de arreglo y puede cerrar sin publicar: el cierre de la fase no prueba la etiqueta ni el flujo `paquetes.yml`. Estado a las 16:35: `origin/main` = `492255b`, última etiqueta `v0.1.5`, sin 0.1.6 (comprobado con `git fetch` y `ls-remote`).
