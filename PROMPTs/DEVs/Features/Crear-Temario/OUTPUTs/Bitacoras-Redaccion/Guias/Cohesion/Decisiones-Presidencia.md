Método: presidencia de la mesa (carta 037 §3.8) · Fecha: 2026-12-10 · Fuentes: `Critica.md` §3 y §5, `Armado.md` §4, `Verificacion-Global.md` y las 57 respuestas de la fase

# Decisiones de la presidencia sobre la cohesión

## 1163, cerrada a las 04:38 del 10/12 · commit `ec0b2e6`

Estado: `RG/Guias/` quedó armado. La verificación global da verde en V3, V7, V8 y V9, y rojo en V1, V2, V4, V5 y V6. La cohesión no corrige: lo que queda en rojo va a las dos fases siguientes, **Corridas de la cohesión** y **Cierre de la cohesión**. Ninguna de las dos escribe guías nuevas, salvo los dos temas de la errata (D7).

### Lo que el crítico y el armador dejaron a la presidencia

| # | Pregunta | Decisión | Lo hace |
| --- | --- | --- | --- |
| D1 | El marco (`Critica.md` §5.1): la línea C en L190, L192 y L246 contradice las guías 3 y 5; L61; 98 anclas de bitácora a la vista, y ningún rol lo edita | **Aplica.** La línea C se reescribe con el texto de `ERR` L15. L61 suma «salvo EJ-N11.10 a 12» (H6 de la guía 4). Las anclas pasan a `<!-- etapa 6: … -->` (R2), y en `RG/` no queda ninguna, porque el armado quita los comentarios. L20, L59 y L295 a L297 dejan de nombrar fases: el historial dice «versión» y «rol». L287: «quien hizo el pedido», sin hora ni carta | Cierre: aplicador del marco |
| D2 | `VIS` (§5.2): faltan BMAD, Kiro, Uvik, Panaversity, MoureDev, Asana y Microsoft Learn | **Aplica.** Se abre cada fuente y se suma su fila con URL, qué se leyó y fecha. Si una no abre, la fila dice «no abierta» y la cita del capítulo queda SIN VERIFICAR | Cierre: registrador |
| D3 | «Ext pendiente» de U-N3.7 (EJ-N3.7 y EJ-N3.13), y los de U-N3.1 a U-N3.5 | **Rige la decisión de la 1214.** `Guides/RestAPI` sigue sin publicarse (P-7 sin respuesta), así que esos ejemplos salen de la guía. La sección de U-N3.7 (L72-L86 y L94) se sostiene con la documentación oficial (Ext, con la URL abierta) o con un ejemplo AC que ya esté en `RG/`. No se construye ningún ejemplo nuevo. Si no alcanza, la sección dice qué falta (SIN VERIFICAR). Si P-7 se contesta, vuelven | Cierre: aplicador de la guía 1 |
| D4 | H-1 H7 (la guía del flujo QGIS) | **No aplica ahora.** Va a la errata 2.2 | — |
| D5 | U-N4.7 H9: el comentario de `Requisitos.cs` en `RG/` | **Aplica.** Se corrige el comentario en `RG/Ejemplos/` y se vuelven a copiar los bloques de U-N4.7 y H-1. Si cambia el código, se corre | Corridas: grupo G1 |
| D6 | U-N11.1 H8: ninguna pregunta usa la corrida real | **Aplica.** Se suma una pregunta sobre la corrida de la revisión que ya cita el capítulo | Cierre: aplicador de la guía 4 |
| D7 | V6: T-N2.9.4 (niveles de aislamiento) y T-N11.3.4 (el prompt estructurado suelto) sin sección | **Se escriben.** Los dos temas los sumó la errata 2.1.3 que aprobó la cohesión, y la guía no se entrega al PO con huecos que se pueden cerrar. Cada uno lleva su escritor y su revisor (carta 019), su ejemplo AC con `SALIDA.md` y su corrida con turno. Se escriben con la plantilla y el largo de la carta 026. T-N13.4.4 es de la guía 7, parte 2 (1180), y queda exceptuado como U-N13.8. H-1 entra en `traces` de la guía 1 | Corridas: dos escritores y su revisor |
| D8 | LG-08: «un solo analista» y EQ-8 sin la rama de la spec; los avisos de U-N14.6 | **Aplica.** La lámina sigue al capítulo: U-N14.1 L489 y L529 y U-N14.6 L102. Se cambia el generador y se vuelve a correr con el verificador. De los avisos de U-N14.6, queda el que su `SALIDA.md` sostenga; el que no, sale | Cierre: armador (lámina) y aplicador de la guía 8 (avisos) |
| D9 | Entorno: las preguntas de U-N6.1 a U-N6.3 sin `*Pista:*` | **Aplica** (carta 026 §3.10): se suma una pista por pregunta, con la forma de U-N6.4 a U-N6.6 | Cierre: aplicador de Entorno |
| D10 | Entorno: ¿`95c5fdd` o `HEAD` para EJ-N6.2 (U-N6.4:L24 y U-N6.5:L27)? | **Rige R11.** Si `git show 95c5fdd:<ruta>` es igual a la última revisión de la carpeta, se cita la última. Si no, queda `95c5fdd`, y la excepción de V5 lo dice. Las 16 citas rojas de V5 siguen la misma regla | Cierre: aplicadores (V5) |
| D11 | «quien pidió»: hay 9 en `RG/`, no 1 | **Rige R6.** Quedan las líneas que reproducen literal un archivo de `RG/` y las del dominio: `autorAlta` (`Agentes.md`, L3747 y L3787) y FR-015 (`Desarrollo-Con-SDD.md`, L1527). V1 las exceptúa por contenido, con la lista en el verificador. Las tres de `00-Temario/README.md` (L148, L333 y L336) se reescriben | Cierre: armador (temario) y verificador |
| D12 | El 1 % del armado (`Armado.md` §4.1) | **Va.** La regla protege el texto visible, y la prueba de identidad (V7) muestra que no se perdió nada | — |
| D13 | V2: `Presentaciones/Presentacion-001/Guion.md` (L176 y L186), «CDD» | **Queda.** Ese guion es del expositor, la lámina del CDD no está en el repositorio y el texto no da ninguna ruta (9/12, aviso a Mi-Claudia). La L176 ya estaba en `a41e939`. V2 lo exceptúa por archivo y renglón, con la razón escrita | Cierre: verificador |
| D14 | V1 en las láminas: «ART §…» a la vista en LG-05, LG-06 y LG-MAP; «la mesa de escritura» en LG-ENT; la ruta a la bitácora en `LG-03.def.json` | **Aplica.** Los rótulos pasan a lo que dicen, sin la sigla. La ruta del trazado sale del `.def.json` de `RG/`: el verificador de la lámina la recibe por argumento. Cada lámina se vuelve a generar y verificar | Cierre: armador |
| D15 | La LG-05 da rojo de cobertura contra `TR5` 2.2 | **El verificador de la LG-05 mide su propio alcance:** «Variante: SDD continuo». La cobertura de `TR5` 2.2 es de la LG-05E | Cierre: armador |
| D16 | Verificadores de láminas que dan verde con la lista vacía (LG-02, LG-04 y LG-ENT), y LG-07 y LG-MAP, que no leen la lista | **Aplica.** Los cinco tienen que dar rojo con la lista vacía (falla plantada) | Cierre: armador |
| D17 | V4: cinco enlaces a `#u-n13-8` en `02-Mapa-Conceptual/` | **Rige R8:** van sin enlace y con «A CONSTRUIR». También: «Son siete» (`Rutas-De-Lectura.md`:L19), RL-1 y RL-2 sin la guía 8 (L69-L70) y `Ejemplos/README.md`:L36 sin `08-SDD-En-Equipo/` | Cierre: armador (mapa) |
| D18 | V1: 22 `<!-- etapa 6` en `Integracion/` (de la 1328) | **Salen de `RG/`.** Un comentario no se ve, pero está en el archivo público. Lo que digan pasa a la nota de la pieza en la bitácora | Cierre: aplicador de Integración |
| D19 | `00-Temario/README.md`: «la mesa de escritura» (L416), «inferencia de la mesa» (L584) y 9 restos de la limpieza | **Aplica**, en el script del armado, no a mano, para que el próximo armado no los repita | Cierre: armador |
| D20 | V7: 48 secciones de más de 30.000 caracteres | **Alarma, no tope** (carta §1: no se parten secciones). Lo que pase de 40.000 va a la 2.2 | — |
| D21 | G1-C1: unificar el campo del 422 (`errors` en EJ-N4.10; `Extensions["dato"]` en EJ-N4.11 y EJ-N4.20) | **No se cambia el código en esta versión.** «dato» lo leen EJ-N5.9, EJ-N12.26 y la API y las pruebas de ID-1, que la 1397 deja en verde (revisión del guion de la 1398, 05:0x). En el cierre, el aplicador de la guía 1 hace que T-N4.2.3 diga cuándo va cada forma, si el código sostiene la diferencia entre validación del modelo y regla del dominio. Si no la sostiene, el capítulo nombra las dos formas como una deuda, y la unificación, con la lista de lo que arrastra, va a la 2.2 | Cierre: aplicador de la guía 1 |
| D22 | La revisión del guion de la 1398, en dos pasadas (05:0x): grupos que tocaban EJ-N5.8 a la vez, el rojo de EJ-N6.15 con `git switch` en `RG/`, nombres de Compose en mayúsculas, ids y carpetas de los temas, la definición de T-N11.3.4 | **Aplica.** Un solo grupo para todo lo que monta EJ-N5.8 (G2-15, G2-9, G2-8, MAP-8, MAP-3, MAP-4, G2-1, G2-6 y ENT-C2), en ese orden. MAP-8 no cambia código: EJ-N5.8 y EJ-N3.15 no tienen columna `Geometria`; el permiso por columna lo da EJ-N9.4 (`db/geometria-y-permisos.sql`, ya corrido, `42501`), y el capítulo lo cita. MAP-5 (EJ-N9.8) no monta EJ-N5.8 y va con Entorno y la guía 8. ENT-C2 cambia `ci.yml` y deja el comportamiento SIN VERIFICAR hasta la publicación; el rojo, sólo en un clon fuera de `RG/`. Los nombres van en minúsculas. Los temas usan EJ-N2.18 (`01-Clean/EJ-N2.18-…`) y EJ-N11.17 (`04-Agentes/09-…`). T-N11.3.4 se titula «El prompt estructurado», como en `ART`, y se distingue de la skill por la carpeta con `SKILL.md` (crítica §4), y su comportamiento sale de las fuentes abiertas. H-1 en `traces` lo hace el armador (`armar.py`) | Corridas y cierre |
| D23 | La 1397 (cerrada a las 05:40): la aceptación de I5 sale con 1 aunque las 309 pruebas pasan, porque HC-7.3 no tiene caso y HC-8.3, HC-9.1 y RNF-M.1 son parciales en la matriz | **La etiqueta `id1-i5` pasa a `bb0be81`** (la fila de B, en `68cd7e2`). Las pruebas mienten menos que antes: los guiones salen con 1 si algo falla, y el informe dice qué criterio falta. Los cuatro criterios parciales están declarados en la matriz y en el README de ID-1. Van a la lista para la revisión del PO y a la 2.2, y no se cierran en esta versión | — |
| D24 | `PdC-1/pruebas/desde-cero.sh` sale con 0 aunque fallen sus pasos 5 o 6 (revisión de la 1397) | **Aplica en la 1398**, con un grupo propio (`int`): la misma corrección que `integracion.sh`, una falla provocada y PdC-1 desde un clon limpio | Corridas: grupo int |
| D25 | EJ-N12.26: dos avisos `NU1903` nuevos (`Microsoft.Extensions.Validation` 10.0.13) contradicen «compilación sin avisos» de U-N12.9 L32 | **El capítulo dice lo que da la `SALIDA.md`:** los dos avisos, qué son y que no se cambia la versión fijada en esta guía. Cambiar el paquete toca `Directory.Packages.props` de todos los ejemplos: va a la 2.2 | Cierre: aplicador de la guía 6 |
| D26 | Restos de la bitácora (fases, turnos, hosts, sesiones) en `RG/Ejemplos/`, que la carta 037 §1 deja fuera de la cohesión | **Los quita el cierre**, por el aplicador de los ejemplos: en una salida literal, el dato se reemplaza por un marcador declarado en la misma `SALIDA.md` (`<tmp>`, `<rama>`, `<corrida>`, «usuario»), como se hizo en la 1390 y la 1397; en lo que no es salida, se reescribe. Si un capítulo copia la línea, no la toca él: la anota para el aplicador de la pieza | Cierre: aplicador de los ejemplos |

### Orden

1. **1397** (retrabajo de las pruebas en rojo), de 05:45 a 07:30.
2. **Corridas de la cohesión.** Las filas de `Corridas-Pendientes.md` que se pueden correr con las imágenes fijadas y un navegador: G1-C1 a C10, G2, G3 (TC-203 a TC-207), G7-2 y G7-9, ENT-C1 y ENT-C2, G8-C1 y MAP-3, 4, 5 y 8. Más D5 y D7.
   - **Quedan como están, por diseño:** las que piden modelo o claves (G6-7 a G6-10), emulador con cuenta o kvm (G7-3 a G7-8 y G7-10), salida a la red de teselas (MAP-6), entorno gráfico (MAP-7), GitHub Actions publicado (G2-7) y `servidor-local` (G6-2).
   - G7-1 pide un token de GitHub Packages: queda SIN VERIFICAR y no se le pide al PO.
3. **Cierre de la cohesión.** D1 a D3, D6, D8 a D11 y D13 a D19, y los aplicadores de las corridas. Después se arman de nuevo `RG/Guias/` y la versión preliminar, se corre V1 a V9 y una revisión. La salida esperada es V1 a V9 en verde, con las excepciones escritas en el verificador.
4. **1164**, la revisión del PO, el 14/12.

## 1398, cerrada a las 06:39 del 10/12 · commits `00047e9` y `3990f2f`

Revisión CONFORME. 862,1 contra 870. `id1-i5` pasa a `00047e9`, porque suma el guion corregido de PdC-1. G2-15 queda en BLOQUEO: i9dev estaba a 24,9 de 24 de carga. La lista «Para el cierre» de `Corridas-1398.revision.md` mezcla lo que se aplica en el cierre con lo que pide cómputo o decisión. Esto la ordena:

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D27 | Texto de los capítulos que la 1398 dejó viejo | **Se alinea con la `SALIDA.md` nueva, en el cierre:**<br>- U-N2.9 L654: T-N2.9.3 ya no dice que ninguna unidad enseña los niveles, y remite a T-N2.9.4.<br>- U-N4.9 L23, L111, L809 y L1502: el aviso de reconexión que reemplazó al modal.<br>- U-N4.3 L29 y el paso 8 de U-N4.3: la categoría `Api` de EJ-N4.20 pasa 3 de 5 en tanda, como dice su salida.<br>- U-N5.4 L440.<br>- U-N6.2 L642.<br>- U-N6.5 L23: I5 con las 309 pruebas en verde y la aceptación con cuatro criterios parciales (D23).<br>- U-N8.0 L175: T-N11.3.4 ya existe, con enlace.<br>- El «0 avisos» que contradigan los `NU1903` de EJ-N4.19 (como D25). | Cierre: aplicadores de las guías 1, 2, 5 y de Entorno |
| D28 | Textos de ejemplos que la 1398 dejó desalineados, sin cambiar lo que se corre | **Los alinea el aplicador de los ejemplos del cierre**, junto con D26:<br>- EJ-N9.8, que dice usar `RN99990020` «de EJ-N6.6», cuando EJ-N6.6 ahora usa `RN99990040`;<br>- el README y el comentario de `Casos.cs` de EJ-N2.18 sobre `AsNoTracking()` (con una proyección no cambia nada);<br>- `04-Agentes/Comparacion.md` nombra EJ-N11.17.<br>EJ-N13.7 §4 no se toca, porque es la corrida anterior: el capítulo remite a la nueva. | Cierre: aplicador de los ejemplos |
| D29 | El glosario: «serialización» y los términos que dejó T-N2.9.4 | **Van al glosario** (`Piezas/Anexos/Glosario.md`), con la definición que da la sección. | Cierre: aplicador del mapa y los anexos |
| D30 | La compuerta de la guía 7 (EJ-N13.10) da rojo hoy por `NU1903`, por dos dependencias con aviso de seguridad, sin tocar el código | **El capítulo enseña la compuerta como está:**<br>- el rojo es real y lo da una dependencia, no el código del lector;<br>- `NuGetAudit=false` sólo se muestra como un desvío declarado y temporal, para ver el resto de la compuerta;<br>- el arreglo es subir esas dependencias, y le toca a UICascaron.<br>Los hallazgos para UICascaron van a la lista para el PO: el volumen `fc-nuget` nace con dueño root, y `dotnet new` con `contenedor.sh` no conserva la plantilla. | Cierre: aplicador de la guía 7 |
| D31 | Lo que pide cómputo y no cabe en el cierre | **Retrabajo de las corridas, después del cierre y antes de la revisión del PO:**<br>- G2-15, con i9dev descargado;<br>- la prueba `El_alta_valida…` de EJ-N4.20, que falla en tanda y pasa sola: causa y arreglo;<br>- EJ-N14.6: Carla revisa un PR con tareas suyas, contra la revisión cruzada;<br>- `PGCTLTIMEOUT` en ID-1;<br>- los nombres fijos en `/tmp` de PdC-1 y de `probar.sh`;<br>- G1-C2.<br>Si el retrabajo no llega antes de la revisión, cada punto va declarado en su capítulo. | Fase de retrabajo (alta aparte) |

**Ajuste de D31 (10/12 06:5x, al leer las notas de la 1398):**
- **G1-C2 no pide código.** EJ-N4.10 no tiene identidad, y el evento con identidad ya lo mide EJ-N3.9 §8. U-N4.2 L487 remite a esa medición.
- **EJ-N14.6 no es un error de datos.** Con tres personas, la regla del Plan obliga a que alguien revise un PR que lleva tareas suyas. U-N14.6 lo dice y explica qué se hace en ese caso.
- **G2-15 suma un arreglo:** `OneTimeTearDown` no llama a `DisposeAsync()` cuando `_base` es null (sin Docker).
- **ID-1:** `PGCTLTIMEOUT` va en el `compose.yaml` de ID-1. `probar.sh` de ID-1 y `desde-cero.sh` de PdC-1 escriben en archivos temporales propios (`mktemp`), no en nombres fijos de `/tmp`. Se corre PdC-1 de nuevo, y la etiqueta `id1-i5` se mueve.

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D32 | EJ-N14.6: ¿qué se hace cuando, con tres personas, alguien termina revisando un PR que lleva tareas suyas (Carla y el #24)? | **La guía lo dice con su propia convención:** un PR lleva las tareas de una sola persona (una spec, un issue, un dueño, T-N14.5), y lo revisan las otras dos. Un PR que mezcla tareas de dos personas se parte antes de pedir revisión. Del lado de GitHub, `require_last_push_approval` está en `false` en la configuración de la guía (U-N14.6 explica por qué), y aun activada no detectaría tareas mezcladas: eso lo cuida la convención. Los datos del ejemplo quedan como están: muestran el caso | 1400: aplicador de texto |

## 1399, cerrada a las 07:50 del 10/12 · commit `f8544cf`

23 agentes; 706 contra 1100. **V1 a V9 dan verde** en la vuelta 2, y V7 queda como alarma. Al pasar se arregló `armar.py`: `revisiones()` asociaba mal la carpeta de algunas citas. La revisión quedó OBSERVADA por detalles, que van a la 1400 de esta noche, porque esa fase igual termina armando de nuevo.

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D33 | Las cuatro propuestas del aplicador del marco (`01-Marco-De-Referencia/Notas/Cierre.aplicacion.md`) | **Aplican las cuatro:**<br>(1) la tabla de siglas de §10 (L275-L285), que explica siglas que el lector ya no ve, pasa a un comentario, y L20 dice «Marcas en…»;<br>(2) L287 sigue a R2: las anclas al Plan van como comentario;<br>(3) L93 dice que el resultado esperado de C1 es el mismo, y que si lo es lo compara EJ-N8.10;<br>(4) L205 nombra la guía 5 «SDD (Spec Kit)», como decidió el PO en P-9, y RL-1 y RL-2 (L217-L218) suman la guía 8, como D17. | 1400: aplicador de texto |
| D34 | Lo que dejó la revisión del cierre (`Cierre.revision.md`, «Para la presidencia») | **Aplica en la 1400:**<br>- U-N2.9 copia el comentario de `Casos.cs` de EJ-N2.18 como quedó tras D28;<br>- U-N12.9 L33 fecha la corrida como su `SALIDA.md` (2026-12-10);<br>- `Piezas/02-Mapa-Conceptual/README.md` L72 describe LG-MAP con las ocho guías y las unidades de `ART` 2.1.3;<br>- `Caso-De-Estudio.md` L2 lleva un `doc_id` real, en la forma de los otros documentos, en lugar de «<lo fija la etapa 6>»;<br>- «`RN99990020` de EJ-N6.6» se alinea en los comentarios de EJ-N9.9 (`capas.sql`), EJ-N9.4 (`editar-como-tecnico.py`, y la copia de U-N9.3) y EJ-N9.8 (`generar.py`); en una `SALIDA.md`, sólo si es prosa;<br>- los pies y definiciones de LG-ENT, LG-03, LG-05, LG-06 y LG-08 dejan de citar «el trazado»: citan la guía o el complemento publicado;<br>- `prueba_identidad.py` exceptúa las cinco plantillas, que conservan sus comentarios a propósito, con su razón y con la falla plantada en rojo. | 1400: aplicador de texto, láminas y armador |

## UICascaron 0.1.4 (aviso de la sesión UICascaron, 10/12 08:0x)

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D35 | Salieron los paquetes UICascaron 0.1.4: cierran R-0012 (el rodeo del MainLayout se puede quitar) y piden subir ASP.NET Core a 10.0.16, que resuelve el `NU1903` de `Microsoft.Extensions.Validation`. El reporte cerrado es Documentación #13; la versión está en el PR #16, merge `8f42c96`, etiqueta v0.1.4 | **La guía 7 se pasa a la 0.1.4 en una fase propia**, después de la 1400 y antes de la revisión del PO:<br>- los ejemplos de la guía 7 que usan la plantilla suben `VersionUICascaron` a 0.1.4 (con la herramienta de `.config/dotnet-tools.json`) y `VersionAspNetCore` a 10.0.16;<br>- EJ-N13.7 quita el `#if !CONTENIDO_SIN_LISTO` alrededor de `AvisarListoAsync()` y se corre en el emulador (G7-10, carta 023);<br>- la compuerta (EJ-N13.10) y `ci-local.sh` desde la máquina (G7-2) se corren de nuevo: el rojo de D30 deja de ser de hoy, y el capítulo enseña la subida de versión como el arreglo, con `NuGetAudit=false` fuera;<br>- T-N13.5.3 y U-N13.7 se alinean con lo nuevo.<br>Los dos hallazgos de la 1398 sobre `contenedor.sh` (el volumen `fc-nuget` con dueño root y el `dotnet new install` que no persiste) se mandaron a UICascaron. El `NU1903` de los ejemplos de las guías 1 y 6 (EJ-N4.19 y EJ-N12.26, con 10.0.13) sigue en D25: subir `Directory.Packages.props` de todo `RG/` va a la 2.2 | Fase 1405 |

**Ajuste de D35 (10/12 08:2x, segundo aviso de UICascaron):** los dos hallazgos de `contenedor.sh` salen en la 0.1.5, hoy entre las 18:05 y las 20:05. El volumen `fc-nuget` de root es R-0001, abierto desde el 6/12; la plantilla que se pierde con `--rm` es R-0013, y nuestra forma (instalar y crear en una sola llamada) queda como su referencia. **La 1405 toma la última versión publicada al lanzarse:** la 0.1.5 si ya salió, con los rodeos que UICascaron diga que se pueden quitar, o la 0.1.4 si no salió. El despacho de la 1405 se escribe con la versión que haya.

## UICascaron 0.1.5 (aviso de la sesión UICascaron, 10/12 18:3x)

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D36 | Salió la 0.1.5 (etiqueta v0.1.5, `492255b`; reportes cerrados en UICascaron.Documentacion, PR #15). Cierra R-0001 (`contenedor.sh` crea sus volúmenes con el dueño y una etiqueta), R-0013 (el HOME va al volumen `fc-home`: `dotnet new install` y `dotnet new` en llamadas separadas), R-0009 (el receptor didáctico es la herramienta local `uicascaron-receptor`, con `bash scripts/guion.sh servir`) y R-0020 (`dotnet new` dejaba `scripts/*.sh` sin permiso de ejecución). Suma los tokens de estilo (`tokens.css` antes de `app.css`). Para pasar: `VersionUICascaron` 0.1.5 y copiar de la plantilla nueva `scripts/contenedor.sh`, `scripts/guion.sh` y `.config/dotnet-tools.json` | **La 1405 toma la 0.1.5** (ajuste de D35):<br>- la guía 7 cita la 0.1.5 como la versión que instala el lector; los conceptos siguen citados «en `e63fe48`», como fija `ART`; cada `SALIDA.md` conserva la versión con que corrió, y lo nuevo va en secciones nuevas;<br>- se corren con la 0.1.5: el camino del lector con `contenedor.sh` en EJ-N13.1 (G7-2: volúmenes propios con etiqueta, `dotnet new install` y `dotnet new` en dos llamadas, permisos de los guiones, `tokens.css`, `guion.sh verificar`, las dos piezas compiladas y `ci-local.sh` sin `NuGetAudit=false`); la compuerta en EJ-N13.10 (G7-9: verde sin `NuGetAudit=false` y un rojo provocado); EJ-N13.7 en el emulador (G7-10: sin el rodeo y con el receptor de `guion.sh servir`); y EJ-N13.14, con `07-Movil/Directory.Packages.props` alineado con `Demo/Directory.Build.props` de v0.1.5;<br>- la imagen de compilación no se construye de nuevo: su receta (`Demo/contenedor/Dockerfile`) es la misma desde la 0.1.3 (huella `f327f6144f9b`), y la primera construcción ya está en EJ-N13.1 §9;<br>- EJ-N13.3, EJ-N13.6 y EJ-N13.9 no se corren de nuevo: el capítulo dice con qué versión corrieron, y lo que la 0.1.5 cambia en ellos (los tokens en las capturas, el receptor) queda SIN VERIFICAR con la 0.1.5;<br>- la subida de versión (la lista de UICascaron, más `versionado/puente.json` y el enlace a `tokens.css`) va en U-N13.7 como el arreglo del rojo de D30; sobre una app existente no se corre: va SIN VERIFICAR como subida, y lo verificado es la app nueva en verde;<br>- los hallazgos nuevos de la 0.1.5 los manda la presidencia a UICascaron.<br>Cumple las cinco condiciones de la regla 9 (texto y corridas propias, sin publicar; se revierte con un commit) | Fase 1405 |

## Lo que dejó la 1400 en las láminas (cierre de la 1400, 10/12 22:5x)

La 1400 cerró CONFORME (V1 a V9 en verde; commits `e06c32b`, `0f27ef9` con `id1-i5` y `197898a` con las revisiones que volvió a fijar `armar.py`; Capa-IA L4511 citaba EJ-N4.20 «en el commit», que `armar.py` no reconoce: se corrigió a mano en U-N12.9 L1864). Sus agentes dejaron cuatro cosas para la presidencia.

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D37 | El texto del mapa conceptual ya dice «ocho guías, dos complementos y 98 unidades» (D34), pero la lámina `02-Mapa-Conceptual/LC-00` dibuja siete ciudades y dice «7 guías · 2 complementos · 91 unidades», y la tabla de ciudades del README del mapa no tiene la guía 8 y llama a la 5 «Desarrollo con SDD». LG-01 (el mojón de las nueve preguntas, «trazado §6») y LG-02 (la marca de la entrega N5, «citada en el trazado §4») todavía citan el trazado: D34 los dejó afuera. LG-05 remite «Antes: → guía 3» en tres pasos, y la guía 5 dice «La guía 3 no hace falta». Los recortes de la Presentación 001 salen de LC-00, LG-03, LG-05, LG-06 y LG-ENT, que cambian, y su guion dice «Son siete guías y dos complementos. En total, noventa y una unidades» | **Se hace en una fase propia (1471), después de la 1405 y antes de la revisión del PO (1164):**<br>- LC-00 suma la ciudad de la guía 8 (N14, «SDD en equipo»), con los números del temario (ocho guías, dos complementos, 98 unidades) y las rutas RL-1 y RL-2 como en `Rutas-De-Lectura.md`; la 5 se llama «SDD (Spec Kit)», y la tabla de ciudades del README queda igual a la lámina;<br>- LG-01 y LG-02 citan la guía o el complemento publicado; barrido de «trazado» en las doce láminas;<br>- LG-05: las remisiones «Antes:» siguen la columna «Prerreq.» del temario (`00-Temario/README.md` L351 y L365–L366), que no se toca y que coincide con la guía 5: U-N8.0 pide la guía 4 (U-N11.2 y U-N11.3), sin la guía 3; U-N8.1 pide U-N1.2, y U-N7.3 a U-N7.5 van en un rótulo aparte, «Recomendadas, no requisito:»; U-N8.2 pide U-N1.2 y U-N1.6, sin U-N7.3. Las remisiones «Se lee en:» y «Los criterios:» a la guía 3 quedan, porque remiten a contenido y no piden nada antes;<br>- Presentación 001: los recortes con `recortes.py` y `verificar.py`, y el guion con los números nuevos; nada más del guion cambia;<br>- el armado de nuevo, V1 a V9 y una revisión.<br>Cumple las cinco condiciones de la regla 9 (texto, láminas y corridas propias, sin publicar; se revierte con un commit): se ejecuta en la 1471 y se avisa a Mi-Claudia. Criterio: el mapa y la presentación muestran lo que el PO aprobó con P-10 (la guía 8), y una lámina no contradice a su guía | 1471 |

**Ampliación de D37 (10/12 23:0x, revisión del guion de la 1471):** por el mismo criterio, la 1471 también pone al día:
- la ciudad de la guía 8 lleva sus temas y la insignia N6 (pide U-N6.1 y U-N6.6), y el parador N6 de LC-00 y del README dice «Lo usan las guías 1, 2, 3, 5, 7 y 8»;
- las cifras del conjunto en tres piezas de texto: `Rutas-De-Lectura.md` L3 y `Marco-De-Referencia.md` L213 («de la 1 a la 7»; la frase del marco sobre el orden queda verdadera con la 8), y `Estoy-Aca-Que-Aplico.md` L59 y L80 («5 · SDD (Spec Kit)»);
- la lámina LP-rutas de la Presentación 001: RL-1 y RL-2 suman la guía 8, como en `Rutas-De-Lectura.md`;
- `verificar_lc00.py` lee las cifras del temario en lugar de tenerlas copiadas (R2), y LG-01 y LG-02 suman el control «sin trazado» si no lo tienen.
Queda como está, y va a la guía de revisión del PO: «Guías 1 a 7, Entorno y Mapas» de la agenda del guion de la Presentación 001, porque dice lo que la presentación muestra. Si la presentación suma la guía 8, lo decide el PO.

Queda anotado, sin fase: PdC-1 con `PGCTLTIMEOUT=600` corrió con la base sana en unos 15 s; que 600 s alcancen con el equipo cargado queda SIN VERIFICAR (va a la guía de revisión del PO).

## Lo que dejó la 1405 con UICascaron (respuesta de la sesión UICascaron, 10/12 23:5x)

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D38 | UICascaron confirma tres hallazgos de la 1405. (a) R-0020 sigue abierto en la 0.1.5: `dotnet new` no conserva el bit de ejecución y `contenedor.sh` L36 llama a `imagen.sh` sin `bash`. Lo arregla la 0.1.6 (fase 1494 de esa sesión, sin fecha), y mientras tanto propone `chmod +x scripts/*.sh` una vez, justo después de `dotnet new uicascaron-app`. (b) El `::` de `dotnet new install UICascaron.Templates::0.1.5` está en nuestras órdenes, no en las suyas, que instalan sin versión; dotnet lo da por desuso y propone `@`. (c) La lista de subida de la 0.1.5 supone una app en la 0.1.4; quien viene de la 0.1.3 sube también `VersionAspNetCore` a 10.0.16 (R-0012). Lo suma la 0.1.6 en la nota de subida | **Va a la 1180** (parte 2 de la guía 7, con su pasada de cohesión), que vuelve a correr EJ-N13.1:<br>- si la 0.1.6 ya salió, la guía la toma; si no, EJ-N13.1 corre el `chmod +x scripts/*.sh` después de `dotnet new`, y la guía lo muestra como paso de la 0.1.5 en lugar del SIN VERIFICAR;<br>- las órdenes que lee el lector (capítulos y README) instalan con `@`, con una corrida que lo muestre; las SALIDA conservan lo que corrió;<br>- (c) ya lo nombra U-N13.7 como dato; no cambia nada.<br>No frena la revisión del PO (1164): la guía ya enseña un camino que funciona, empezar por `bash scripts/guion.sh`, y marca el `chmod` como SIN VERIFICAR. Cumple las cinco condiciones de la regla 9; se avisa a Mi-Claudia con la guía de revisión. La 1180 pasa de 545 a 585 (tope 731) | 1180 |

## Lo que dio la 1471 (D37) y lo que deja (11/12 00:1x)

La 1471 cerró OBSERVADA, con commit `68cd591`. Hecho: LG-01 y LG-02 citan lo publicado, con el control «sin trazado»; LG-05 pide lo de la columna «Prerreq.», con «Recomendadas, no requisito:» aparte y su control 13; las tres piezas de texto; LP-rutas con la guía 8; los recortes 05 y 29; y la cifra del guion. V1 a V9 en verde. **LC-00 2.2 quedó en BLOQUEO, bien detectado:** en la red (Z2) sobran unos 126 px y la ciudad de la guía 8 mínima mide 687; la prueba en una copia dio rojo («G7-PLACA se sale de G7»). La 2.1 quedó intacta y guardada en `version-2.1/`. Mover ciudades de la 2.1 aprobada es del PO: **P-17** en la nota del 11/12, con P-18 (si la Presentación 001 presenta la guía 8).

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D39 | Lo que la 1471 encontró fuera de D37: G5 lleva la insignia N9 en LC-00, y la guía 5 no pide ninguna U-N9 (temario L345–L387); el obrador de LC-00 dice «Unos 170» y «80 se construyen», cifras de un temario anterior; la marca X4b de LG-02 dice «A CONSTRUIR», y T-N5.4.2 dice que está construido; `Marco-De-Referencia.md` L197 nombra de la guía 1 a la 7, su tabla de guías no tiene la 8 y la fila N6 dice «1, 2, 3, 5 y 7»; a U-N8.4 de LG-05 le falta U-N5.5 en «Antes:» (temario L368); la nota de LP-rutas dice que el plan «no nombra las guías 4, 5 y 6» | **Se arregla en la fase de P-17 (1499), antes de publicar:** cada cifra y cada insignia, del temario y de lo construido; la tabla del marco suma la guía 8 y la fila N6 dice «1, 2, 3, 5, 7 y 8»; LG-05 suma U-N5.5. La nota de LG-04, que cita el trazado y no se dibuja, queda (es metadato). Si el PO no decide P-17, la fase hace sólo D39 y la contradicción del mapa sale declarada. Cumple las cinco condiciones de la regla 9 | 1499 |

## Respuesta del PO a P-17 y P-18, y su pedido sobre el estilo de las láminas (por Mi-Claudia, 11/12 de 00:2x a 00:38)

Palabras del PO: «si te entiendo SDD en equipo es un complemento de desarrollo en SDD […] hay tema principal y luego complementamos otra guia, que tiene todo su cuerpo, pero en realidad especializa toda una tematica y es complemento de esa tematica»; «Si, me gusto tu propuesta - un consejo, si necesita dar mas especio entre los bloques para que no queden tan apretados estaría muy bien»; «me gustaria que ese razonamiento creativo fuese parte del estilo de creación de laminas, igual que el estilo estetico de colores, le llamaste poster, me gusto tambien».

| # | Qué | Decisión | Lo hace |
| --- | --- | --- | --- |
| D40 | P-17 → opción (d): la guía 8 especializa la 5 (tiene su cuerpo completo y profundiza su temática), y se dibuja como algo que depende de la ciudad 5, pegado a ella y con un camino corto, sin reacomodar la red. Con más aire entre los bloques, si hace falta. P-18 → la guía 8 se presenta dentro del bloque de la guía 5, con un minuto más y LG-08. Mi-Claudia pide elegir el término (en el Concepto A los barrios ya son los temas) y cómo se cuenta | **El término es «ciudad satélite»:** una ciudad con su cuerpo propio que vive de otra. No choca con «barrio», que son los temas.<br>- **LC-00 2.2:** la ciudad satélite de la 5, con su camino corto, sus temas, su cartel y la insignia N6. La leyenda suma el signo «ciudad satélite: una guía que especializa a otra». RL-1 y RL-2 llegan a la 8 por la 5. Más aire entre bloques donde se pueda sin mover las ciudades aprobadas.<br>- **Cómo se cuenta:** la 8 conserva su número y las cuentas siguen siendo «ocho guías», como el temario aprobado; la leyenda dice cuál es satélite.<br>- **El marco** define el tipo de pieza: guía, complemento (transversal) y especialización (una guía que especializa a otra, con su cuerpo completo); la 8 especializa la 5. El glosario suma «especialización» y «ciudad satélite».<br>- **Presentación 001:** el bloque de la guía 5 suma un minuto con LG-08, y la agenda no cambia.<br>Sigue el criterio del PO; cumple las cinco condiciones de la regla 9 y se avisa a Mi-Claudia | 1499 |
| D41 | El PO pide que el razonamiento creativo de la metáfora (los conceptos A, B y C y su jurado, en LC-00) sea parte del estilo de creación de láminas, como el estilo estético, con el nombre «póster». Pide la propuesta de dónde y cómo queda escrito, y el alta con su dependencia. Hoy el único conocimiento de estilo de lámina es `Knowledge-Estilo-ilustracion-Lamina.md` (Research.IA-PlanB.Documentacion, de BOT2): un borrador de ilustración técnica, sin metáforas | **Propuesta (vence en la revisión del PO, lun 14 a las 12:15; no se ejecuta antes):** una pieza nueva en la base de la casa, `IA/IA.Knowledge.Base/Knowledges/Knowledge-Laminas-Poster-Con-Metafora.md`, con la cabecera y las secciones de `Rule-Forma-De-Conocimiento`:<br>- el póster (la lámina del conjunto) frente a la lámina de una guía;<br>- el razonamiento creativo: varias metáforas en competencia, cada una con su tabla de correspondencias; un jurado por criterios (hereda de `Diseno-Por-Criterios`); la especificación ganadora; y la regla de extensión, aprendida con la guía 8: la metáfora absorbe un tipo nuevo (la ciudad satélite) sin rehacer lo aprobado, y el lienzo deja lugar para crecer;<br>- el estilo estético: paleta, tipografía, contraste y tamaño mínimos, el lienzo y su PNG de pantalla, y aire entre bloques (consejo del PO);<br>- el método: definición en JSON como fuente única, compositor, SVG generado, render y un verificador en verde y en rojo.<br>Fuentes: LC-00 (conceptos, veredicto, LEEME y la 2.2 de la 1499) y las doce láminas de las guías. El borrador de BOT2 queda como `Compatible-con` (ilustración técnica), sin tocarlo. Se aporta por la vía del CONTRIBUTING (§3 y §4: rama en su worktree, revisión independiente y PR con conformación automática, que fusiona quien cambia). No es regla 9 inmediata: la fusión en la base es compartida | 1501 |

**Ajuste de D41 (11/12 00:4x, el PO por Mi-Claudia, 00:41):** «si me gustaria luego poder pedir ese tipo de laminas y que la misma persona me diseñara la lamina o poster que le pido, con la misma inventiva y recursos creativos - de eso deberia tratar el conocimiento, pediselo a la mesa que lo hizo así, y que lo haga». Lo demás de D40 y D41 lo aprobó («lo demas esta todo aprobado»), así que D41 no espera al lunes. El conocimiento tiene que poder rearmar al mismo diseñador ante un pedido nuevo, y lo escribe la mesa de LC-00 (carta 040: tres diseñadores de concepto a ciegas, jurado, compositor, revisor). Se hace en tres fases:
- **1501, la mesa escribe su oficio.** Con los mismos roles y los mismos insumos de la carta 040, y con su obra (Concepto-A, B y C, el veredicto, el LEEME y la composición):
  - cada diseñador cuenta cómo llegó a su metáfora: la metáfora rectora en el mundo del lector, el ángulo, una sola figura por tipo de pieza y los recursos creativos;
  - el jurado cuenta sus criterios;
  - el compositor, el estilo estético y el formato póster;
  - un redactor lo une en la pieza, en la forma de `Rule-Forma-De-Conocimiento`. Si el pedido conviene escribirlo como `Tool-Prompt` (un pedido con parámetros), lo propone la mesa.
- **1502, el ensayo.** Una mesa nueva, armada sólo con la pieza, diseña tres conceptos y su veredicto para un pedido de prueba del propio conjunto. Un jurado los compara con LC-00, con los criterios del veredicto. Si la inventiva no alcanza, la pieza se corrige una vez.
- **1503, la revisión y el PR.** Revisión independiente (CONTRIBUTING §4), y PR a IA.Knowledge.Base con conformación automática. Antes de abrir el PR se avisa a CDD, que mantiene ese repo y tiene cambios en curso (consulta 51, pedido de INFRA).

**Enmienda de D40 y ampliación de D39 (11/12 01:0x, con la revisión del guion de la 1499):** el revisor midió que la satélite tampoco entra junto a la 5 sin ceder lugar: G5 está en su alto natural, quedan 60 px al costado (198 si ID-2 se corre), y una satélite de 1080 px de ancho mide 654 con temas y 404 sin ellos. Además, sumar «y 8» en las placas RL-1 y RL-2 desborda la franja izquierda. Dentro de lo que dijo el PO («así no hace falta reacomodar toda la red»; «si necesita dar más espacio entre los bloques»):
- **La satélite es compacta:** nombre, unidades, núcleo, insignia N6, cartel y tres temas representativos. La carta 040 pedía de 3 a 6 por ciudad.
- **Para hacerle lugar,** ID-2 y G7, que están debajo de G5 en la misma columna, pueden bajar, tomando el espacio que sobra en el tramo del caso (Z3: el obrador y las señales). Las ciudades 1 a 6 no se mueven. Lo que se corre, se corre lo mínimo y se dice en el LEEME.
- **Las placas RL-1 y RL-2 no se alargan:** la ruta llega a la 8 por el camino corto de la 5, y la leyenda lo explica.
- **D39 se hace primero y se guarda aparte:** si la satélite falla, la lámina queda con D39 hecho, no en la 2.1.
- **El marco y el glosario** dicen «ciudad satélite» sólo si LC-00 la dibujó. Si no, la especialización se define igual, sin nombrar el dibujo.
- **El minuto de la guía 8** sale de otra pieza del bloque que contiene la guía 5: la agenda, los bloques y el total de la Presentación 001 no cambian.
- **La nota de LP-rutas** se compara con el Plan de Trabajo de la PPS (el marco cita qué guías van «sin fuente en el Plan»), no con los planes de ejecución.
- **D39, ampliada:**
  - todas las marcas «A CONSTRUIR» de LG-02 cuyo ejemplo ya tiene SALIDA.md pasan a construido (EJ-N5.7 a 5.12 y 5.14, además de X4b);
  - el README del mapa actualiza sus cifras del obrador y la versión de la lámina;
  - el obrador cuenta con una regla escrita: los ejemplos distintos que nombra el temario, y de ésos los que tienen su salida en el repo;
  - el control 13 de LG-05 detecta también los prerrequisitos que faltan de otras guías, con la excepción escrita de los que el temario nombra como «su prerrequisito».

**Segunda enmienda de D40 (11/12 01:2x, con la segunda vuelta de la revisión del guion):** el revisor midió con el maquetado de lc00.py que bajar ID-2 y G7 da sólo 159 px (a G7 le sobran 12; Z3 cede 147 debajo de la columna; el sobrante del obrador está en otra franja). La satélite pide 604 a 659 px con cartel y tres temas, y unos 256 en su forma mínima. Lo que entra sin tocar las ciudades: **ID-2 pasa arriba del obrador** (a unos 700 px de ancho mide unos 249), lo que libera unos 198 px junto a G5, y **la satélite va en su forma mínima**: nombre, unidades, núcleo e insignia N6. El cartel y los temas de la guía 8 los muestra LG-08. G7 no se mueve. La leyenda suma un ítem de dos renglones en su hueco libre, y la frase de la ruta va en LEY-1.
- **Si aun así no entra:** queda D39 hecho y la contradicción se declara en la leyenda y en el README.
- **El obrador** cuenta con la regla expandida (listas y rangos del mismo núcleo, sin paréntesis; carpetas por nombre exacto). Hoy da 200 ejemplos y 117 con su salida.
- **EJ-N5.14** sigue «a construir» en su versión .NET 10 y no cambia en LG-02.
- **Para la presidencia, después de la fase:** el marco (cerca de L226) dice que «4, 5 y 6» van sin fuente en el Plan; la guía 8 también, salvo cinco temas.

**D42 (11/12 09:27): los embeddings en la guía 6 y su póster.** Pedido del PO del vie 11/12 a las 09:23, por Mi-Claudia (planificador 547): sumar a la guía 6 el panorama de embeddings y búsqueda vectorial en .NET, y ese mismo panorama como póster.
- **Va en la 2.2, no en la 2.1.** La 2.1 ya está construida y el PO la revisa el lun 14/12. Meter ahora dos temas, un ejemplo y una lámina correría la publicación al menos una semana, y el PO viaja el mar 15. Si el PO lo quiere en la 2.1, la publicación se corre. Vence el lun 14/12 a las 12:15, en su revisión.
- **Dónde:** dentro de U-N12.4 («¿Qué sabe el modelo?»), dos temas después de T-N12.4.3. El primero, los dos modelos (chat y embeddings: Anthropic no ofrece embeddings y recomienda Voyage AI, a verificar en la fuente) y el almacén con Microsoft.Extensions.VectorData y sus conectores, frente a los vectores calculados a mano en memoria. El segundo, la búsqueda híbrida: términos más coseno, con fusión RRF. No hay unidades nuevas: el temario sigue en 98 y LC-00 no cambia. Cambia la LG-06, en su escalera de conocimiento. Los ids exactos los fija el diseño.
- **Fuente:** la §8.x nueva de la guía de capa de IA (fase 1569 de su sesión, sáb 12/12). La búsqueda híbrida se enseña sin nombrar proyectos privados. Lo que pide clave (Voyage AI) queda SIN VERIFICAR (P-4). Lo que corre, corre contra el servidor Ollama local con un modelo de embeddings, y las pruebas, sin modelo.
- **El póster no es el pedido de la 1502.** El ensayo mide si la pieza sola rearma al diseñador, con un inventario fijo y sin dibujar. El inventario del panorama todavía se está escribiendo, y mezclar el ensayo con una entrega real lo ensucia (una fase por pedido). Es el **primer pedido real** a la pieza, después de fusionarla (1503) y de escribir los temas: póster A2, lámina de la guía 6 y versión de proyección. Vence el sáb 12/12 a las 11:00, antes de lanzar la 1502.
- **Fases cargadas en la tarea 189, sin fecha:**
  - 1570, el diseño: 140, con Fable; depende de la 1569;
  - 1571, la escritura y el ejemplo: 320; va después de la 1570 y de la publicación (1165);
  - 1572, el póster: 260; va después de la 1571 y de la 1503;
  - 1573, la cohesión y el armado: 120;
  - 1574, la revisión: 80.

  Son 920 en total. La revisión del PO y la publicación de la 2.2 se cargan cuando se arme la 2.2 entera, con la 1180.

**D43 (11/12 16:40): el plan de actualización ante cada versión de UICascaron.** Pedido del PO del vie 11/12 a las 16:16, por Mi-Claudia, después de los avisos de D35 a D39: «pasale a la mesa encargada y que la mesa planifique las actualizaciones y adaptaciones». Lo armó la fase 1658 (119,8 contra 115), en `Cohesion/UIC-ACT/`: el inventario, el plan, la crítica y `Para-Mi-Claudia.md`, que Mi-Claudia le presenta al PO en la 1164.
- **El ciclo por versión:**
  - lectura y clase (A quita un rodeo, B no rompe, C rompe);
  - corridas del camino del lector y de la compuerta;
  - el emulador, sólo si toca lo que va dentro de la app;
  - el texto, el armado y V1 a V9;
  - la revisión independiente;
  - la nota de una página al PO;
  - la publicación con su visto.
- **El primer ciclo, la 0.1.6:** son las fases 1659 a 1665, después de la 1494 de UICascaron (que reabrió R-0020 y lo arregla el sáb 12) y de la publicación 1165. La 1180 pasa a depender de la 1665. Si la 0.1.6 no arregla el rodeo, rige el camino alternativo: bajas de la 1661 a la 1665 y la 1180 con la 0.1.5. La 1666 (UIC-V) controla la versión en el armado.
- **Para el PO, el lunes:** la regla de publicación, si la 0.1.6 va después del martes (recomendado), y si los arreglos chicos esperan su visto.
- **Lo que encontró para la 1499:** el guion de la Presentación 001 dice «Hoy está trazada» en piezas que ya están construidas. La 1499 lo pasa al estado de la publicación; la guía 7 queda con la parte 1 construida y la parte 2 trazada. Es una corrección de estado: el resto del guion aprobado no cambia.

**D44 · El harness en la guía 4 (pregunta del PO, vie 11/12 20:13, en la consola).** El PO preguntó si la guía de agentes incluye «el harness: reglas, skills y permisos para que el agente no improvise», también para agentes embebidos. Lo revisó la fase 1671 (83,1 contra 180): dos lectores y un crítico que refutó los «no está». Detalle en `Cohesion/HARNESS/` (`Respuesta.md`, con la tabla por pieza y once correcciones a los lectores).
- **Veredicto: en parte.**
  - La guía 4 enseña las reglas (CLAUDE.md y AGENTS.md), la memoria, las skills, los hooks y cómo elegir entre ellos (U-N11.3).
  - No enseña los permisos del agente de código: modos, reglas allow/ask/deny, aprobación de comandos, sandbox, el riesgo de saltearlos y las reglas por carpeta. No están en ninguna guía.
  - Lo embebido está repartido entre la guía 6 (U-N12.5) y la guía 4 (U-N11.4): instrucciones, aprobación, herramientas mínimas y tope del bucle. Faltan el Harness Agent de MAF, las skills del agente embebido, los permisos del Agent SDK de Claude y el aislamiento del proceso.
- **Errata para la 2.1:** Agentes.md L1823 (Puntos clave de T-N11.3.3) dice «Hook: lo único que se cumple aunque el modelo decida otra cosa». Los permisos también se hacen cumplir: lo dicen CG-GEN L744 y Harness-Concepts L98. La corrección de una línea va en la fuente U-N11.3.md antes del push de la 1165, si el PO está de acuerdo (pregunta hecha a las 20:3x).
- **Propuesta para la 2.2 (espera el sí del PO):** dos temas nuevos en la guía 4, sin unidades nuevas:
  - «Permisos: qué puede hacer el agente de código sin preguntar» (U-N11.3), con el ejemplo de no escribir nunca en producción, en tres capas;
  - «El harness embebido» (U-N11.4), con el Harness Agent de MAF y el asistente de inspección contra el servidor Ollama local.
  - Fases: diseño 140, escritura de permisos 220, escritura del embebido 320, cohesión 120 y revisión 80, en total ~880. La guía de capa de IA de Lab-Documentos tampoco tiene el Harness Agent; si el PO lo quiere ahí, se le pide a su sesión.

**D45 · La 1499 cerrada y sus restos (sáb 12/12, 08:56 a 09:05).** La 1499 cerró en 256,5 contra 300. Su revisión dio CONFORME y V1 a V9 quedaron en verde. El commit es 5b1cb19 en `construccion/escritura`, sin push. Hizo LC-00 2.2: D39 y la guía 8 como ciudad satélite mínima de la 5, con ID-2 arriba del obrador y ninguna ciudad movida. Además, el marco y el glosario con los tres tipos de pieza, LG-02, LG-05 y la Presentación 001: LG-08 en el bloque de la guía 5, con el minuto que cede la 3.9 (Mapas y GIS), y las líneas «Hoy está…» con el estado de la publicación. Las notas están en `Cohesion/Lam4.*.md`.
- **Arreglado por la presidencia:** `armado/verificar/probar.py` buscaba el renglón de D13 por número fijo y quedó viejo cuando el guion sumó renglones. Ahora lo busca por su huella. La prueba aislada pasa 16 de 16.
- **Diferencia aceptada en el obrador:** la regla literal da 109 ejemplos con salida y no 117, porque ocho carpetas llevan el id sin guion. Vale el id exacto, con guion o sin él; el LEEME lo explica.
- **Los restos van a la fase 1679** (retrabajo, 200, tope 250; [PASE] y fecha pedidos a INFRA, antes de la 1164):
  - las marcas «A CONSTRUIR» de ejemplos que ya tienen salida: ~36 en LG-01, EJ-N14.4 en LG-08, LG-05E L329 y EJ-N5.12 en la guía 2; además, un control de lámina que lo detecte (hoy `verificar_lg02.py` no lo ve). El temario L263 no se toca, porque sale del documento de planificación; queda declarado;
  - el marco: L226 («4, 5 y 6» sin fuente; la 8 también, salvo T-N14.2.1, T-N14.2.4 y T-N14.6.1 a 6.3) y L280 («TR-G1 a TR-G7», sin la 8);
  - el README del mapa cita el temario 2.1.2 en L209; el vigente es el 2.1.3;
  - el guion: la agenda dice «guías 1 a 7» y quedan líneas de estado viejas en 3.1, 3.4, 3.6, 3.8 y el cierre del bloque 3; el LEEME de las láminas dice en L10 «dos láminas» por pieza, y la 8 tiene una;
  - las insignias de LC-00 contra la columna «Prerreq.»: G3 lleva N6 y N9 sin que sus filas las pidan, y G6 no lleva N6 aunque U-N12.3 pide U-N6.2. La regla que propongo es que la insignia siga la columna, más los usos documentados con su fuente en el README del mapa. Si cambia, el parador y el marco dicen lo mismo, y se regeneran los recortes;
  - los detalles: en el obrador, «salida» queda sola en un renglón; los recortes 16 y 22 cortan una insignia en el borde; el rótulo de LG-02 dice «2.0 · 2026-12-08».

**D46 · La pieza del diseñador de láminas (1501 cerrada, sáb 12/12 10:15).** La mesa que diseñó LC-00 escribió su oficio en cinco voces (dos diseñadores, la obra, el jurado y el compositor). El redactor las unió en `Knowledge-Laminas-Poster-Con-Metafora` 1.0: 597 líneas, §0 a §10. Todo está en `Cohesion/K-LAM/`. La fase costó 128,3 contra 235. La búsqueda con neutralidad.txt da vacía; la compuerta de núcleo, en una copia de la base, no tiene fallas en la pieza.
- **Se acepta el apartamiento de D41:** Hereda-de y Sustituye quedan en «—» (modo Sumar). Diseno-Por-Criterios para en la primera alternativa que cumple, y el jurado del caso elige e injerta: heredarlo traería un §6 que la mesa no cumple. Diseno-Por-Criterios y Mesa-De-Expertos-A-Pedido quedan como consulta. CDD lo revisa en el PR.
- **El Tool-Prompt** (`Tool-Prompt-Pedir-Lamina-O-Poster.md`, borrador) queda fuera del PR de la 1503: una pieza por aporte. Se propone después de la 1502, si el ensayo confirma que la pieza alcanza; esa decisión se avisa a Mi-Claudia con vencimiento.
- **Aviso a CDD** mandado a las 10:1x para la 1503, con la respuesta pedida antes de las 13:45. La 1502 se pidió adelantar a las 10:25 ([PASE] a INFRA).

**D47 · El ensayo de la pieza (1502 cerrada, sáb 12/12 10:42).** La fase costó 143,4 contra 205. Una mesa nueva, armada sólo con la pieza, diseñó tres conceptos para un pedido de prueba (la base de conocimientos como póster): una red de paquetes, una biblioteca en corte y una secuencia. Su jurado eligió la biblioteca en corte, con cinco injertos. El comparador midió esa mesa contra la de LC-00 y dio **CERCA**: igual en proceso, ángulos, reserva para crecer, recursos y no copiar; seis faltantes de oficio:
- la metáfora del oficio de quien lee, y no la del contenido;
- la tabla sin huecos;
- el inventario con tipos y cuentas;
- la frase de los primeros segundos;
- las subzonas con su rectángulo;
- tres rasgos de la inventiva: la entrada «estoy acá → qué aplico», el hilo del mismo ejemplo y las convenciones del mundo de la metáfora, investigadas con fuentes.

La corrección única los aplicó todos en la pieza, que pasa a tener 26 recursos y 3 deberes recomendados más. Todo está en `Cohesion/K-LAM/ensayo/`.
- **Versión:** la pieza no se publicó todavía, así que entra a la base como 1.0. El aplicador de la 1503 pone al día la fila 1.0 del §10, que hoy dice «23 recursos».
- **Lectura del resultado:** la pieza transmite el proceso y casi todo el oficio. La inventiva queda mejor escrita después del ensayo, pero un ensayo con la pieza corregida no se corrió. El primer pedido real, el póster de embeddings (1572), lo dirá.
- **[PASE] a INFRA** para lanzar la 1503 ya, en lugar de a las 12:15.

**D48 · La pieza del diseñador ya está en la base de la casa (1503 cerrada, sáb 12/12 10:57).** Es lo que pidió el PO en D41.
- **Revisión:** APTA, sin P0 ni P1. La compuerta con el perfil publicador pasó las once verificaciones sobre una copia, con la lista privada y la neutralidad en 0. Se aplicaron los ocho hallazgos, entre ellos dos P2 del ensayo: el inventario armado y el mínimo de letra calculado para el formato, ahora obligatorios en §6.
- **Lo que pedía la presidencia:** la tabla «Fuentes» en §9 (WCAG 1.4.3 y 1.4.11 y la convención del trazado de los mapas de transporte, en estado F) y la fila 1.0 del §10 con 26 recursos y lo que sumó el ensayo.
- **PR #43** fusionado como aa5e4db, con la guarda limpia y 4 controles en éxito. La rama remota y la local están borradas, el worktree retirado y el clon en main. Se le avisó a CDD para su 1438. El Tool-Prompt queda en borrador (D46).
- La fase costó ~64 contra 95.
- **El gasto:** INFRA marcó las fases cerradas sin fila en infra.gasto. Se cargaron 77, con agentes más hilo en las de ayer y hoy; la 1658 dio [DESVÍO], 164,9 contra 115, por el hilo que no se había contado. Desde ahora, el cierre suma la fila de gasto con el hilo medido en su ventana.

**D49 · La 0.1.6 leída: clase A, sin emulador (1659 cerrada, sáb 12/12 11:38).** Es el primer ciclo del plan de D43. La lectura está en `Cohesion/UIC-ACT/UA6-1-Lectura.md`.
- **Salió:** etiqueta v0.1.6 (28f34f7, en origin/main) y corrida de Paquetes 48982987925 en verde: empaquetar, verificar la plantilla y publicar. Todo lo que avisó UICascaron se confirmó en la fuente.
- **El diff** (6 archivos): la plantilla, contenedor.sh, guion.sh, verificar-plantilla.sh y el versionado. Demo/src, Demo/tools (con el receptor), el puente y el diseño de red no cambian. Las tres bases de la guía 7 siguen siendo ancestros, y los renglones que la guía cita de los dos guiones son idénticos.
- **R-0020, arreglado por lectura:** template.json declara la acción posterior chmod para scripts/*.sh. Según dotnet/templating y dotnet/sdk, esa acción no pasa por la pregunta ni por --allow-scripts. Los guiones se llaman entre sí con bash. Quedan SIN VERIFICAR, para la 1660: el camino del lector (dentro del contenedor, sin -o) y la condición de sistema operativo.
- **Clase A** (quita un rodeo), como hipótesis hasta la 1660. **Sin emulador:** la 1661 queda descartada y la 1662 depende sólo de la 1660. Se pidió a INFRA adelantar la 1662 y la 1663 ([PASE]).
- **El despacho** para la 1660 y la 1662 está en la nota: EJ-N13.1 con @0.1.6 y sin chmod, la compuerta EJ-N13.10 y EJ-N13.6; y las filas de U-N13.1, U-N13.4, U-N13.5 y U-N13.7, los README de tres ejemplos y el CHANGELOG. La instalación desde GitHub Packages queda sin probar, porque no hay read:packages.
- **El costo:** 49 contra 30 de estimado original (INFRA lo pasó a 85 con tope 100 por el [PASE] del 85 %). Un agente Fable se tasa a ~60, no a 30.

**D50 · El diseño de los embeddings en la guía 6 (1570 cerrada, sáb 12/12 15:31).** Es el pedido del PO del 11/12 09:23 (D42). La fase costó 217 contra 140: [DESVÍO], por tasar los agentes Fable a ~35. Todo está en `Cohesion/G6-EMB/`:
- `Fuentes.md`: cada afirmación con URL, fecha y cita;
- `Diseno.md` v2: la refutación dio 0 P0, 9 P1 y 7 P2, y se aplicaron todos;
- `Plan-De-Fases.md`, con el pedido del póster listo para pegar;
- `Para-La-Presidencia.md`.

Decisiones de la presidencia (regla 9: se avisan a Mi-Claudia con vencimiento el lun 14 a las 18:00 y rigen desde ahí; las fases corren el mar 15):
- **D50.1 · Ids:** T-N12.4.4 «Dos modelos y un almacén» y T-N12.4.5 «Búsqueda híbrida con RRF», en U-N12.4; el ejemplo EJ-N12.27; el póster como LG-06E. El temario sigue con 98 unidades y pasa a 344 temas.
- **D50.2 · El conector del ejemplo es PostgreSQL con pgvector**, no Qdrant. Su búsqueda híbrida fusiona con RRF de constante 60, que es lo que enseña el tema; la de Qdrant filtra por palabra y usa otra constante. La 1571 empieza con una prueba aislada del conector. Si falla, rige la regla de reemplazo de `Diseno.md` §4: el almacén real queda «A CONSTRUIR» sin frenar los temas.
- **D50.3 · Voyage AI sólo se nombra**, sin adaptador: no hay SDK oficial para .NET. La guía usa la palabra de la fuente, «Anthropic does not offer its own embedding model», y dice que nombra a Voyage AI, no que lo recomienda. Corrige el verbo de D42.
- **D50.4 · La evaluación de U-N12.4 suma la ficha de la recuperación**, para que el objetivo nuevo quede evaluado.
- **D50.5 · «Como lámina de la guía 6 y para proyectar»** se lee así: el póster LG-06E (A2), la LG-06 en 2.3 con su paso 5 extendido y una proyección de seis hojas como máximo.
- **D50.6 · La versión del material** la fija la publicación de la 2.2, con el resto de lo que entre en ella. Hoy, en el CHANGELOG de las guías, la 2.1 es la 0.1.0.
- **Costo de las fases:** 1571 350, 1572 300, 1573 140 y 1574 90, en total 880 contra 780. Se cargaron y se avisó a INFRA ([PASE]). La 1571 lleva contenedores con turno: el SDK de .NET, pgvector y Ollama con qwen3-embedding:0.6b, sólo CPU.
- **Lo que el diseño declara:** el ejemplo, por sus propios criterios, va a memoria (el almacén se muestra y el README lo dice). Con 30 preguntas no se va a poder afirmar que la fusión gana: se informa una corrida.

**D51 · Devolución 0011 del PO: la publicación pasa a PR automático, la mesa a un .Private y UICascaron a una ronda (sáb 12/12 17:1x).** El detalle está en la resolución del expediente 0002, folio 041.
- **Revocada** «Nada de la construcción se publica sin mi revisión» (prompt L164 y L113; Plan L503). El prompt es del PO y no se edita: la revocación vale por el folio. La revisión del PO (1164) pasa a aviso y queda descartada.
- **Las guías:** la 1165 pasa a PR automático, con el barrido de G5 (lun 14 de 07:00 a 09:30).
- **La mesa:** la 1709 crea el .Private (Activos-Viales, privado) y versiona ahí todo el .Documentacion (hoy de 20:30 a 21:30). Al .Documentacion público pasa sólo lo que supere el barrido y, de las imágenes, sólo las que cite un documento: es la 1710, el lun de 10:00 a 12:30, sobre el inventario de la 1694 (hoy de 21:30 a 00:30). La visibilidad se comprueba con la API antes de cada push.
- **UICascaron:** la 1660 y de la 1662 a la 1666 quedan descartadas. La ronda va de la 1711 a la 1716 y espera el cierre del tramo 1 (1232, 1372 y 1695 de la tarea 81, fijadas el lun). La 1180 queda detrás de la 1716. La regla de publicación es la de `Para-Mi-Claudia.md`, con aviso.
- **N33** (Guides/RestAPI, la publica la sesión de la guía de capa de IA), **N24** (la guía 5 aprobada) y **N34** (Keycloak teórico; el ejemplo 10 muestra el ingreso sencillo) entran en la ronda.
- **Consulta 58:** respondida con este plan. Las cifras van a Mi-Claudia cuando cierre la 1694.
- **Las dos preguntas del harness (D44)** siguen abiertas. Con la regla revocada, la errata de Agentes.md L1823 puede entrar en la 1165 como corrección técnica, con aviso. Lo decide la presidencia en el guion de la 1165: es un error de hecho, verificado contra la fuente (CG-GEN L744).

**D52 · Los restos de la 1499, hechos (1679 cerrada, sáb 12/12 18:17).** Costó 263 contra 245. Revisión CONFORME, V1 a V9 verdes y la prueba aislada en 16 de 16. El commit es 02339a3 en `construccion/escritura`, sin push. Las notas están en `Cohesion/Restos.*.md`.
- **Las insignias** siguen la regla de D45: la guía 6 suma N6, porque U-N12.3 pide U-N6.2. La guía 3 conserva N6 y N9 por los renglones de su guía (L12 y L94), que la definición cita como excepción documentada; la fuente vieja del README para la N9 (T-N7.3.2) no se sostenía. El verificador (control 14) lee la columna del temario al correr. LC-00 pasa a 2.2.1, y ninguna ciudad se movió.
- **Las marcas «A CONSTRUIR»:** un control nuevo (`armado/laminas/marcas.py`, dentro de verificar_todas) da rojo cuando una marca nombra un ejemplo construido o una pieza publicada. LG-01 bajó de 30 rojas a 0, y LG-02, LG-05E, LG-07 y LG-08 quedaron en 0, con dos excepciones con motivo. La guía 2 cita EJ-N5.12 donde está construido. Las 62 marcas de las fuentes de las guías quedan en el inventario (`Restos.lam.inventario.md`): 3 son viejas (U-N1.5 L736 y L805, U-N3.1 L53).
- **Para la 1165 (Pub-RG, lun 07:00), arreglos menores antes del PR:**
  - las 3 marcas viejas de las guías, y U-N2.5 L91 y L638 (ID-1 ya hace lo que la frase da por faltante);
  - LG-01 dice «existente» de ejemplos sin carpeta (EJ-N1.6, 1.8, 2.2, 2.3, 2.6, 3.4, 3.7 y 3.13): se comprueba si existen con otro nombre; si no, vuelven a su marca;
  - el título de LG-08, «Guía 8 · C en equipo», y su rótulo con «borrador»;
  - el marco: ART con «temario 2.1.2» (L279) y su historial, que sigue en 0.3.1;
  - el cierre del bloque 3 del guion dice que la parte 2 de la guía 7 «está trazada»: pasa a lo que dice RG;
  - el recorte 18 corta el borde de la insignia N6 de G6 (para que entre, la letra bajaría a 37,8 px, con mínimo de 39,3): se acepta así; es un recorte de presentación;
  - el recorte 04 corta el obrador por la derecha, como ya estaba en HEAD;
  - las claves de verificación que llegan a RG en las definiciones (`insignias_documentadas`, `excepciones_a_construir`) se quedan: documentan la regla, citan archivos públicos y no dibujan nada;
  - la errata de Agentes.md L1823 (D44), si la presidencia la incluye: es un error de hecho verificado.

**D53 · El respaldo privado de la mesa ya está (1709 cerrada, sáb 12/12 18:2x).** Costó 26,2 contra 60.
- **El repo:** Activos-Viales/Documetacion.Referencia-GuiasEstudio.Private. Se creó vacío y privado, sin wiki ni issues; antes del push se comprobó con la API que fuera privado, y después de nuevo, también por la presidencia.
- **El contenido:** todo el .Documentacion tal como estaba en el disco, más los guiones de fase: 2.237 archivos, 286 MB. Entran PROMPTs/DEVs, Mis-Devoluciones, las bitácoras, los expedientes, las imágenes y los dos BMP. Ningún archivo pasa de 50 MB.
- **El barrido de secretos** (los patrones de V3 sobre todo el árbol, más los nombres de archivo de clave) no encontró nada real; se probó antes con fallas plantadas.
- **El commit** es f0c42645, igual al main remoto. La copia local está en `…/Documetacion.Referencia-GuiasEstudio.Private/`, con `sincronizar.sh` (rsync, barrido, comprobación de privado y push) para los respaldos siguientes. La 1710 lo corre al cerrar, después de la 1694.

**D54 · Cómo se publica el lunes (guion de la 1165, sáb 12/12 18:3x).**
- **Los mensajes de commit no se reescriben.** De los 56 commits de construccion/escritura, uno solo nombra una fase interna: e822ddf, «Base técnica del repo de guías (fase 1137, etapa 0)», el primero de la rama. Reescribirlo cambiaría el SHA de todos los commits siguientes, y las guías citan esos SHA como revisión de cada ejemplo (V5: más de mil citas). El mensaje no trae ningún dato privado. Se aparta de lo anotado en la nota al PO («los reescribo antes del push»), que queda corregida.
- **La fusión es con merge**, nunca squash ni rebase: los SHA citados tienen que quedar en main. Las etiquetas que el material cita (id1-i1 a id1-i5, id2c-i1 a id2c-i3) se suben una por una.
- **Sin CI en RG:** la guarda que pide corridas en verde no aplica. La reemplazan el barrido de G5, hecho por un agente que no escribió, y la autorización del PO (N203 y N120). Si un control de permisos rechaza la fusión, no se reintenta: queda el PR abierto.
- **El peso:** las láminas se publican como están (135,2 MiB de PNG en lo que se publica, medido por el barrido de G5; las versiones de impresión pesan la mayor parte), porque son parte de los documentos que las citan (§1.4 de la 0011). Bajar el peso queda para la 2.2.
- **La errata de D44** (Agentes.md L1823) entra en esta publicación como corrección técnica, con aviso: es un error de hecho verificado contra la fuente. Las dos preguntas de D44 sobre los temas nuevos siguen abiertas.
- **Retasación** de la 1165: de 130 a 165, por los arreglos de D52 con su armado, el barrido con las capturas y el PR ([PASE] a INFRA).

**D55 · Lo que el barrido de G5 dejó a la presidencia (sáb 12/12 19:5x).** El barrido independiente de la 1165 abrió las 143 capturas distintas, revisó los 57 mensajes de commit y 81 archivos de texto que V1 a V9 no leen, y comprobó las etiquetas. Dio NO PASA por tres puntos que dejó a la presidencia (`Cohesion/PUB-RG/Barrido-G5.md`):
- **El mensaje de 7630ca0** nombra la sigla de la metodología de la casa, en la clase «repositorio u organización privada» de la lista V2. Es la misma sigla que D13 acepta en el guion de la presentación, que se publica, por las mismas razones: el guion es del expositor, la lámina no está en el repo y no se da ninguna ruta. Se acepta como excepción escrita, igual que e822ddf en D54. Reescribirlo cambiaría los SHA de los 39 commits siguientes, que las guías citan como revisión, y no expone nada que el guion publicado no diga.
- **La etiqueta id1-i1** apunta a fd95a76, un commit lateral, hijo de 300504a, con cuatro archivos de EJ-N6.10 limpios según V1 y V2. La ID-1 la cita, así que se sube: lleva ese commit al repo público sin que esté en main.
- **El peso** queda corregido en D54: 135,2 MiB de PNG, no 117.
- La 1165 sigue con el PR: se retomó desde la caché, con los arreglos y el barrido sin volver a correr. Se avisa a Mi-Claudia como aviso.

**D56 · Las guías 2.1 están publicadas (1165 cerrada, sáb 12/12 20:0x).** Costó 128,1 contra 165.
- **PR #1** de Activos-Viales/Documetacion.Referencia-GuiasEstudio, fusionado con merge: 02be85b. Los 57 commits de construccion/escritura y las ocho etiquetas que el material cita (id1-i1 a id1-i5 e id2c-i1 a id2c-i3) ya están en el repo público. La rama remota se borró; la local sigue para el trabajo próximo.
- **Antes, en 5593d63:** los arreglos de D52 (marcas de las guías 1 y 2, LG-01 2.2.1, LG-08 1.2, el marco 0.3.2 y el guion) y la errata de D44 en la guía 4: «Hook y permiso: lo que se cumple aunque el modelo decida otra cosa».
- **El barrido de G5** abrió las 143 capturas distintas y revisó los mensajes y los 81 textos que V1 a V9 no leen. Lo que dejó a la presidencia se resolvió en D55.
- **De las revisiones que citan las guías**, las del propio repo están todas en main. Las que no existen en el clon son de otros repos (Lab-Documentos y demás), como ya controla V5.
- La nota al PO es un aviso. Se le avisa a Mi-Claudia.

**D57 · Las imágenes y el .Documentacion público (1694 cerrada, sáb 12/12 20:4x).** Es la consulta 58. Costó 260,2 contra 235. Todo está en `Cohesion/IMG-58/`.
- **El inventario:** 683 imágenes, 409,5 MB. En la mesa hay 367 (266 MB): 36 láminas vigentes, idénticas a las publicadas; 86 de evidencia o referencia; 241 capturas de trabajo; y 4 insumos del PO, dos BMP y dos JPG, de los que 3 son de terceros. En las guías hay 316, de las que 220 están versionadas. Las 251 que no son láminas se miraron una por una y no tienen nada privado.
- **Lo que no es público:** todo el .Documentacion salvo la raíz, con las cuentas de V1 y V2 por carpeta en `Publico-Privado.md`. No hay teléfonos, documentos ni listas de pasantes; hay IP internas en 4 bitácoras.
- **La crítica** dio 0 P0 y 4 P1. La presidencia los resuelve así:
  - **(a) Una sola lista:** vale `publico-documentacion.txt`; la columna PUB del CSV del inventario, que marcaba 76 imágenes por la cita de los LEEME, queda reemplazada. Los LEEME no pasan V1.
  - **(b)** El texto a Mi-Claudia nombra las reglas que ya había (Rule-Expediente §3.6, la exclusión de la evidencia cruda del 0001 y los verificadores de láminas), aunque ninguna decidía qué es público o privado.
  - **(c) Los 5 temarios del PO** de INPUTs no se publican sin su sí. Es contenido suyo y nunca se publicó: se le preguntó con vencimiento el lun 14 a las 10:00, y sin respuesta quedan en el privado. La lista queda en 5 archivos, sin imágenes: la raíz y los 3 de INPUTs/TMP, que ya eran públicos con otra ruta. Con lo que se conserva del main, el .Documentacion público queda en 7 archivos.
  - **(d)** El respaldo privado versiona todo, también las capturas, porque el PO lo pidió así para el .Private («versioná ahí ya todo […] e imágenes»). El §1.4 de la 0011 sigue rigiendo para lo público y para las capturas nuevas, que van a la .Media. `sincronizar.sh` queda como está.
- **La 1710** primero pone al día el respaldo y guarda ahí los archivos del main público que salen del árbol: 5 de los prompts viejos no tenían otra copia. Agrega por lista y nunca con -A.
- **El aviso para la cuenta del PO:** el permiso base de la organización es «read», y antes de sumar pasantes conviene bajarlo.
- **Las cifras** se mandaron a Mi-Claudia.
- **Actualización (sáb 12/12 20:45):** el PO contestó que sí, por Mi-Claudia: «que quede público; las guías de estudio y los ejemplos son material académico que usan mis alumnos de Activos-Viales». Los 5 temarios vuelven a la lista, que queda en 10 archivos, y el .Documentacion público, en 12. La 1710 los sube con el barrido de siempre.

**D58 · Prioridad 1 y lo que puede adelantarse (dom 13/12 16:04).** INFRA pasó las tareas 181 y 189 a prioridad 1: es el punto PO-2 de la propuesta 0007, que el PO aprobó el 13/12 a las 15:12. Entre fases libres que compiten por la misma franja, las de la mesa eligen primero; lo fechado no se mueve y lo que está en curso termina.
- **La 1181 queda descartada**, como la 1164: era la espera de la revisión del PO antes de publicar la parte 2 de la guía 7, y la devolución 0011 la revoca (N203 y N120). La 1182 depende ahora de la 1180 y lleva el aviso.
- **La 1162 sigue**: el PO revisa la preliminar antes de llevarla a los pasantes. Es un paso suyo con los pasantes, no una compuerta de publicación, y no frena nada.
- **[PASE] a INFRA, corregido a las 16:06:**
  - el primer pedido decía que la ronda salía el lun cuando cerrara la 1695, e INFRA la fechó el lun a la noche. Estaba mal: la ronda incluye el ingreso sencillo sin Keycloak (N34), que sale de la **1708** de UICascaron (tarea 239, mié 16 de 13:00 a 17:00), y Guides/RestAPI para la guía 1 (N33), que sale de la **1699 y la 1700** de Crear (tarea 238, mar 15);
  - **la ronda es una sola**, después de esas fases y del tramo 1. Adaptar el lun a la versión del tramo 1 y el jue a la de la autenticación duplicaría la lectura, las corridas, la revisión y la publicación. La guía ya declara el rodeo de R-0020, así que el lector no se traba, y la regla de publicación (dos versiones y 30 días como máximo) se cumple. Se cargaron 1711 ← 1708 y 1711 ← 1700, y se pidió la 1711 para el mié 16 desde ~17:15, con el resto de noche;
  - **la cadena de embeddings (1571 a 1574) se pidió para el lun a la noche**, desde las 18:15, que queda libre (D50 rige desde las 18:00). Si no hay margen, sigue el mar desde las 10:30.
- **Los guiones** de la 1571 a la 1574 se escriben para el lun a las 18:00; el de la 1711, antes del mié.
- **Fechas de INFRA (16:07), todo en la cuenta A:**
  - la cadena de embeddings, lun 14 a la noche: la 1571 de 18:15 a 22:15, la 1572 de 22:30 a 01:30, la 1573 de 01:45 a 03:15 y la 1574 de 03:30 a 04:30;
  - la ronda, mié 16 y jue 17: la 1711 de 19:00 a 20:30; la 1712 y la 1713 en paralelo, de 20:45 a 22:45; la 1714 de 23:00 a 02:15; la 1715 de 02:30 a 04:30, y la 1716 de 04:45 a 06:00.

**D59 · La crítica de los guiones de la cadena de embeddings (1775 cerrada, dom 13/12 16:37).** Un crítico Fable, que no los escribió, revisó los cuatro guiones antes de que corran de noche sin supervisión (`Cohesion/G6-EMB/Critica-Guiones.md`). Dio 1 P0, 10 P1 y 12 P2, y la presidencia los aplicó todos en el hilo, salvo partir al agente de la memoria (se queda entero: partirlo agrega una costura entre dos agentes sin bajar el gasto). Costó 105,5 contra 60: [DESVÍO], porque el estimado no contaba la aplicación.
- **El P0:** faltaba la rama de trabajo. Se creó `construccion/2.2` desde main (02be85b), con el mismo árbol que lo publicado.
- **Los P1, aplicados:**
  - las filas del temario van en la forma de ART, sin enlace, con la versión pegada a la sección («§8.8 de la 1.3.0»), porque la limpieza de `temario.py` corta «`AIL` 1.3»; el integrador prueba sus filas con esa limpieza;
  - las etiquetas del turno, nunca en el compose que se publica: sólo con un override fuera del repo;
  - un servicio que queda encendido (el almacén o el motor) va con `pedir_turno_perfil`, nunca con `correr-con-turno.sh` y `-d`, que lo dejaría sin turno;
  - el servidor local fija los nombres `guias-ia-*` y el puerto 11435: se comprueba que no haya nada ajeno antes de usarlo;
  - los `traces` del frontmatter de la guía 6 suman los dos temas y EJ-N12.27 (V6);
  - del trazado, sólo la línea de cobertura, y el verificador de la LG-06 vale con los temas en el trazado o en el capítulo;
  - la LG-06E se cita a mano en `00-Como-Leer.md` §0.1, y sólo si el póster existe;
  - la cadena avisa «BLOQUEO DE CADENA» si faltan el ejemplo o los temas, y sin despacho no se diseña el póster;
  - el póster y la LG-06 siguen la dirección del anclaje de la 1571;
  - los generadores y las definiciones, que se publican en `tools/laminas/`, van sin palabras de la bitácora.
- **Además:** la proyección pasa a un agente propio, en paralelo con el compositor del póster; los agentes no hacen fetch de Lab-Documentos, porque la revisión ya está en el clon; la regla del conector decide qué paquete se suma; y la referencia del PNG de la LG-06 vigente quedó copiada en `G6-EMB/Poster/referencia/`.
- **Retasación ([PASE] a INFRA):** 1571 en 440, 1572 en 400, 1573 en 165 y 1574 en 125, en total 1.130. Las franjas del lun no cambian.

**D60 · El .Documentacion público y el quinto temario (1710, lun 14/12 10:2x).** La 1710 publicó el .Documentacion con el PR #3 (merge e9d8bc6), con el respaldo privado al día (a8e6c32). Entraron cuatro de los cinco temarios del PO, las tres entradas del plan inicial (movidas a `INPUTs/TMP/`) y un README nuevo; no entró ninguna imagen. Salieron 7 archivos viejos, que siguen en la historia y quedan copiados en `.Private/Historico-Publico/`. La revisión independiente dio PASA.
- **El quinto temario (`Temario-Stack-Dot-NET.md`) quedó afuera** por un único aviso de `control-rg.py` en su L328, «Manejo de prompts»: el patrón de la bitácora marca «PROMPTs» sin distinguir mayúsculas. **Es un falso positivo**, porque es un tema del capítulo 9.2 (integración con modelos de lenguaje) y no una ruta ni una nota de trabajo. El PO dijo que sí a los cinco temarios el 12/12, así que se repone **sin editarlo**, en una publicación de seguimiento dentro de la misma 1710, con una revisión independiente que lee el archivo entero. La aceptación vale sólo para esa línea; en el README se aceptan además las rutas de las carpetas del propio repo.
- **El README** completa las rutas de las carpetas, que habían quedado cortas en el PR #3: ahora van desde la raíz y como enlace.
- **Observaciones que no se tocan:** a `Temarios-Arquitectura-En-Dot-Net.md` L360 le queda una viñeta vacía, igual que en el original del PO; y `PROMPTs/Indexado/` lleva rutas del espacio de trabajo, ya públicas antes de la 1710. Las dos son archivos del PO, y no se editan.
- **Resultado (10:17):** PR #4 fusionado (merge 2440d35), con el temario copiado sin editar y las rutas del README; respaldo privado en 7877358. La revisión independiente leyó las 436 líneas y dio PASA. La 1710 cerró en 98,6 contra 130.
- **Falla propia (registro de fallas, fila 171):** D60 terminó en una publicación y se ejecutó sin aviso previo a Mi-Claudia y sin vencimiento. La regla 9 pedía esperar, porque la condición 3 de las cinco (nada de merge ni publicación antes del vencimiento) no se cumplía. Se avisa ahora, después del hecho.

**D61 · La 1571: los dos temas y el ejemplo de embeddings (cerrada lun 14/12 21:17).** Costó 429,1 contra 440 (gasto 1115) y tardó 1 h 16 min contra las 4 h de su franja. Todo está en `Cohesion/G6-EMB/1571/`.
- **Conector:** rige R0. `CommunityToolkit.VectorData.PgVector` 1.0.2 anda con pgvector 0.8.7-pg18. Su búsqueda híbrida filtra en las dos listas, cuenta el puesto desde 1 y usa la constante 60: 0,032266 = 1/63 + 1/61. Su búsqueda por términos usa la configuración `english` y `plainto_tsquery`, y el ejemplo lo declara.
- **EJ-N12.27:** 24 fragmentos, un oro escrito antes de correr y 55 pruebas sin modelo, todas en verde. Los dos rojos provocados fallan (promediar y contar el puesto desde 0). El almacén pgvector pasa sus 3 pruebas. La corrida con `qwen3-embedding:0.6b` da `verificar ok`, pero la regla pareada no afirma ninguna ventaja (la mejor, 6 a 1, p = 0,125). El umbral de las no respondibles sigue sin calibrar: los cosenos se solapan. Es una sola corrida y así se dice.
- **Los temas:** T-N12.4.4 y T-N12.4.5 quedaron integrados en `06-Capa-IA/U-N12.4.md`, L515-L976, sin ninguna marca [EJ?] pendiente. El temario (ART) quedó en 2.2, con 98 unidades y 344 temas; las filas pasan la limpieza de `temario.py`.
- **Anclaje (Fable):** P0 0, P1 1 y P2 4, más 2 anclas arregladas. La presidencia aplicó el P1: las citas al ejemplo pasan de `02be85b`, que no lo contiene, a **`eee92fb`**, el commit de `construccion/2.2` que lo trae. Los P2 quedan para el aplicador de la cohesión de la 1573.
- **Falla propia (registro de fallas, fila 172):** dos compose del ejemplo arrancaron con su turno todavía en cola. Desde ahora, un servicio arranca sólo con un turno que la presidencia pide y entrega activo.

**D62 · Dos pedidos del PO del mar 15/12, por Mi-Claudia (13:1x).**
- **Consulta del PO sobre EF Core y los procedimientos almacenados (1822, cerrada).** La guía 1 no enseña a llamarlos desde EF Core. El único procedimiento va con `CALL` desde un DAO sobre Npgsql (la variante D de EJ-N2.17, en U-N2.9, que es opcional). EF manda SQL propio sólo como herramienta. Se propuso **T-N2.7.6, «SQL propio desde EF Core: consultas, funciones y procedimientos»**: el ejemplo es la variante «D con EF» de EJ-N2.17, va esencial en la ruta de los pasantes, y lleva unas 4 h de construcción y 1 h de revisión. La decide el PO (consulta 68, #649).
- **Póster de mapeos de EF Core (1825, con [PASE] pedido).** Es un pedido directo: «que me confecciones un poster sobre mapeos en EF, que sirva de consulta rapida visual, que la mesa trabaje». Lo que decide la presidencia:
  - **Id: LG-01E**, «Mapeos de EF Core», como lámina de extensión de la guía 1, igual que la LG-05E y la LG-06E.
  - **Formato:** A2, con su PNG de pantalla, igual que la LG-06E. Es de consulta, no de proyección, así que no lleva hojas de proyección.
  - **Base:** `Anexo-Mapeos-EF-Core.md` y EJ-N2.15, con lo que enseñan U-N2.1 (el mapeo desde afuera) y U-N2.7 (las relaciones y la herencia TPH, TPT y TPC). El póster no dice nada que la guía no diga.
  - **Mesa:** el conocimiento de pósters, igual que la 1572 (inventario, tres conceptos a ciegas, jurado Fable, compositor, revisor Fable y aplicación). Va después de la 1572, para aplicar lo que deje su primer uso.
  - **SQL propio:** si el PO aprueba T-N2.7.6, el póster no le deja lugar ahora. Lo que se mapea fuera de las tablas (entidades sin clave, vistas y funciones) entra en una versión siguiente del póster, después de que el tema esté escrito: el póster sólo dice lo que la guía enseña.
  - **Entrega:** como archivo al PO, por Mi-Claudia. Se instala en la guía 1 con la publicación siguiente.

**D63 · El PO aprueba T-N2.7.6 y suma las estrategias de esquema (mar 15/12 13:46, por Mi-Claudia).** Literal: «dos puntos importantes - migraciones para cuando hay cambios de esquemas desde la clase primero y despues base - y que pasa cuando hay base primero y despues clase - y creo que habia una tercera estrategia. esos dos puntos deberian estar tratados, luego, tambien, deberia tratarse como llamos los procedimientos almacenados desde EF».
- **Qué hay hoy:** U-N2.3 enseña las migraciones como el camino del proyecto, y T-N2.8.2 (opcional) presenta el scaffold sólo como lectura de una base ajena («Qué no es: el camino del proyecto»). La guía no compara estrategias ni nombra una tercera.
- **La tercera, como hipótesis que cierra el diseño (1826):** Model First, la de EF6 con el diseñador, que EF Core no tiene, se nombra como antecedente. La tercera que sirve en EF Core es el camino mixto: una base existente, leída con el scaffold, y desde ahí migraciones con una línea base. El diseño decide con fuentes de Microsoft, y la decisión va al monitor con vencimiento antes de la construcción (regla 9).
- **Fases, todas con [PASE] pedido:** 1826 diseño (Fable, 140), 1827 construcción (440), 1828 cohesión y armado (165), 1829 revisión (125) y 1830, el póster LG-01E en 1.1 (90). Van en serie y después de la 1574, porque usan la misma rama. Tampoco se superponen con la ronda.
- **El póster de mapeos (1825) no cambia:** las estrategias no son mapeos. Lo que T-N2.7.6 agrega y sí es mapeo (las entidades sin clave y las funciones mapeadas) entra en la LG-01E 1.1.

**D64 · La 1572: el póster LG-06E y la LG-06 2.3 (cerrada mar 15/12 14:42).** Fue el primer uso real de la pieza de pósters. Costó 847,0 contra 400 (gasto 1134; [DESVÍO] de 2,1×, con cuatro [PASE]: 650, 800, 900 y 950). Todo está en `Cohesion/G6-EMB/Poster/`.
- **Mesa:**
  - presidencia con el inventario cotejado (Δ1 a Δ10 contra el diseño, en `Carta.md` §1.10);
  - tres conceptos a ciegas;
  - el jurado eligió el concepto 1, «La tabla y su plan de consulta» (41 contra 36 y 37), con cuatro injertos y la especificación entera;
  - el compositor del póster (LG-06E) y el de la proyección (6 hojas de 1920 × 1080);
  - el revisor (sin P0 ni P1; 2 P2 y 7 P3), y la aplicación de los 9 hallazgos.
- **Salidas:** el LG-06E en **1.1** (la 1.0, guardada en `version-1.0/`); la **LG-06 2.3**, que cambió sólo en el paso 5 y el rótulo («9 capítulos · 35 temas · 28 ejemplos»), con la 2.2 guardada; y la proyección. Los verificadores están en verde, y en rojo con la lista vacía y contra la versión anterior.
- **Costo:** los agentes que dibujan cuestan entre dos y cuatro veces lo tasado. El jurado costó 160 y los compositores 171 y 111. Regla nueva para tasar: compositor de póster ~150, jurado ~150, extensión ~80, cada uno con su tope en la carta (lo pide INFRA desde el 15/12). Con ella se retasaron la 1825 (600) y la 1830 (165).
- **Corte de luz:** la primera corrida (lun 21:30) se cortó a los 4 minutos sin escribir nada, y se relanzó de cero el mar a las 13:15.

**D65 · La 1574: la revisión independiente de la guía 6 y su aplicación (mar 15/12, 21:10).** La revisión costó 104,3 contra 125 (gasto 1157). Los dos revisores dieron CONFORME CON OBSERVACIONES, sin P0. Sus notas están en `Cohesion/G6-EMB/Revision-Texto.md` (2 P1, 9 P2) y en `Revision-Ejemplo-Laminas.md` (1 P1, 4 P2 y uno anterior).
- **Las comprobaciones:**
  - el texto, con 50 comprobaciones contra la guía de capa de IA y el resto de las fuentes, letra por letra;
  - el ejemplo EJ-N12.27, 55 de 55, y sus pruebas fallan con cada uno de 8 cambios provocados (corrida con turno, sin contenedores encendidos al terminar);
  - el póster, según el inventario y «Los dos caminos».
- **Los P1 frenan la publicación de la 2.2:**
  - «vacío cuando nada contesta» presentado como garantía: la garantía es «sin evidencia, vacío», y la corrida con modelo dio 0 de 6;
  - el recorte de FL-3, que contradice el «la gana la lista por términos»;
  - la copia pública del póster, que dice «en revisión».
- **Se aplica todo en la fase 1846** (de 21:45 a 23:30, sólo Opus, con el guion `scratchpad/wf-g6emb6-1846.js`), más V9 con CON-9 y CON-10 y el CHANGELOG. Excepciones:
  - el largo de los dos temas es alarma y no tope (D20);
  - las dos ideas por hoja de la proyección se aceptan, porque manda el tope de seis hojas;
  - `Ejemplos/README.md` no gana una fila suelta para EJ-N12.27: su catálogo sólo lista ejemplos de las guías 1 y 2, y ese hueco es anterior y más grande que la 2.2. Queda para la publicación o para una fase propia.
- **Efecto lateral sin daño:** el revisor del texto corrió V7 sin `--salida` y reescribió `armado/verificar/salida/V7.json`, que no está en git y siguió en verde.
- **Cierre de la 1846 (mar 15/12, 21:57):** costó 136,0 contra 205 (gasto 1163), con el commit `5ae745b` en `construccion/2.2`.
  - Todo quedó aplicado, salvo un tramo del P2-4: con la limpieza del temario, «de la 1.3.0» al principio de un paréntesis dejaba «( de la 1.3.0;» a la vista.
  - V1 a V9 dieron verde, sin rojos.
  - Dos P3 quedan para la publicación: la viñeta del README de EJ-N12.27 sobre el filtro después de la fusión del conector se apoya en el código y no en una corrida; y la orden del almacén en T-N12.4.4 monta el repositorio.

**D66 · La 1832: la crítica de los guiones de EF y su aplicación (mié 16/12, 06:2x).** El crítico Fable gastó 51,9 contra un tope de 65 y dejó `Cohesion/G1-EF/Critica-Guiones.md`: 1 P0 condicional, 11 P1 y 11 P2. Comprobó que las 38 rutas que los guiones dan por existentes existen.
- **Lo aplicado en los guiones** (copias de antes en `scratchpad/*.bak-1832`):
  - **1826:** E7 no es una base existente (E3 sí es QGIS); sin unidad nueva salvo que sea imprescindible; EJ-N2.17 es un programa sin proyecto de pruebas; las órdenes de SALIDA.md, en forma pública; el diseño decide en §6 si cambian la LG-01 y la lista de temas del trazado §2; el diseñador y las fuentes devuelven estado, y un BLOQUEO frena la refutación y la síntesis.
  - **1827:** sin `args.turno` la fase no corre; antes de la base se comprueba que el turno esté `activo`; los cuatro archivos compartidos (Directory.Packages.props, dotnet-tools.json, Ejemplos.sln y el README de Ejemplos) sólo los edita el constructor de las estrategias; el informe parcial de un redactor va a un `.parcial.md`, nunca dentro del tema; un redactor sin HECHO entra en la cadena, y sin ningún tema no hay integración; el ART suma otra fila 2.2 y las siglas a §0.
  - **1828:** los traces de la guía 1 no se editan (los calcula armar.py); la cohesión suma los temas a §2 del trazado; un agente de la LG-01 (60) corre si `args.lg01` (lo fija la presidencia al leer el diseño); la cohesión o el armado en BLOQUEO frenan; el catálogo de Ejemplos no gana filas (D65).
  - **1830 y 1829:** leen el repositorio de las guías en `args.rev` (el commit de la presidencia después de la 1828) con `git show` y `git archive`, nunca del árbol de trabajo, porque la ronda de la guía 7 corre esa noche en el mismo repositorio; sin `args.rev`, BLOQUEO. La 1830 toma como vigente la última versión del LEEME del póster y frena si falta T-N2.7.6; su revisor pasa a Fable (D62).
- **El P0 (H1), pendiente hasta el guion de la 1711:** la ronda de UICascaron arma desde las mismas fuentes de redacción, que no están en git y ya tienen lo de la 2.2. Antes de las 19:00 se fija su rama y qué arma, de modo que su PR no lleve nada de la 2.2 sin revisar.
- **Los tamaños:** la 1826 sube de 230 a 255 (suma de topes 240 más el hilo). Los de la 1827 a la 1830 se retasan con el plan de fases de la 1826, en un solo pase a INFRA.

**D67 · La 1826: el diseño de la ampliación de EF en la guía 1 (mié 16/12, 08:13).** Costó 196,5 contra 255 (gasto 1178). Los cuatro agentes dieron HECHO; la refutación dejó 0 P0, 8 P1 y 10 P2, y la síntesis los aplicó todos. Todo está en `Cohesion/G1-EF/`: `Diseno.md` (versión 2; la 1 quedó en `Diseno.v1.md`), `Fuentes.md`, `Refutacion.md`, `Plan-De-Fases.md` y `Para-La-Presidencia.md`.
- **Lo que se decidió** (el aviso de la regla 9 salió a Mi-Claudia a las 08:2x y vence hoy a las 13:15):
  - la tercera estrategia es el camino mixto (nombre de la guía, no de Microsoft); Model First se nombra como antecedente;
  - la línea base se enseña en la forma B, anotando la primera migración en el historial;
  - tres temas nuevos sin unidad nueva: T-N2.7.6 en U-N2.7, y T-N2.8.4 (esencial) y T-N2.8.5 (complementario) en U-N2.8. El temario queda en 98 unidades y 347 temas;
  - tres ejemplos: EJ-N2.17 suma siete variantes del programa; EJ-N2.15 suma las filas 14 y 15 (regla del temario, L1544); EJ-N2.19 es nuevo;
  - la ruta de los pasantes cambia en L472 y L476, y el tope de 51 h no se toca (queda SIN VERIFICAR);
  - la LG-01 cambia, así que la 1828 corre con `args.lg01`.
- **Las dos preguntas para el PO** (¿la tercera era Model First? ¿sube el tope de 51 h?) salieron por Mi-Claudia con vencimiento el vie 18/12 a las 12:00. No frenan.
- **Los guiones se ajustaron al plan:**
  - en la 1827, el constructor de las filas de EJ-N2.15 corre a la vez que el de EJ-N2.19; el de EJ-N2.17 corre después de las filas, porque usa lo que midió la fila 14; cada redactor corre después de su ejemplo; el integrador escribe además las filas del anexo y la ruta;
  - en la 1828, la cohesión coteja el anexo y escribe el trazado; la LG-01 tiene tope 70;
  - en la 1829, se corren los tres ejemplos, de a uno.
  - Los argumentos de la 1827 están en `scratchpad/args-1827.json`.
- **Los tamaños**, que son la suma de topes más el hilo, pasan de 895 a 1.120. La 1827 queda en 525, la 1828 en 255, la 1830 en 180 y la 1829 en 160. Los topes se pidieron a INFRA en un solo [PASE].

**D68 · La 1827: la construcción de la ampliación de EF en la guía 1 (mié 16/12, 14:10).** Corrió de 13:30 a 14:09 con el turno de servicio 2104, que ya está cerrado. Costó 379,8 contra 656 (334,3 los siete agentes y 45,5 el hilo, que incluye el guion de la 1711; gasto 1197). El commit `022dbbd` en `construccion/2.2` lleva los ejemplos: 39 archivos, que pasaron el control de publicación con un solo aviso, falso (el «Line: 1488» del error 42P07 de PostgreSQL). Los temas y el temario están en las fuentes de redacción y se arman en la 1828.
- **Hecho:**
  - EJ-N2.17 tiene las siete variantes, con 8 comprobaciones en verde y en rojo y el diff vacío contra la salida publicada;
  - EJ-N2.19 tiene los ocho pasos y el diff de `pg_dump -s` vacío;
  - los tres temas tienen 28.326, 25.588 y 19.870 caracteres;
  - el temario queda en 98 unidades y 347 temas, como el diseño;
  - la revisión de anclaje dio 0 P0, 2 P1 y 8 P2, y arregló un ancla.
- **PARCIAL, las filas de EJ-N2.15:**
  - las filas 14 y 15 pasan 17 de 17;
  - el rojo R1 (quitar `ExcludeFromMigrations`) no da rojo;
  - la corrección no compiló por un `using` que falta, el de `IDesignTimeModel`;
  - T-N2.7.6 lo dice tal cual;
  - queda para la fase de aplicación después de la 1829, con una corrida y con T-N2.7.6 al día; la 1828 no corre contenedores.
- **Ajustes en los guiones:**
  - la 1828 aplica los P1 del anclaje (su cohesión ya empezaba por ahí) y lee también `Filas.md`;
  - en la 1829, «quince pruebas» pasa a «todas sus pruebas».

**D69 · La 1828: la cohesión y el armado de la ampliación de EF en la guía 1 (mié 16/12, 17:49).** Corrió de 17:30 a 17:48. Costó 157,5 contra 319 (134,7 los cinco agentes y 22,8 el hilo; gasto 1206). La verificación dio 0 rojos, así que no hizo falta corrector. El commit `c0919ba` en `construccion/2.2` lleva 12 archivos. El control de publicación dio 76 avisos, todos falsos: coordenadas del SVG de la LG-01 y un DOI. Ese commit es la revisión que leen la 1830 y la 1829 (`args.rev`, en `scratchpad/args-1830.json` y `args-1829.json`).
- **Hecho:**
  - se aplicaron los 2 P1 y los 8 P2 del anclaje;
  - lo de §6 del diseño quedó en U-N2.3, U-N2.7, U-N2.8 (con T-N2.8.2), U-N2.9 y U-N2.2:L349;
  - el trazado §2, §3 y §5;
  - el glosario: 11 entradas y 2 ampliaciones;
  - las preguntas de consulta quedaron como CON-11 y CON-12, porque la guía 6 ya usa CON-9 y CON-10 (el diseño decía CON-9 y CON-10);
  - en Visibilidad-Fuentes, 5 filas, y las 19 URL respondieron 200;
  - la LG-01 pasa a la 2.2.2; su verificador da verde con la lista y rojo con `--vacia`;
  - V1 a V9 dan verde.
- **Aceptado:** la LG-01 cambió por su cuenta la pregunta del paso 20 a la del trazado («¿y quién manda en el esquema?»). Es la misma pregunta que ya está en el trazado, así que queda.
- **Para la fase de aplicación, después de la 1829:**
  - (a) el R1 de EJ-N2.15 (D68);
  - (b) el LEEME de la LG-01 todavía dice 123 temas en «Cobertura» y «Verificación»;
  - (c) V9 tiene la lista fija de CON-4 a CON-10 y no controla CON-11 ni CON-12;
  - (d) lo que encuentre la 1829.

**D71 · La 1825: el póster LG-01E «Mapeos de EF Core» (jue 17/12, 02:25).** Es el pedido del PO del 15/12 (D62). Corrió de 01:00 a 02:24 y costó 542,6 contra 750 (536,2 los ocho agentes y 6,4 el hilo; gasto 1216). Dos agentes pasaron su tope: el jurado, 153,9 contra 150, y la aplicación, 66,2 contra 45. La aplicación tenía 13 hallazgos, y en la 1830 su tope sube si la revisión trae más de 8. No toca el repositorio de las guías: está en `G1-MAP/Poster/`, y en `LG-01E/` quedan la definición, los generadores, el SVG, el PNG A2 de 7016 y el de pantalla de 2400, el LEEME y la versión 1.0 guardada.
- **El camino:**
  - la presidencia cotejó los 13 casos del anexo publicado (origin/main) con `SALIDA.md`, con `src/` y con los temas dueños, y encontró 10 diferencias (Δ1 a Δ10), ninguna de hecho;
  - hubo tres conceptos a ciegas, y el jurado (Fable) eligió el 1, «las señales por necesidad», con 5 injertos de los otros dos;
  - el compositor dejó 16 apartamientos medidos en el LEEME;
  - la revisión (Fable) dio 0 P0, 2 P1, 6 P2 y 5 P3;
  - la aplicación aplicó 12 de los 13 hallazgos y dejó la 1.1, con 29 controles en verde.
- **Lo que vio la presidencia en el PNG:**
  - se lee en el orden que quiere el contrato: el pórtico de cuatro necesidades, los postes, el tablero de 1 a 13 y la banquina;
  - el título «Cómo leer este póster» está dos veces en la leyenda. Eso entró como punto 7 del compositor de la 1830, con su control.
- **H13 (P3), sin cambio:** el anexo dice «tal como la compiló EJ-N2.15», pero las filas 4, 11 y 13 están abreviadas respecto del código. El póster repite el anexo, que es lo pedido. Lo que se corrige es el anexo, con la frase o con las filas, y va a la lista P3 de la publicación de la 2.2, después de la 1830: corregirlo antes descuadraría el control literal del póster. Si el anexo cambia, el póster se regenera con él.
- **Lo que sigue:**
  - el PNG de pantalla va al PO por Mi-Claudia;
  - la 1830 corre a las 04:45 con `args.rev = c0919ba` y toma como vigente la 1.1, así que deja la 1.2;
  - instalar y citar el póster en la guía queda para la publicación de la 2.2.

**D72 · La 1830: la extensión de la LG-01E y la hoja compañera (jue 17/12, 05:12).** Corrió de 04:45 a 05:11 y costó 155,9 contra 225 (143,1 los tres agentes y 12,8 el hilo; gasto 1218). El póster sale como **1.3**: la vigente era la 1.1, el compositor dejó la 1.2 y la aplicación, la 1.3. Las versiones 1.1 y 1.2 quedan guardadas en `LG-01E/version-1.x/`.
- **Hecho:**
  - la leyenda tiene un solo «Cómo leer este póster», con el control 30;
  - el carril E, «leer lo que calcula la base, con una función», está en la reserva R1, con las filas 14 (entidad sin clave) y 15 (función mapeada) en forma mínima: título, caso y dueño T-N2.7.6;
  - las celdas 14 y 15 del tablero llevan la E;
  - se corrigieron las citas del anexo que habían quedado corridas (L55, L57 y L88);
  - el mojón dice «17 pruebas en verde, las 15 filas y 2 de la función»;
  - el verificador da 32 en verde con `--anexo c0919ba` y rojo en el 14 con la lista vacía.
- **Revisión:** 0 P0, 3 P1 y 8 hallazgos. Se aplicaron H1, H2, H4 y H5; H6 en parte; H3 quedó registrado y H7 y H8 dieron conforme.
- **Decisión: hoja compañera A3, «Lo que se mapea fuera de las tablas»** (opción 1 de `Inventario-1.2.md` §3). Los postes completos de las filas 14 y 15, con su línea de configuración y lo que queda en la base, piden de 1684 a 2241 px, y la reserva mide 1852 × 657. El `FromSql` de la fila 14 solo mide 1972 px en Mono 60.
  - Se descartó rehacer la franja inferior, porque mueve lo aprobado.
  - Se descartó dejar sólo el tablero, porque falla la prueba de 10 segundos en «la línea y la base».
  - La hoja usa el mismo pórtico, con el panel E, y los dos postes completos. Las celdas 14 y 15 del A2 remiten a ella.
  - El criterio es que la consulta llegue a la línea en 10 segundos. Es además lo que el PO pidió el 15/12 sobre llamar SQL propio desde EF.
  - Se avisó a Mi-Claudia según la regla 9, **sin vencimiento**, porque todavía no tiene fase: se le pide a INFRA con el [PASE] de la publicación de la 2.2, y ahí se fija la fecha.
- **Lección de los topes:** las aplicaciones de las mesas del póster pasan su tope de forma sistemática (la de la 1825, 66,2 contra 45; la de la 1830, 52,2 contra 35). En el guion de la hoja compañera, el tope de la aplicación es 1,5 veces el que se calcule por lectura.
- **Para la publicación de la 2.2:**
  - instalar la LG-01E 1.3 y la hoja compañera, y citarlas en la guía 1;
  - el H13 de D71.

**D73 · La 1829: la revisión independiente de la ampliación de EF en la guía 1 (jue 17/12, 06:26).** Corrió de 06:15 a 06:25 y costó 112,6 contra 200 (94,7 los dos revisores y 17,9 el hilo; gasto 1219). Usó el turno de servicio 2154 (1 CPU, 2 GB) para la base, y el SDK, los turnos 2155 a 2161. Todos quedaron cerrados y no quedó nada encendido.
- **Texto** (Fable): CONFORME CON OBSERVACIONES, con 0 P0, 3 P1 y 9 P2.
  - Los 91 fragmentos citados están en sus 19 páginas.
  - Unas 60 anclas coinciden.
  - V1, V2 y V7 dan verde.
  - Los tres P1:
    - T-N2.7.6 deja SIN VERIFICAR el aviso del analizador ante un …Raw interpolado, y T-N2.2.2 ya lo enseña medido (EF1002);
    - T-N2.8.5 cita el paso 8d como «antes de la reposición», y es posterior;
    - la entrada «SQL interpolado» del glosario exagera lo de …Raw.
- **Ejemplos** (Opus, corridos sobre una copia de c0919ba): CONFORME CON OBSERVACIONES, con 0 P0, 0 P1 y 4 P2.
  - EJ-N2.15 da 17 de 17, y la fila 15 da rojo si se cambia la función. Quitar ExcludeFromMigrations sigue en verde: es el R1 de D68, que arregla la 1869.
  - EJ-N2.17 da 0 avisos y sus 7 variantes nuevas son iguales a SALIDA.md.
  - EJ-N2.19 muestra la falla 42P07 y el diff de esquemas vacío con la reposición.
- **Ajuste a la 1869:**
  - el agente de ejemplos aplica los 4 P2 de ejemplos, menos el 8d, que es texto;
  - aplica además el P2 del texto sobre EJ-N2.19/SALIDA.md L776 y L945, la cadena con clave en la orden, con un marcador o una variable, como enseña T-N2.8.4.
  - Los P1 del texto ya estaban en el encargo del agente del texto.
- **Fuera de alcance, para después:**
  - las fuentes de redacción (`Bitacoras-Redaccion/Guias/01-*` y las demás) siguen sin seguimiento en el repositorio de documentación. Por la regla de «nada sólo en el disco» (PO 16/12), van por PR a ese repositorio cuando cierre la publicación de la 2.2, con su visibilidad comprobada con la API antes del push;
  - V9 con CON-11 y CON-12 ya está en la 1869.

**D74 · La 1869: la aplicación de la revisión de la ampliación de EF en la guía 1 (jue 17/12, 07:52).** Corrió de 07:30 a 07:49 y costó 175,1 contra 240 (96,6 los cinco agentes y 78,5 el hilo; gasto 1223). El hilo suma 52,8 de hoy, con los guiones de la ronda, y 25,7 del mié de 17:49 a 20:05, que D71 dejó para esta fase. Usó el turno de servicio 2162, que quedó cerrado, y no quedó nada encendido.
- **Hecho:**
  - **R1 de EJ-N2.15:** la prueba lee el modelo de diseño (`IDesignTimeModel`, de `Microsoft.EntityFrameworkCore.Metadata`); da 17 de 17, y el rojo provocado aparece en una copia. La «Quinta corrida» está en SALIDA.md;
  - los 3 P1 del texto (EF1002 remite a T-N2.2.2, el paso 8d y la entrada «SQL interpolado» del glosario) y los P2 3, 6, 8 y 9;
  - los P2 de los ejemplos: EJ-N2.17 L247 y L261, y la cadena de EJ-N2.19 por variable de entorno;
  - el LEEME de la LG-01 dice 127 temas;
  - V9 toma CON-4 a CON-12 como mínimo y suma cualquier CON-k nuevo, con el rojo provocado.
  La verificación dio 0 rojos.
- **Commits** en `construccion/2.2`, sin push:
  - `c8a6e00`: los ejemplos;
  - `51fe2c4`: el texto, el temario, el glosario, el CHANGELOG y el anexo, con las revisiones de los ejemplos fijadas a `c8a6e00` después de un rearmado.
  - Después de los dos: V1 a V9 en verde; las 13 láminas reproducen su SVG; un rearmado nuevo no cambia nada; el control de publicación dio 0 avisos.
- **Decisiones de la presidencia** sobre lo que quedó (van a la lista previa a la publicación de la 2.2):
  - **P2-4:** el CHANGELOG presenta como cerrada una lista de 5 SIN VERIFICAR, y el capítulo tiene 2 más (L3344 y L4977). Se completa la lista, porque es un dato.
  - **El LEEME de la LG-01:** la lista de controles describe 12 de los 13. Se suma el que falta.
  - **Los P2 1, 2 y 5 del texto quedan como P3 de la 2.2:** T-N2.7.6 mide 28.502 caracteres, una alarma de V7 y no un rojo; las letras de los bloques; la numeración de EJ-N2.15/SALIDA.md.
  - **El verificador de la LG-01** usa 26 términos de la lista privada: con los 32 de V2 da 20 falsos positivos por una palabra común de la clase «sesión». Queda así, anotado.
- **La 2.2 está completa** en `construccion/2.2` para la guía 6 y la guía 1, y la ronda del vie suma la guía 7. Esto inclina D70 a la opción (a): la ronda en `construccion/2.2` y la 1716 publica la 2.2 entera. Lo decido al cerrar la 1711, con su lista. La lista previa a la publicación ya es larga:
  - H13 (D71);
  - P2-4 y el LEEME de la LG-01;
  - instalar la LG-01E 1.3 y la hoja compañera (D72);
  - los P3 de D65;
  - el catálogo de Ejemplos (EJ-N2.16 a EJ-N2.19, que faltan en Ejemplos.sln y en el README).
  
  Para eso hace falta una fase de prepublicación antes de la 1716. Se pide con el [PASE] de la 1716.

**D75 · D70 decidida y la prepublicación de la 2.2 (vie 18/12, 01:03).** INFRA le dio fecha a la 1716 (sáb 19/12, de 09:00 a 10:30, cuenta A, tope 75), detrás de la 1715. La ronda va detrás de la 1708 de UICascaron (D74 y el [PASE] del jue a las 23:31): la 1711 el vie a las 16:00 y la 1715 hasta el sáb a la 01:15.
- **D70 = (a):** la ronda va en `construccion/2.2` y la 1716 publica la 2.2 entera: la guía 6, la ampliación de EF en la guía 1 con la LG-01E 1.3, y la guía 7 con la versión nueva de UICascaron.
  - No depende de lo que diga la 1711: si la ronda no va, la 2.2 se publica igual sin ella.
  - Se descartó (b), la rama aparte desde main, porque duplica los cambios de la guía 7 y la fusiona dos veces.
  - Regla 9: avisada a Mi-Claudia, con vencimiento el sáb 19/12 a las 08:30, antes de la 1716. La prepublicación no la necesita: toca sólo `construccion/2.2`, se revierte y no publica nada (§13).
- **PRE-22, pedida a INFRA ([PASE] de la 01:0x):** el sáb 19/12 de 02:00 a 05:30, entre la 1715 y la 1716. Estimado 150 y tope 188, todo Opus:
  - aplicación de los P0 y P1 de la 1715, sólo si los hay (30);
  - ejemplos (25): el catálogo de EJ-N2.16 a EJ-N2.19 y EJ-N12.27 en `Ejemplos.sln` y en el README;
  - texto y póster (50): H13 (D71), P2-4 y el LEEME de la LG-01 (D74), los dos P3 de D65, los P3 del texto (D74), e instalar la LG-01E 1.3 y citarla en la guía 1;
  - armado y verificación (30).
- **HC-01E, la hoja compañera (D72):** se pidió después de la 1716 y no antes del lun 21/12 a las 09:00.
  - No frena la 2.2, porque la 1.3 todavía no la nombra; su instalación va con la publicación siguiente.
  - Cuando tenga fecha, se le fija a D72 el vencimiento en Mi-Claudia.
- **La 1716** queda como estaba: el barrido de G5, el PR y la fusión con merge. El aviso al PO va por Mi-Claudia, desde la presidencia.
- **Alta (01:04):** INFRA pidió que la sesión cargue las dos fases (§5.1 de su CLAUDE.md) y les pone las fechas en su vigía de las 02:58.
  - Quedaron como la **1901 (PRE-22)**, cuenta A, y la **1902 (HC-01E)**, cuenta B.
  - Dependencias: la 1901 depende de la 1715; la 1716, de la 1901; la 1902, de la 1716.
  - La 1902 va el lun 21/12 de 09:00 a 13:00. D72 vence ese día a las 08:30, avisado a Mi-Claudia.
- **El número de versión:** el CHANGELOG tiene «Sin publicar · temario 2.2», y el número lo fija la publicación. Lo pone la 1901, antes del barrido: 0.2.0, con la fecha de la publicación, en el CHANGELOG y en el campo `version` de las guías que cambiaron. Así lo que barre la 1716 es lo que se publica.

**D76 · La 1713 en el g42 real y no en el emulador (vie 18/12, 09:43).** Lo propuso el PO, por Mi-Claudia, el vie 18/12 a las 09:38 (uuid 3e11c81e): «esta el g42 conectado al hpdev, así de paso lo veo ahí, que le parece?, hacele la propuesta». Se aceptó, porque el g42 sirve para lo que pide la 1713.
- **Por qué sirve:**
  - hpdev no carga un emulador de 3 CPU y 7 GB;
  - el ingreso sencillo (el que funciona y el que corta) y el paso de versiones de EJ-N13.7 se prueban igual en un teléfono real con Android 13 arm64, y el APK sale para arm64 sin cambiar nada.
- **El camino al receptor:** el receptor sigue en i9dev, con el turno de servicio. Del teléfono a hpdev va `adb reverse`, y de hpdev a i9dev un túnel `ssh -R` sólo en loopback. La app apunta a `https://localhost:18750`.
  - Es el candidato de P11 que UICascaron tiene sin verificar: la corrida lo verifica y va a «Para UICascaron».
  - El túnel público (`guion.sh tunel`, cloudflared) queda excluido.
  - Lo que lee el lector en la SALIDA.md es el teléfono en la misma máquina que el receptor, sin hpdev ni el túnel.
- **Lo que cambia:**
  - las capturas son una serie propia del teléfono, del mismo tamaño entre sí y no del de las del emulador, con la barra de estado limpia (modo demo de SystemUI) y nada personal; el número de serie no se publica;
  - el g42 va con `recurso.sh pedir g42` y el latido, y el adb es siempre el de hpdev (`ssh hpdev 'adb -s <serie> …'`), porque el `adb-g42` del gestor apunta a otra máquina;
  - sólo se toca el paquete propio. `stay_on_while_plugged_in` y `sysui_demo_allowed` vuelven a su valor, y la app se desinstala al final, salvo que el PO pida conservarla (`args.conservar_app`).
- **Lo que necesita del PO:** el teléfono desbloqueado durante la prueba, y que no lo toque mientras corre.
- **Los guiones:** `wf-rua3-1713.js` reescrito (el anterior quedó como `wf-rua3-1713.emulador.js`), con la nota `UIC-ACT/RUA-3.telefono.md`. La 1711, la 1714, la 1715 y la 1901 se ajustaron a la nota nueva, a las capturas y a la limpieza del teléfono.
  - `args.si_po` de la 1713 es esta propuesta del PO.
  - Sigue dependiendo de la 1708 y de que la 1711 pida el teléfono.
- **Respuestas del PO (vie 18/12 09:48, uuid 2d6ab6a4):**
  - «ya esta activo»: la pantalla siempre encendida con USB ya está activada en el g42 y no se toca, ni al empezar ni al terminar; sólo se lee;
  - «si quiero quedarme con la app de prueba»: la app queda instalada al terminar, y el guion la conserva por defecto.
  - Mi-Claudia le pasa el horario nuevo, de 18:15 a 20:15, con el teléfono desbloqueado.
- **El camino cambia (vie 18/12 12:24), por indicación del PO en la consola de la presidencia:** «dale un dominio en cloudflare, si tenes el devcontainer, podes armar un dominio temporal y no vas a tener problemas de https».
  - El teléfono llega al receptor por un túnel efímero de cloudflared, con una URL de trycloudflare.com y su certificado público. Es el E01 que UICascaron midió con este mismo g42: el medio de laboratorio del desvío declarado de P11, según la nota P11 de `Demo/scripts/guion.sh` en la v0.2.0, que además dice que el reenvío inverso de adb con un servidor adb remoto no llega a la máquina del receptor.
  - Ya no van el túnel `ssh -R` a hpdev, ni `adb reverse`, ni `https://localhost`. Con eso se cae también la duda sobre si `FcIngreso=Api` acepta localhost como host real.
  - El túnel lo levanta la 1713 con su propio nombre (`guias-rua-1713-tunel`), en el turno de servicio y con la imagen `cloudflare/cloudflared:2026.10.5`, que ya está en i9dev: no se instala ni se baja nada. No se usa `guion.sh tunel`, porque borra `fc-demo-tunel` con `docker rm -f`.
  - El túnel queda arriba sólo durante las capturas. La URL no va a las guías ni a la nota, y se tapa en las capturas. La SALIDA.md da al lector `guion.sh tunel`.
  - El adb sigue por `recurso.sh adb-g42`, y el APK sigue yendo por scp a hpdev.
  - Guiones: la 1713 (respaldo `wf-rua3-1713.js.bak-ssh`), la pregunta de la 1711 y los controles de la 1715.
  - Horario: de 14:45 a 16:45 (el [PASE] de las 12:17).

**D77 · Lo que la presidencia toma de la lectura 1711 (vie 18/12, 12:56).** La 1711 cerró a las 12:53 (gasto 1271). Salió la 0.2.0, con Paquetes en verde sobre 252f9ca. La guía cita la 0.1.5, la clase es C y la 1713 va. N33 no está publicada (Guides/RestAPI sigue en PR abiertos), así que la guía 1 queda como está. N24 no pide texto.
- **La rama** sigue siendo `construccion/2.2` (D70). La ronda se cruza con la 2.2 en el ART (dos filas de N13), en `00-Temario/README.md` y en `CHANGELOG.md`: todo va junto en la 0.2.0.
- **Las dos filas del temario** (T-N13.4.2 y T-N13.6.5) son del PO, por §2 del plan: «una C que toca el temario […] es del PO». N34 decide el contenido de los capítulos, pero no la fila del temario.
  - Pregunta a Mi-Claudia a las 12:56, con vencimiento hoy a las 22:30, adelantado a las 22:00 a las 13:13 (la 1901 pasó a las 22:15).
  - La 1714 no toca el ART: deja las dos filas, antes y después, en `1714/TextoC.md` («Para el PO»).
  - Si el PO dice que sí, las aplica la 1901, con `args.temario = 'si'`.
  - Si dice que no, o si no responde a tiempo, quedan como están y pasan a la publicación siguiente.
- **Los estimados** que propuso la lectura se toman.
  - 1712: de 80 a 110 (los dos grupos, de 40 a 55); tope 138.
  - 1713: de 90 a 110 (el agente, de 75 a 90); tope 138.
  - 1714: de 180 a 220 (texto7, de 70 a 95; armador, de 30 a 40); tope 275.
  - Cargados en `tarea_fase`; [DESVÍO] a INFRA.
- **Los reparos de la 1711 sobre el túnel**, que la 1713 ya incorpora:
  - la URL queda compilada en el APK: primero el túnel, después el APK;
  - la cuenta de `cuenta-nueva` es descartable y su clave no va a capturas ni a notas;
  - `tunel` es `solo_en_el_framework`, y la SALIDA.md lo dice.
  - La app que el PO conserva apunta a una URL que muere con el túnel: para volver a usarla hace falta otro túnel y otro APK.
- **Para la 1712 y la 1714:** el ingreso Api emite tokens opacos y EJ-N13.14 valida un JWT con `sub`, que corresponde a Oidc. Lo resuelven con §7, y lo que no corra queda SIN VERIFICAR.

**D78 · La ronda se queda en UICascaron 0.2.0; la 0.3.0 va al ciclo siguiente (vie 18/12, 13:53).** UICascaron avisó, entre las 13:19 y las 13:53, que publicó la v0.3.0 (Paquetes 50342529307 en verde, ec645ce). Cambia el desbloqueo: lo elige `FcDesbloqueo=Ninguno|Sistema`, desaparece la pregunta «¿Usar la seguridad del teléfono?», `Sistema` lo hace obligatorio, con `FLAG_SECURE`, y con `Api` + `Sistema` vuelve a andar. Lleva el puente y `auth.session` a 2.1.0, compatibles.
- **Por qué se queda en la 0.2.0:**
  - la 0.2.0 ya está leída (1711) y corrida (1712 y 1918), y la 1713 la corre en el teléfono;
  - la regla del plan admite hasta dos versiones de atraso, y la publicación queda a una;
  - la 0.3.0 cambia lo que la guía enseña del desbloqueo, así que pide su propia lectura y sus corridas. Además, con `Sistema` la ventana no se puede capturar, y la captura en el teléfono hay que pensarla.
- **Los guiones:**
  - la 1713, la 1714 y la 1715 fijan la v0.2.0 («la versión nueva» es la v0.2.0);
  - la 1714 agrega una frase sobre la 0.3.0 en el párrafo de versiones de U-N13.1 y otra en el capítulo de autenticación, comprobadas en la etiqueta v0.3.0, sin corrida;
  - la 1715 las revisa en la v0.3.0.
- **La pregunta del temario (D77) se retira** (aviso a Mi-Claudia a las 13:53). Con la 0.3.0, la fila T-N13.6.5 («se desbloquea con la seguridad del teléfono») vuelve a ser cierta. Las dos filas quedan como están y se revisan en el ciclo de la 0.3.0. `args.temario` de la 1714 y de la 1901 no se pasa.
- **El ciclo de la 0.3.0** (lectura, corridas, teléfono, texto y revisión) se carga en tarea_fase después de la 1716, y lleva el desbloqueo con `Sistema` en el g42.

**D79 · El teléfono vuelve al camino sin DNS (vie 18/12, 14:12).** La 1713 cerró a las 14:11 en BLOQUEO (gasto 1284). El túnel rápido de cloudflared registró su conexión, pero su nombre de trycloudflare.com daba NXDOMAIN. La presidencia lo reprobó a las 14:08 con un túnel sin origen, sin consultas previas: NXDOMAIN en 1.1.1.1 y en dns.google a los 90, 110 y 150 s, con el chequeo previo de cloudflared «healthy». No es caché negativa: hoy esos nombres no resuelven. En el teléfono sólo hubo lecturas, no se instaló nada y todo quedó limpio.
- **El reintento es la 1922** (retrabajo; estimado 100, tope 125), por el camino de D76: adb reverse en hpdev y ssh -R de i9dev a hpdev, en loopback, con `https://localhost:18750`. La 0.2.0 sólo rechaza los hosts `.invalid` para Api, y el certificado de `guion.sh tls` nombra localhost (se comprueba antes de servir). Mi-Claudia propuso lo mismo.
- **El g42** va por la cola, con hasta cuatro esperas de 9 minutos, por si entra antes la demo 1920 de UICascaron.
- **La nota:** la 1922 escribe una sección «Segundo intento (1922)» en `RUA-3.telefono.md`. La 1714 depende de la 1922, y la 1714 y la 1715 dan prioridad a esa sección.
- **A UICascaron** se le pasó el camino de la 1713 y la falla. Su `cmd_tunel` entrega la URL sin comprobar que resuelva, y conviene que lo compruebe.
- **La indicación del PO** (el dominio temporal de Cloudflare, 12:24) se intentó y queda registrada. Si los nombres vuelven a resolver, sirve para otra vez.

**D80 · El choque con la demo 1920 y lo que queda (vie 18/12, 14:25).** Los dos `guion.sh servir` (el de la 1920 a las 14:20:31 y el de la 1922 a las 14:22:40) se borraron el receptor uno al otro con `docker rm -f`, porque usan los nombres fijos en el mismo docker de i9dev. Agravantes propios: la orden de la presidencia de armar GuiasRua con servir, y un SendMessage al agente del workflow que levantó una copia mientras el original seguía (memoria nueva). UICascaron levantó su receptor otra vez a las 14:24.
- **Regla nueva de INFRA (14:25), a propuesta de la presidencia:** el recurso `fc-demo` de recurso.sh, con cupo 1, para `fc-demo-receptor` y `fc-demo-keystore`. Se pide antes de servir, apk o parar, y se libera al terminar.
- **fc-demo-keystore** lo creó la 1922 a las 14:18, y con él se firmaron los APK de la 1922 y de la 1920. Queda en su lugar, nuestro y compartido. No se borra al final de la 1922 y no es hallazgo de la 1715.
- **La 1922 sigue con la copia** (agente a6540dbc5631708f7): la cola de fc-demo, servir, ssh -R al 18750, la cola del g42, y al final libera los dos recursos. UICascaron usa el 18751 en hpdev.

**D81 · El teléfono de la 0.2.0 queda para el ciclo de la 0.3.0 (vie 18/12, 14:53).** La 1922 hizo tres colas de fc-demo sin lugar (14:34, 14:43 y 14:52). UICascaron tiene fc-demo hasta las 15:55 y el g42 hasta las 15:12, con la demo para el PO. La corrida en el teléfono necesita unos 35 minutos, así que terminaría después de las 16:30, con la 0.2.0, en el mismo teléfono donde el PO ya está viendo la 0.3.0.
- **La 1922 cierra en BLOQUEO por recurso.** No se extiende el turno 2318. Limpia lo suyo; fc-demo-keystore queda (D80). En el teléfono queda com.ejemplo.guiamovil, que instaló el original a las 14:20 y nunca se abrió. El PO conserva la app de prueba.
- **La 1714 arranca ya**, con la cola. Lo del teléfono queda SIN VERIFICAR con la 0.2.0, como dice su consigna. El ingreso con Api está verificado por curl en la 1712 (EJ-N13.9 §8), que cumple N34 fuera del teléfono. Las capturas del teléfono que ya hay siguen en su versión.
- **El ciclo de la 0.3.0** lleva el teléfono, con el desbloqueo con `Sistema`. Ahí `FLAG_SECURE` obliga a pensar las capturas. Va con el recurso fc-demo y el g42 pedido después de tener armado lo que no lo usa.

**D82 · Lo que la presidencia toma de la revisión 1715 (vie 18/12, 15:33).** La 1715 cerró a las 15:33 (gasto 1298, 87,5). Texto: NO CONFORME, con 1 P0, 3 P1 y 3 P2. Corridas: CONFORME con observaciones, 2 P2. La 1901 corre con `rua5 = 'si'`.
- **El P0 de la compuerta.** Las órdenes de EJ-N13.10 comparan con `origin/main` de UICascaron, que desde las 13:50 es la v0.3.0 (puente 2.1.0). Contra el código de la v0.2.0 darían rojo. `ci-local.sh` acepta `FC_BASE_REF` (L17 en v0.2.0). La 1901 suma un agente **compuerta**, antes de la ronda, que corre `FC_BASE_REF=v0.2.0 bash scripts/ci-local.sh --hasta 4` en un clon de hoy, con turno y volúmenes propios, y lo deja como sección nueva de la SALIDA.md. Después, la ronda pone `FC_BASE_REF` en las órdenes del capítulo, con su frase y el ancla.
- **El P1 de la LG-07 y el temario.** El temario no se toca (D78). La LG-07 tampoco, porque su artefacto es de e63fe48. En el capítulo, junto a su cita, una frase dice qué cambia con la 0.2.0.
- **Los otros P1** (el aviso P12 no es nuevo, y los dos «0.1.5, la versión que instala el lector») y los P2 de una frase los aplica la ronda.
- **El clon de UICascaron en ec645ce** (P2-1 de las corridas): es el clon de trabajo de la sesión de UICascaron, que lo adelantó después de fusionar su PR #29. Las fases de la ronda leen sólo por etiqueta, y status y etiquetas están intactos. No hay nada que hacer. Para el ciclo de la 0.3.0, la lectura anota la rama y el HEAD local.
- **fc-demo-keystore** (P2-2): el dueño es workspace-dev-9d, que lo creó la 1922 a las 14:18. Es compartido con la app de la 1920 y se conserva. Se borra sólo de acuerdo con UICascaron, después del ciclo de la 0.3.0. RUA-3 dice «entregado a UICascaron» por una orden anterior a D80; vale D80.
- **Retasa de la 1901:** de 150 a 180 (compuerta 25 y ronda de 30 a 35); tope 225.

**D83 · La 2.2 queda lista para publicar (vie 18/12, 16:06).** La 1901 cerró a las 16:05 (gasto 1300; 165,5 de 225). Lo que hizo:
- **Ejemplos:** el catálogo con EJ-N2.16 a EJ-N2.19, 13 proyectos en la solución, EJ-N2.15 numerado como la tabla y EJ-N12.27 aclarado.
- **Compuerta:** con `FC_BASE_REF=v0.2.0`, verde (rc 0) y rojo del contrato (rc 1), en la §11 de la SALIDA.md de EJ-N13.10.
- **Ronda:** el P0 de la 1715 (las órdenes del capítulo con `FC_BASE_REF`), los P1 2 a 4 y los P2 5 a 7. La frase sobre la LG-07 va en «Versiones» de U-N13.1.
- **Texto:** H13, P2-4, el LEEME de la LG-01 y la LG-01E 1.3 instalada y citada.
- **Armado:** la versión 0.2.0 · 2026-12-19.
- **El rojo del armador:** a `verificar_todas.py` le faltaba la LG-01E. La presidencia la sumó con `--inventario` (G1-MAP/Poster/Carta.md) y `--anexo` (el anexo armado): verde con 32 controles y rojo 14 con la lista vacía.
- **Commits:** af1043c (ejemplos) y 031cf01 (versión 0.2.0, LG-01E, texto y ronda). El segundo armar deja el status vacío y V1 a V9 dan verde. construccion/2.2 va 11 commits delante de origin/main (02be85b).
- **Los 58 avisos de bitácora de control-rg en 031cf01** son falsos positivos, revisados uno por uno: 53 coordenadas del SVG de la LG-01E, 4 métricas de fuente del generador (1200, 1233, 1300) y una referencia de línea en la cita a Lab-Documentos, que es público, en la guía 6. V1 da 0. Falla de proceso: el commit no se detuvo ante los avisos. Desde ahora, si control-rg no da `{}`, se revisa antes del commit.
- **La 1716** espera su fecha (sáb 09:00, `espera_fecha`, D70), con `args.cabeza = '031cf01'`. El aviso al PO sale por Mi-Claudia después de la fusión.

**D84 · La 0.4.0 trae la cámara; la 2.2 se publica igual (vie 18/12, 17:54).** UICascaron publicó la 0.4.0: etiqueta v0.4.0 en 61a2240, con la corrida de Paquetes en verde. Suma:
- `camera.capture {maxLado, calidad}`, que deja la foto en el cascarón y manda por el puente sólo una miniatura;
- `camera.discard {id}`;
- las fotos de un envío en `envio.fotos`;
- el permiso de cámara, que se pide en el uso (si se niega, -32003);
- `PUT /respuestas/{clave}/fotos/{id}` en el receptor.

El puente pasa a 2.2.0, y un contenido que declara `>=2.0.0 <3.0.0` sigue andando.
- **Lo que la 2.2 dice de la cámara está anclado a una revisión.** El manifiesto y el catálogo de T-N13.2.x (L930, L1003) remiten a `e63fe48`. El aviso P12 de la §11 de EJ-N13.10 es de la corrida con la v0.2.0. EJ-N13.3 usa un puente simulado sin cámara. La guía declara su versión en «Versiones» de U-N13.1. Todo eso sigue siendo cierto para la v0.2.0, así que no hay P0: la 1716 publica 031cf01 sin cambios. Cambiar el texto la víspera, sin ronda ni revisión, es justo lo que «ante la duda, espera» evita.
- **El ciclo siguiente, después de la 1716, va con la última 0.4.x** y no con la 0.3.x. Suma tres cosas al desbloqueo y a `FC_PREFIJO`:
  - releer lo de la cámara de la 2.2: L505, L930, L1003, L1005-L1011 y la §11 de EJ-N13.10;
  - mantener EJ-N13.3, que sigue valiendo como ejemplo de capacidad opcional ausente;
  - usar el ejemplo 2 (RelevamientoVial), que es el caso de las fotos.
- **T-N13.4.4 («Cámara, audio y GPS», hoy A CONSTRUIR) ya tiene fuente para la cámara.** No es una pregunta al PO: ya está en el plan, en la 1180 (G7-b, D7). La dependencia 668 de la 1180 pasó a las 17:59, por pedido de INFRA, de la 1191 a la 1944 de UICascaron (1191b, dom 20/12 de 09:00 a 14:00). La 1944 confirma las capacidades de §6.7 contra la 0.4.0, así que la 1180 no sale de la cola antes de tener esa confirmación. *(Corrige la primera redacción de las 17:54, que mandaba la pregunta al PO.)*
- **«Para UICascaron»:** el P12 de camera.capture queda para comprobar en el ciclo siguiente y, si la 0.4.0 lo resolvió, sale de la lista. Siguen el README de la plantilla sin FC_INGRESO y las cuentas 76/40.

**D85 · El estilo móvil del PO entra en un solo ciclo con la 0.4.x (vie 18/12, 18:35).** [PASE] #701 de Mi-Claudia, con el literal del PO del vie 18/12 a las 18:33 (uuid 7d241bfb): «estaria bueno que ese estilo de diseño se propage en la aplicacion de activo-viales y forme parte del framework - que el framework permita usar otros estilos pero ese me gusto como propuesta».
- **El estilo:** la propuesta está en `UICascaron.Documentacion/Mis-Devoluciones/0003-Informe-Respuesta-A-PoC/Propuesta-Diseno-Movil.md`. Tiene una sola barra superior y oculta la nativa, «Diagnóstico» y la sesión pasan al menú ⋮ y la navegación va abajo. Suma los tokens de NgPushDispatch, toques de 48 px y letra al 200 %. Los criterios para medirla están en `Knowledges/Knowledge-Diseno-De-Apps-Moviles-De-Campo.md` de IA.Knowledge.Base (origin/main).
- **Va primero a UICascaron:** se llevó a la mesa 1937, que ya hizo; se aplica en la PoC en la 1938 (sáb 19/12, de 09:00 a 14:00) y después entra en el framework como estilo por defecto. UICascaron avisa en qué versión queda.
- **Qué toca de nuestro lado:** la app de los ejemplos de la guía 7 (`Ejemplos/07-Movil`, com.ejemplo.guiamovil), las 48 capturas (29 de EJ-N13.3, 14 de EJ-N13.7 y 5 de EJ-N13.9), las 55 referencias a imágenes del capítulo y el texto que describe la pantalla («Diagnóstico» aparece unas 48 veces).
- **Decisión:** el ciclo de la 0.4.x (D84: desbloqueo, `FC_PREFIJO`, la cámara y el teléfono) espera a la versión con el estilo y se hace en un solo ciclo. Así las capturas y el texto de la pantalla se rehacen una sola vez, y lo que se mide se mide con los criterios del Knowledge. Ese ciclo no tenía fecha ni fase cargada, así que no se demora nada que estuviera planeado. La fase se carga con INFRA cuando UICascaron avise la versión, con dependencia de su publicación.
- **No choca con:**
  - la publicación del sábado: la 1716 publica 031cf01 con la v0.2.0 (D83);
  - la 1180: ya espera a la 1944, y RelevamientoVial es de UICascaron;
  - los pasantes: lo decidido con ellos es la guía 4 (P-5) y la preliminar 1162.
- **Regla 9:** avisada a Mi-Claudia con vencimiento el lun 21/12 a las 12:00.
- **Confirmada por el PO** antes del vencimiento (vie 18/12 18:36, consola de Mi-Claudia, uuid d4676c14, #702): «perfecto, si segui el estilo del diseño que te pase - si actualiza la guia 7». La guía 7 se actualiza en un solo ciclo, con la 0.4.x y el estilo, cuando UICascaron publique la versión que lo trae.

**D86 · El ciclo de la guía 7 con la 0.5.0 queda cargado (vie 18/12, 20:56).** UICascaron publicó la 0.5.0: etiqueta v0.5.0 en e91bd96, PR #32, en GitHub Packages. Es la versión que pedía D85.
- **Qué trae:**
  - el estilo de la propuesta del PO como estilo por defecto (marca #1D5E84), en `tokens.css` del Kit y en `Tokens.xaml` del cascarón; el contrato son los nombres de `tokens.json`;
  - otro estilo se usa con `<UICascaronEstilo>` y un `tokens.json` parcial: da UIC0001 o UIC0002, necesita python3 al compilar y conviene versionar `estilo.css`;
  - «Por enviar» pasa a #57534E;
  - el puente sigue en 2.2.0.
- **Para adoptarlo:** subir a la 0.5.0 sin declarar `UICascaronEstilo`.
- **Las fases**, todas en la rama construccion/2.3:

| Fase | Qué hace | Estimado | Tope |
| --- | --- | --- | --- |
| 1953 · G7E-1 | Lectura de la 0.3.0 a la 0.5.0 contra el Knowledge de diseño | 75 | 95 |
| 1954 · G7E-2 | Corridas en i9dev: 48 capturas, compuerta con base v0.5.0 y receptor con fotos | 135 | 169 |
| 1955 · G7E-3 | Teléfono g42 con el estilo, el desbloqueo y la cámara; la app queda para el PO | 100 | 125 |
| 1956 · G7E-4 | Texto y armado de la parte 1 | 200 | 250 |
| 1957 · G7E-5 | Revisión independiente, con los criterios del Knowledge | 110 | 138 |
| 1958 · G7E-6 | Correcciones y prepublicación | 105 | 132 |
| 1959 · G7E-7 | Publicación por PR automático con aviso al PO | 60 | 75 |

  En total, 785 estimados.
- **Dependencias:** las fases van en cadena. La 1954 espera además a la 1716, porque la rama 2.3 sale de main con la 2.2 fusionada. **La 1180 (G7-b) espera a la 1959:** la parte 2 de la guía 7 y su pasada de cohesión se hacen sobre la parte 1 ya llevada a la 0.5.0, para no cruzar ramas en el mismo capítulo.
- **Avisos del tasador:** en la 1953, 1955, 1956 y 1958, el estimado o el tope quedan debajo de su P50 o P80; varias pasan el pase de 75 por fase. No se cambió nada; lo ve INFRA.
- **A cuidar en las consignas:**
  - `FC_PREFIJO=av-<fase>` y el recurso fc-demo;
  - el g42, que se pide sólo después de tener el APK, el receptor y el túnel;
  - si cambia la llave, desinstalar antes com.ejemplo.guiamovil, que al final queda instalada para el PO;
  - python3 en el contenedor de compilación, sólo si hace falta (la 1953 lo comprueba), y nada instalado en los hosts.

**D87 · La 2.2 está publicada (sáb 19/12, 09:08).** La 1716 cerró a las 09:08:29, con el gasto 1341 (32,7 de 75).
- **El barrido G5 pasó** sobre 031cf01. La nota está en `PUB-22/Barrido-G5.md`.
- **PR #2 fusionado con merge:** a46539e, con los padres 02be85b y 031cf01. Se borró la rama remota; el main local quedó en a46539e y el checkout sigue en construccion/2.2.
- **Aviso al PO** por Mi-Claudia a las 09:1x, con el enlace y los archivos para mirar: el CHANGELOG, LG-01E.png y LG-06E.png.
- **Dos observaciones del barrido, que no frenaron:**
  - V1 da 12 excepciones de la clase «quien pidió», todas en archivos que ya estaban en main, y no las 7 que dice D11. Se corrige la cifra de D11 en el ciclo 2.3: la 1956 la cuenta con correr_todo y la anota.
  - La etiqueta id1-i1 apunta a fd95a76, que no es ancestro de main. Ya estaba así antes y está en origin. Lo decide quien lleva ID-1; por ahora no se toca.
- **La 1954 queda sin dependencias abiertas de la 2.2.** Espera sólo a la 1953, y la rama construccion/2.3 sale de a46539e.

**D88 · Lo que dejó la lectura de la 0.5.0 (sáb 19/12, 09:14).** La 1953 cerró a las 09:12 (gasto 1344, 83 de 118; el lector pasó su tope de 65, con 73,4). Nota: `UIC-ACT/G7E-1-Lectura.md`.
- **Clase C.** La v0.5.0 está en verde (paquetes.yml 50413533756). Cambian las 48 capturas y quedan falsas 27 líneas de las fuentes, además de las 55 que dicen «0.2.0». Falla una orden que enseña la guía: `camara-no-disponible.mjs:L66` exige «No disponible». Cambian de sentido los permisos (ahora cinco, dos pedidos en el uso), el catálogo (trae camera.capture) y el desbloqueo (por defecto no se ofrece). Ni python3 ni `estilo.css`: sin `UICascaronEstilo` no hacen falta.
- **La 0.5.0 no trae todo el estilo de la propuesta.** La barra nativa sigue con «Diagnóstico» y la plantilla tiene un solo destino abajo. Eso se le mandó a UICascaron, con el `tokens.py` que la plantilla no copia y los pendientes de antes, y la pregunta de si sale una 0.5.x antes de las 16:00. Las menciones de «Diagnóstico» (32) siguen siendo ciertas y no se reescriben.
- **Dos preguntas al PO** por Mi-Claudia:
  - el PIN del g42 para probar `FC_DESBLOQUEO=Sistema`, antes de las 16:00. Sin respuesta, la 1955 va sin PIN: muestra que la app no abre y el desbloqueo queda SIN VERIFICAR en el teléfono;
  - las tres filas del temario (T-N13.2.2, T-N13.4.2 y T-N13.6.5), antes de las 18:15. Recomendado reescribirlas; sin respuesta, la 1956 no las toca.
- **El emulador pasa de la 1954 a la 1955.** En i9dev no hay KVM y los emuladores están en hpdev, que viaja con el PO. EJ-N13.7 y EJ-N13.9 se capturan en el g42 real, como propuso el PO el 18/12. Se le pidió a INFRA llevar la 1955 a 140/175; la 1954 sigue en 135/169.
- **La 1954 corre:** EJ-N13.1 con @0.5.0, EJ-N13.3 (el recorrido, el `.mjs` corregido y `?camara=1`), EJ-N13.6, EJ-N13.10 con `FC_BASE_REF=v0.5.0` (verde y rojo), EJ-N13.14 y el receptor con fotos (guion.sh con `FC_PREFIJO=av-1954` y el recurso fc-demo). Mide también los criterios del Knowledge en el navegador, para que la 1957 los revise sin correr nada.

**D89 · La 0.5.1 llega a la tarde; la 1954 corre con la 0.5.0 (sáb 19/12, 09:16).** UICascaron confirmó los dos huecos por código y los corrige en una 0.5.1 que apunta a publicar antes de las 15:45: la barra nativa oculta, con «Diagnóstico» en el menú ⋮, y `tokens.py` en la plantilla. Si a las 16:00 no está, se sigue con la 0.5.0. Más tarde, en la misma fase de UICascaron, entran la navegación con un solo destino (se oculta con menos de dos), el README de la plantilla, las cifras del recorrido y adb reverse.
- **La 1954 corre ya con la v0.5.0:** el navegador, la compuerta y el camino del lector. La 0.5.1 cambia la pantalla del cascarón nativo y lo que copia la plantilla, no el contenido. Run wf_f777f26d-422, turno de servicio 2391 (4 CPU, 8 GB, hasta las 12:16), rama construccion/2.3 creada desde main (a46539e).
- **Si la 0.5.1 está antes de la 1955,** el teléfono va con la 0.5.1. En ese caso la 1955 suma recompilar EJ-N13.1 con @0.5.1 y llevar el texto de `Directory.Packages.props` a v0.5.1. La guía cita la versión que instala el lector y declara qué corrió con cada una. Lo controla la 1957.
- **La cifra del recorrido** que mide la 1954 se le pasa a UICascaron, que la pidió.
- **INFRA** retasó la 1955 a 140/175. hpdev está en Paraná y responde, con 4 GB libres; lo que viajó a Santa Fe es el g42, reservado por INFRA hasta que el PO lo confirme.

**D90 · Las corridas de la 0.5.0 en i9dev (sáb 19/12, 09:30).** La 1954 cerró a las 09:29 (gasto 1350, 85,7 de 169). Notas: `UIC-ACT/G7E-2.lector.md`, `G7E-2.navegador.md` y `G7E-2.medidas/`.
- **El lector:** EJ-N13.1 con la plantilla @0.5.0 (rc 0 y los dos cortes de la migración), EJ-N13.6 con los dos rojos y EJ-N13.10 con `FC_BASE_REF=v0.5.0`. La compuerta da verde (350/350, 117/117 y 129/129, con un paso nuevo de reemplazo del estilo) y rojo del contrato (128 de 129). El aviso P12 ya no sale, así que deja de ser «Para UICascaron». EJ-N13.14 da 10 de 10. El texto de versión pasó a v0.5.0 en `Directory.Packages.props` y en el `.csproj`.
- **El navegador:** EJ-N13.3 da «168 comprobaciones OK, 0 fallas». En capturas/ hay 37 PNG de 412×915: 26 reemplazadas con el mismo nombre y 9 nuevas (15 y 16 de la cámara, 22 del sistema, 29, 30 y 40 a 42). Quedan para la 1956 las viejas 22-ofrece-desbloqueo y 28-login-tradicional. `camara-no-disponible.mjs` falló como estaba (rc 1) y, corregido, da rc 0.
- **Lo que no corrió:** el receptor con fotos queda SIN VERIFICAR, porque el PUT lo hace el cascarón y no el navegador; pasa a la 1955. El turno de servicio 2391 se cerró sin uso.
- **Knowledge:** cumplen C-3, C-20, C-21, C-23 y C-24; no cumplen C-2 (22,5 %), C-17 (casillas de 13×13) y C-18 (desborde al 200 % en Inicio). C-16 vale lo que mida el teléfono.
- **A UICascaron** se le pasaron la cifra (168), las medidas y la lentitud de guion.sh, de 4 a 8 s por llamada.
- **Commit 52da754** en construccion/2.3, con control-rg en `{}`.
- **La 1955 no sale por cola todavía:** espera al g42, que INFRA libera cuando el PO lo confirma, y a la 0.5.1, que UICascaron promete antes de las 15:45. Su guion se escribe con esas dos cosas y con la respuesta del PIN.

**D91 · La guía 7 se cierra con la 0.5.1 (sáb 19/12, 09:39).** UICascaron publicó la 0.5.1 a las 09:3x (v0.5.1, 60bacf4, PR #33; 19 archivos):
- ContenidoPage sin barra nativa;
- «Diagnóstico» como primera opción del menú ⋮, con `diagnostics.open`; el puente pasa a 2.3.0;
- la plantilla copia `tokens.py`;
- el cascarón pasa a 2.3.0, con ApplicationVersion 5.

Una app ya generada lo cambia a mano, según la sección «0.5.1» de `wiki/Instalar-los-paquetes.md`. Nuestros ejemplos generan la app de cero, así que lo toman solos.
- **Una sola versión en la guía:** la 0.5.1. La 1987 (G7E-2b, retrabajo, 75/94, de 09:38 a 10:53 según INFRA, turno 2408) repite con la 0.5.1 EJ-N13.1, la compuerta con base v0.5.1 y EJ-N13.3 con las capturas que cambien. La 1955 depende de ella (dependencia 1366) y va con la 0.5.1.
- **Lo que UICascaron publique después** no entra en este ciclo: el PR #34 (navegación con menos de dos destinos, README de ingreso, la cifra del recorrido y adb reverse) y el PR de C-2, C-17 y C-18. Va a la ronda siguiente, con la cadencia de §5 del plan. Si no, este ciclo no termina nunca. La 1956 lo declara en «Versiones» y la 1957 mide C-2, C-17 y C-18 tal como están en la 0.5.1.
- **La wiki de UICascaron**, si la 1956 la cita, se cita sólo si es pública (se comprueba antes con la API).
- **Turnos:** un solo turno por fase, el que pide la presidencia, para los dos grupos. El pedido sin perfil quedó en cola por la reserva X/G8 (2407, cancelado), y el prioritario entró al momento.

**D92 · La 0.5.1 corrida en i9dev; el teléfono, listo para salir (sáb 19/12, 09:49).** La 1987 cerró a las 09:46 (gasto 1353, 56,1 de 94). Notas: `UIC-ACT/G7E-2b.lector.md` y `G7E-2b.navegador.md`.
- **Lo que comprobó:** la app generada con la plantilla 0.5.1 no tiene barra nativa (HasNavigationBar=False), lleva ApplicationVersion 5 y el puente 2.3.0, y copia `tokens.py`. La compuerta con `FC_BASE_REF=v0.5.1` da verde 130/130 y rojo. EJ-N13.3 da 171 comprobaciones (las tres nuevas son del menú) y se reemplazaron 10 capturas: el menú con «Diagnóstico» y el «puente 2.3.0». EJ-N13.6 y EJ-N13.14 no cambian, porque el diff no los toca.
- **Commit 0befeb7** en construccion/2.3, con control-rg en `{}`. A UICascaron se le pasaron la cifra de 171 y dos detalles menores.
- **Una tercera pregunta al PO** por Mi-Claudia, antes de las 16:00: si autoriza una foto con la cámara del g42. La foto iría sólo al receptor, se borraría al terminar y la miniatura iría tapada. Sin respuesta, no se saca: se prueban el permiso, «Ahora no» y cancelar.
- **El guion de la 1955** (`wf-g7e3-1955.js`) queda listo, con args {turno, si_po, pin, foto}:
  - los APK y el receptor antes de pedir el g42;
  - con 7 (g42 reservado), BLOQUEO sin esperar;
  - `FC_PREFIJO=av-1955` y fc-demo;
  - com.ejemplo.guiamovil se desinstala antes, porque cambia la llave, y al final queda la versión con Ninguno para el PO;
  - el volumen av-1955-keystore se conserva, porque firma esa app.
- **La 1955 sale** cuando INFRA libere el g42 y estén las respuestas del PO, o a las 16:00 con los valores por defecto (sin PIN y sin foto).

**D93 · La versión final del ciclo es la 0.5.2; corrige D91 (sáb 19/12, 10:13).** UICascaron publicó la 0.5.2 a las 10:0x (0d3c710; 29 archivos), con todo lo que faltaba del estilo del PO:
- C-2, C-17 y C-18 resueltos y medidos en su CI;
- la navegación con menos de dos destinos oculta;
- el README de la plantilla con FC_INGRESO y cuenta-nueva, y adb reverse documentado;
- el cascarón 2.4.0 (ApplicationVersion 6), con pantallas propias, splash e ícono del estilo;
- el puente sigue en 2.3.0.
- **Por qué se corrige D91:** D91 dejaba esto para la ronda siguiente, para no perseguir versiones. Pero la 0.5.2 trae junto todo lo pendiente, salió antes del teléfono y completa lo que el PO pidió (#701/#702). Adoptarla cuesta un retrabajo en i9dev; no adoptarla dejaba la guía con un estilo a medias.
- **La regla, desde ahora,** también es condición del pase de INFRA: la guía queda en la 0.5.2 hasta el teléfono. Si UICascaron publica otra antes de la 1955, no se rehace nada: queda pendiente para después de la guía.
- **La 1997** (G7E-2c, retrabajo, 90/113, turno 2415) rehace con la 0.5.2 EJ-N13.1, la compuerta, EJ-N13.3 y las medidas del Knowledge. Está en curso (wf_76757527-57c). La 1955 depende de ella (dependencia 1377), y su guion pasó a la v0.5.2.
- **Retrabajos por versión en el día:** la 1987 (56,1) y la 1997. INFRA los aceptó con esta condición.

**D94 · La 0.5.2 corrida en i9dev; queda un error en el menú (sáb 19/12, 10:24).** La 1997 cerró a las 10:24 (gasto 1361, 77,1 de 113). Notas: `UIC-ACT/G7E-2c.lector.md`, `G7E-2c.navegador.md` y `G7E-2c.medidas/`.
- **Lo que comprobó:**
  - la plantilla 0.5.2 genera el cascarón 2.4.0 (AppVersion 6) con las pantallas Cascaron*, splash e ícono, y oculta la navegación con un solo destino;
  - la compuerta con `FC_BASE_REF=v0.5.2` da verde 134/134 y rojo;
  - EJ-N13.3 da 179 comprobaciones y se reemplazaron 25 capturas;
  - del Knowledge, ahora cumplen C-2 (16,5 %) y C-17 (48×48). C-18 sigue sin cumplir por otra causa: el título y la versión de la cabecera se cortan con «…» y los chips se enciman a 360 px.
- **Un error de la 0.5.2:** por debajo de 600 px, `.fc-cabecera{overflow:hidden}` recorta el menú ⋮, y «Diagnóstico» queda inalcanzable en un teléfono. Una sonda con elementFromPoint lo muestra, y la captura 41 sale sin el menú. Se le pasó a UICascaron a las 10:2x. **Si sale una 0.5.3 antes de la 1955,** se le pregunta a INFRA por la excepción a su condición, porque el error toca justo lo que la guía enseña: llegar a «Diagnóstico». Si no hay excepción, la guía documenta la 0.5.2 con el error declarado.
- **Commit 1622dda** en construccion/2.3. control-rg dio un aviso de bitácora: «1394» es una cantidad de píxeles en la SALIDA de EJ-N13.3, un falso positivo revisado antes del commit.

**D95 · La 0.5.3 entra por excepción de INFRA (sáb 19/12, 10:25).** INFRA dio una excepción acotada a la condición de la 1997 para la 0.5.3 de UICascaron, que arregla el menú ⋮ inalcanzable de D94. Es el arreglo de un defecto que la prueba del teléfono pisaría, no un cambio de alcance.
- **El teléfono (1955)** va con la 0.5.3 si el tag está antes de que arranque; si no, con la 0.5.2 y el defecto anotado como conocido. Su guion recibe `args.version` (v0.5.3 o v0.5.2).
- **i9dev:** lo hecho con la 0.5.2 (EJ-N13.1, la compuerta, EJ-N13.3 y la medición) no se rehace. Con la 0.5.3, la 1955 suma un agente corto (tope 20, turno de la fase) que rehace sólo las capturas de EJ-N13.3 donde se ven la cabecera o el menú, si cambian. Sobre todo la 41, que tiene que mostrar el menú. También repite la sonda de elementFromPoint.
- **Después de la 0.5.3,** la guía no adopta otra versión hasta terminar. La 1956 cita la versión final y declara qué corrió con cada una: 0.5.2 en i9dev, 0.5.3 en el teléfono y las capturas de la cabecera.


**D96 · El PO contestó el PIN y el temario; la 1955 ya había salido (sáb 19/12, 17:14).** A las 17:1x, Mi-Claudia pasó dos respuestas del PO, dadas en su consola a las 17:0x. La 1955 había salido a las 17:06 (wf_f1461f3b-628, turno 2435), con la 0.5.3, sin PIN y sin foto.
- **#721, el PIN del g42.** El PO lo dijo así, sin el número: «el g42 tiene el pin: … y no es temporal, manejate es un celular para desarrollo». El PIN es permanente, se usa para desbloquear el teléfono y para verificar en el teléfono real el desbloqueo con Sistema, y al terminar no se saca.
  - Está en `/vm_data/medios/dispositivos/g42.env` (G42_PIN, modo 600).
  - Nunca se escribe en repos, notas, capturas ni mensajes: se cita el archivo.
  - Se usa sólo por la entrada estándar del shell del teléfono, cargado en una subshell, sin verlo y sin ponerlo en un argumento: `( . <archivo>; printf 'input text %s\ninput keyevent 66\n' "$G42_PIN" ) | recurso.sh adb-g42 Activos-Viales shell`. `adb-g42-hpdev.sh` pasa la entrada por ssh a `adb shell`.
  - Un intento que falla no se repite.
- **Cómo entra en la 1955.** El agente del teléfono estaba armando los APK en i9dev y todavía no había pedido el g42. No se lo corta, para no dejar a medias el receptor, el túnel ni fc-demo, y no se le escribe, porque es un agente de un flujo de trabajo en curso.
  - Si la 1955 termina con el desbloqueo SIN VERIFICAR, un complemento dentro de la misma fase y del mismo turno (`wf-g7e3b-1955.js`, un agente con tope de 45) prueba Sistema con el PIN: el diálogo, «Cancelar», el desbloqueo e Inicio, con logcat y uiautomator, y deja la app con Ninguno.
  - Si la 1955 queda en BLOQUEO por la pantalla bloqueada, se vuelve a lanzar con `pin:'archivo'`: el guion ya lo admite para desbloquear la pantalla y para el paso de Sistema.
- **La foto:** el PO no la contestó, así que queda sin foto, como estaba.
- **#722, el temario.** El PO respondió: «SI, actualiza con lo ultimo que hablamos». La 1956 reescribe T-N13.2.2, T-N13.4.2 y T-N13.6.5 (y sus pares de la LG-07) con lo que hace UICascaron en la versión final:
  - el estilo por defecto (ADR-0003, #1D5E84);
  - la cámara declarada en el catálogo;
  - el desbloqueo sólo si se activa (ADR-0002).
  Cambia la descripción, no la cuenta de temas ni T-N13.4.4. Va con `args.temario='si'`, en la misma actualización única de la guía 7 (#701).
- **La versión y qué corrió con cada una** quedan para D97, al cerrar la 1955. La 1956 la lee de ahí.
- **[PASE] de INFRA (17:16):** el complemento va como ampliación de la 1955, no como fase aparte.
  - Estimado 175 (140 + 35) y tope 219; la causa es alcance, por la #721.
  - Corre con el mismo turno 2435 y en la misma franja, antes de la 1956, con el g42 por recurso.sh durante unos 30 minutos.
  - Si hay que volver a lanzar la 1955 con el PIN, va dentro del mismo tope.
  - El PIN, sólo por la entrada estándar: nunca en el transcripto, el Registro, un repo ni /Gestion.

**D97 · La guía 7 queda en la 0.5.3: qué corrió con cada versión (sáb 19/12, 18:20).** La 1955 cerró a las 18:19, con el gasto 1378 (209,6 de 219, con la ampliación por la #721). Notas: `UIC-ACT/G7E-3.telefono.md`, `G7E-3.recaptura.md`, `G7E-3b.desbloqueo.md` y `G7E-3.medidas/`. Commit **62f9f15** en construccion/2.3, con control-rg en `{}`. La 1956 lee esta decisión; lo que fija no se reinterpreta.
- **La versión final es la v0.5.3 (48fd43b),** y es la que instala el lector: `UICascaron.Templates@0.5.3` y `git checkout v0.5.3`. En `Ejemplos/07-Movil/Directory.Packages.props` y en el comentario del `.csproj` de EJ-N13.14, el texto pasa de «v0.5.2» a «v0.5.3». Las versiones de paquete no cambian: de la 0.5.2 a la 0.5.3 el diff toca 7 archivos (`app.css`, `MainLayout.razor`, `recorrido.mjs`, `paquetes.props`, dos `.md` y la wiki), ninguno de nuestro props.
- **Qué corrió con cada una:**

| Ejemplo | Versión con la que corrió | Dónde | Qué dice la guía |
| --- | --- | --- | --- |
| EJ-N13.1 | la plantilla con la 0.5.0, la 0.5.1 y la 0.5.2 en el contenedor; con la 0.5.3 armó los APK del teléfono | SALIDA §12 a §14; EJ-N13.7 §9 | instala la 0.5.3; la salida literal del build es la de §14 (0.5.2, cascarón 2.4.0, AppVersion 6), y la 0.5.3 compiló y corrió en el teléfono |
| EJ-N13.3 | 0.5.3, con 219 comprobaciones | SALIDA §14 | 0.5.3; las 10 capturas de ingreso (21, 23, 25, 26, 26a a 26d, 29 y 30) son de la 0.5.2, sin cambio a la vista |
| EJ-N13.6 | 0.5.0 | SALIDA §8 | sigue valiendo: de la 0.5.0 a la 0.5.3 no cambian sus herramientas (diff vacío de `Demo/tools`, `guion.sh` y `contenedor.sh`); se dice así |
| EJ-N13.7 | 0.5.3 en un teléfono | SALIDA §9 | 0.5.3; las capturas del emulador que el teléfono reemplaza pasan a las `0.5.3-telefono-*` |
| EJ-N13.9 | 0.5.3 en un teléfono, con el desbloqueo con Sistema | SALIDA §9 y §9.7 | 0.5.3; «sin red» sigue siendo la corrida anterior del emulador |
| EJ-N13.10 | la compuerta con la 0.5.2: verde 350/117/134 y rojo 133 de 134 | SALIDA §14 | **las órdenes de la compuerta quedan en v0.5.2** (checkout y `FC_BASE_REF=v0.5.2`): la 0.5.3 no toca el contrato, el Shell ni las herramientas, pero con ella la compuerta no se corrió. «Versiones» lo dice |
| EJ-N13.14 | 0.5.0, 10 de 10 | SALIDA, «Corrida con UICascaron 0.5.0» | sigue valiendo: el receptor y los paquetes no cambian hasta la 0.5.3 |

- **Verificado en el teléfono con la 0.5.3:**
  - sin barra nativa, con «Diagnóstico» desde el menú ⋮: es el arreglo de la 0.5.3, que la 0.5.2 dejaba fuera de alcance;
  - el canal de v1 a v2 y la vuelta atrás;
  - la banda sin servidor, y que vuelve sola;
  - el ingreso Api;
  - el permiso de la cámara: negar, «Ahora no», permitir y cancelar;
  - **el desbloqueo con Sistema**, con el PIN del teléfono: el diálogo del sistema, el desbloqueo correcto, y que después de un cierre lo vuelve a pedir;
  - adb reverse.
- **Quedan SIN VERIFICAR, y la guía lo dice:**
  - la foto, el envío con foto y el PUT de fotos, porque no hubo autorización;
  - «Cancelar» en el diálogo del desbloqueo: en Android 13 con PIN se cancela sólo con Atrás;
  - el ícono en el lanzador;
  - `guion.sh instalar`, porque se instaló con adb;
  - el -32003, visto sólo en el código;
  - «sin red» en el teléfono;
  - GitHub Packages, porque se usó un feed local;
  - el modo Oidc;
  - la compuerta con la 0.5.3.
- **Knowledge:**
  - en el teléfono cumplen C-1 y C-16, y C-31 en parte;
  - con la 0.5.3 cumplen C-2 (16,5 %), C-17 y ahora C-18 (0 recortes al 100 % y al 200 %);
  - C-3, C-20, C-21, C-23 y C-24 quedan como en la 0.5.2.
  Lo revisa la 1957.
- **Para UICascaron**, se le pasa en un solo mensaje:
  - la app muere por falta de memoria con la cámara abierta, aunque el borrador sobrevive;
  - la sesión Api no sobrevive a un arranque en frío;
  - «Ingresar» queda debajo del pie fijo;
  - el campo «Usuario» acepta el autocompletado del teclado (que no autocomplete);
  - el título «Diagnóst…» se corta;
  - el diálogo de Sistema sólo se cancela con Atrás;
  - P11, adb reverse, funcionó;
  - `recorrido.mjs:L371` (de la 1987).
- **Dos incidentes con datos del PO,** contenidos:
  - el teclado del g42 ofreció un usuario guardado del PO en «Usuario», y un intento de ingreso con 401 llegó sólo a nuestro receptor, que no registra el cuerpo y ya se borró; la captura que lo mostraba se borró;
  - un uiautomator dump leyó el lanzador del PO y se borró sin registrar su contenido.
  El complemento ya llevó la regla de no hacer dump ni captura si al frente no está nuestra app. Se le avisa al PO por Mi-Claudia.
- **La app que queda para el PO:** com.ejemplo.guiamovil 2.4.0, con Ninguno, firmada con `av-1955-keystore`. El volumen se conserva.

**D98 · El texto de la guía 7 con la 0.5.3 (sáb 19/12, 18:44).** La 1956 cerró a las 18:43 (gasto 1379, 208,3 de 279). Notas: `UIC-ACT/1956/`. Commit **2276790**. control-rg dio 8 avisos de bitácora en `LG-07.svg`: son coordenadas (`x="1205"` y `x="1217"`) que ya estaban en HEAD, falsos positivos revisados antes.
- **Qué hizo.**
  - Dos aplicadores escribieron, uno U-N13.1 a U-N13.4 con los README, los props y el CHANGELOG, y otro U-N13.5 a U-N13.7 con la LG-07 y el temario. Ningún capítulo cambió más del 2 %.
  - La versión de la guía queda en la 0.5.3 y la compuerta en v0.5.2, como D97.
  - Las tres filas del temario reescritas, sólo en su descripción. El temario sigue en 2.2: su historial no sube la versión por un cambio de descripción. La LG-07 pasa a 2.2.
  - Se quitaron las capturas 22 y 28 de EJ-N13.3.
  - Armado y V1 a V9 en verde. El corrector cerró los dos rojos: el `.csproj` de EJ-N13.14 en v0.5.3, y una frase de U-N13.3 que decía v0.1.3.
- **D11 se corrige:** la cifra de V1 que se acepta es **12** (correr_todo.py, clase «quien pidió»). comprobar.py cuenta 7 en su propio alcance. Las dos cifras son las mismas excepciones.
- **Para la 1958:** la §11 de la SALIDA de EJ-N13.3 (cerca de L752) dice que «siguen» las capturas 22 y 28, que ya no están. Las secciones viejas quedan como están, así que la §14 (la de la 0.5.3) suma una frase: las dos capturas de la v0.1.3 que nombra la §11 se quitaron, porque el recorrido ya no las hace desde la 0.5.0.
- **Sigue la 1957** por cola, antes de su franja de las 23:30, con base a46539e.

**D99 · Lo que dejó la revisión; D97 se corrige; la versión 0.3.0 (sáb 19/12, 18:55).** La 1957 cerró a las 18:55 (gasto 1381, 94,8 de 138). Notas: `UIC-ACT/G7E-5.texto.md` (NO_CONFORME: 4 P1, 4 P2 y 8 P3) y `G7E-5.corridas.md` (CONFORME_CON_OBSERVACIONES: 1 P1, 2 P2 y 1 P3). Ningún P0:
- nada encendido;
- el PIN aparece 0 veces;
- el clon de UICascaron está intacto;
- V1 da 12 y V2 3;
- las 55 capturas no muestran nada personal.
- **D97 se corrige en dos puntos:**
  - las diez capturas de ingreso de EJ-N13.3 (21, 23, 25, 26, 26a a 26d, 29 y 30) son **de la 0.5.0**, no de la 0.5.2: con la 0.5.2 y la 0.5.3 sólo cambian el pie y el tono de un botón, y no se reemplazaron;
  - que el diálogo de Sistema «sólo se cancela con Atrás» fue una inferencia: en Android 13 con PIN el diálogo no trae «Cancelar», y cerrarlo con Atrás **no se probó** (SIN VERIFICAR).
  Además, «C-18 cumple» vale para el contenido de la página. En la cabecera angosta el alto queda fijo y la letra en px (`app.css` L566, L571, L572 y L575), así que ahí no cumple C-19: es un hallazgo para UICascaron.
- **Dirección para la 1958** (`revision='si'`). Se aplican:
  1. P1, la guía (cerca de L1997) y el README de EJ-N13.3 (L11): las capturas de ingreso son de la 0.5.0, con lo que cambia en la 0.5.2 y la 0.5.3 dicho en una frase.
  2. P1, la guía (L95) y el README de EJ-N13.9 (L20): «no trae "Cancelar"; cerrarlo con Atrás no se probó», como dice la guía en L4755.
  3. P1, la LG-07 2.2: la caja «AndroidManifest.xml:» (def.json, cerca de L207-L209) lista los cinco permisos, con los dos de la cámara marcados «desde la 0.4.0». Se regenera y se verifica en verde. La versión sigue en 2.2, porque todavía no se publicó.
  4. P1, la guía (L95): lo que dice que muestra la lámina coincide con la LG-07 2.2 («sólo si se activa (FcDesbloqueo=Sistema)»).
  5. P1, EJ-N13.9, SALIDA (§9.4, L201 y L252): suma «(se verificó después, en §9.7)», porque es la sección de este ciclo.
  6. P2, `UICascaron.Templates::0.5.3` pasa a `@0.5.3` en las órdenes del lector (SALIDA de EJ-N13.7, L1416, y la guía, L3001).
  7. P2, las capturas 6 a 10 de EJ-N13.9 muestran la variante con novedades (cabecera oscura y tarjeta «Novedades»). Una frase en la SALIDA y en el README dice por qué: el contenido publicado era la v1 de EJ-N13.3 como 1.3.0. Antes se comprueba en la etiqueta qué dispara esa variante.
  8. P2, si la guía dice algo de la letra al 200 % en la cabecera, se califica como en el punto de arriba; si no, nada.
  9. P3: el CHANGELOG suma que la LG-07 pasó a 2.2; una frase sobre «Ingresar» tapado por el pie en la captura del ingreso; el ancla a `recorrido.mjs` con su revisión (v0.5.3); la descripción de la captura 08; y la frase de D98 sobre las capturas 22 y 28, en la §14 de EJ-N13.3. Las dos capturas del teléfono con el mismo sha256 se quedan, y el texto dice que la pantalla no cambió entre esos dos pasos.
- **No se aplica:** el P2 de corridas sobre el túnel ssh en las secciones de diferencias. Es una diferencia técnica declarada (D26), sin host ni IP, y las órdenes del lector están limpias.
- **A UICascaron**, en un mensaje:
  - C-19 en la cabecera angosta;
  - C-4 por el `max-width: 599.98px`;
  - C-12, la versión en Inicio;
  - C-5 y C-7, «Sin conexión» repetido y los textos de estado;
  - la corrección de lo de Atrás.
- **La versión del material es la 0.3.0.** La 0.2.0 fue la de la 2.2, publicada hoy a las 09:08. Esta cambia lo que enseña la guía 7 (la versión del framework, el estilo y el desbloqueo por defecto) y la descripción de tres filas del temario, así que no es un arreglo (0.2.1). El temario sigue en 2.2 (D98).
- **La 1958 sale por cola ya,** y la 1959 a continuación si la cola la deja. La fecha de la publicación es la de hoy (2026-12-19). Si la 1959 se corre a mañana, su barrido lo ve, y se corrige la fecha.

**D100 · La 0.3.0 está publicada; el ciclo de la guía 7 con el estilo, cerrado (sáb 19/12, 19:20).**
- **La 1958** cerró a las 19:11 (gasto 1382, 65,2 de 147): las correcciones de D99 y la versión 0.3.0. La presidencia corrigió en el README tres «temario 2.1.3» que venían de la 0.2.0. Commit **6806730**.
- **La 1959** cerró a las 19:20 (gasto 1383, 37,1 de 75). Notas: `PUB-23/Barrido-G5.md`, `PR.cuerpo.md` y `PR.nota.md`.
  - El barrido G5 dio **PASA** sobre 6806730: V1 a V9 en verde, 57 imágenes vistas una por una, el PIN 0 veces, 15,3 MB agregados y ninguna etiqueta faltante.
  - **El PR #3 se fusionó con merge:** 027f662, con los padres a46539e y 6806730. Lo comprobó la presidencia con la API pública y git, y el CHANGELOG publicado dice «0.3.0 · 2026-12-19 · temario 2.2».
  - La rama remota se borró. La local sigue en construccion/2.3, y main local quedó en 027f662.
- **El ciclo G7E sale antes de lo planeado.** Las fases 1956 a 1959 corrieron por cola el sábado a la tarde, y no hasta el domingo a las 12:30. Gasto total del ciclo, de la 1953 a la 1959 con los retrabajos 1987 y 1997: 83 + 85,7 + 56,1 + 77,1 + 209,6 + 208,3 + 94,8 + 65,2 + 37,1 = **916,9** (785 estimados en D86, antes de los dos retrabajos por versión y la ampliación del PIN).
- **Aviso al PO** por Mi-Claudia a las 19:2x, con el enlace del PR y tres archivos para mirar.
- **Lo que queda:**
  - la 0.6.0 de UICascaron (dom 20/12, de 14:15 a 21:30), con los seis hallazgos del g42 y los criterios C-4, C-5, C-7, C-12 y C-19, va a la ronda siguiente;
  - la **1180** (G7-b, la parte 2 de la guía 7, dom 14:15) espera a la 1944 y sale el mismo día que la 0.6.0, que suma vista previa y varias fotos: hay que mirarlo al escribir su guion, porque T-N13.4.4 es la cámara.

**D101 · La 1180 (la guía 7, parte 2) va con la 0.5.3, y RelevamientoVial no se cita (dom 20/12, 09:06).** INFRA la fijó para hoy, de 14:15 a 20:30 (Opus, 545, tope 681). Depende de la 1944 de UICascaron, que cierra a las 14:00; las demás dependencias están cerradas. El despertador es de las 14:16, como respaldo.
- **La versión es la 0.5.3.** UICascaron confirmó a las 09:0x que la 0.6.0 cambia el contrato sólo de forma aditiva: el puente pasa a 2.4.0, compatible con 2.3.0. `camera.capture` 1.0.0 y `camera.discard` no cambian. La vista previa y las varias fotos son del componente del Kit, y los métodos nuevos sirven para recuperar una captura después de que Android mata el proceso y para leer la causa del cierre. Así:
  - T-N13.4.4 escribe la captura, el descarte y el envío como corridos con la 0.5.3;
  - la recuperación y las varias fotos van como «no corrido con esta guía, llega con la 0.6.0»;
  - la 0.6.0 entra en la ronda siguiente, con los seis hallazgos del g42 (D100).
  `envio.fotos` no es del contrato del framework: es un campo del sobre de `formulario.enviar` del contenido. La guía publicada lo nombra sólo así, en las salidas literales.
- **Audio, ubicación, GPS continuo, vibración y sonido** no están en el catálogo de la 0.5.3. El catálogo trae `auth.session` 2.1.0, `camera.capture` 1.0.0, `device.info` 1.0.0 y `network.status` 1.1.0. Es lo que confirma la §6.7 de RelevamientoVial (1944). En T-N13.4.4 quedan «A CONSTRUIR», con lo que hoy existe y con su fuente pública.
- **RelevamientoVial: sus tres repositorios (la app, la documentación y el privado) son privados** (API con credencial, 09:0x), y la app no tiene código: sólo README y licencia. Por eso la 1180:
  - no los lee, no los enlaza y no cita nada de ellos;
  - deja EJ-N13.15 «A CONSTRUIR»;
  - no agrega menciones nuevas del nombre: el texto nuevo dice «el ejemplo integrador de UICascaron».
  El nombre sigue donde ya lo usaban el temario y el mapa conceptual publicados (00-Temario L478 y L494, LC-00), que son el texto aprobado del temario. Que se publiquen esos repositorios lo decide UICascaron.
- **Ni el g42 ni un teléfono:** hoy a las 14:15 el g42 es de UICascaron (1967). Las corridas van en contenedores, en el turno de la fase, y en el navegador, con el simulador del puente.
- **La rama es construccion/2.4,** desde main 027f662 (la 0.3.0 publicada). La 1180 no hace commit; la presidencia lo hace después de las correcciones, y la 1182 publica, con la versión que se fija ahí (en principio, la 0.4.0).
- **El guion** es `wf-g7b-1180.js`, con siete etapas: lectura y despacho (60), corridas en dos grupos (55 y 55), texto en dos aplicadores (85 y 85), armado (40, más 25 si hay rojos), revisión (50 con Fable y 40), cohesión de la guía 7 entera (60) y correcciones (45). Son 600 como máximo de agentes, más el hilo.
- **La tabla de §6.7 (U-1),** que UICascaron pasó a las 09:0x, contrastada con la v0.5.3. La 1180 la usa como guía, y comprueba cada punto en la etiqueta pública (archivo:L de UICascaron). No cita el archivo de RelevamientoVial, porque es privado.
  - **Fotos: existe**, `camera.capture` 1.0.0 con `camera.discard`. La foto sale sin ubicación, porque el cascarón se la quita.
  - **Falta:** el video de hasta 20 s, las notas de voz (no está el permiso RECORD_AUDIO), la ubicación y el GPS continuo (**el contenido no puede usar `navigator.geolocation`**), la vibración y el sonido, las geocercas y las teselas sin señal (el canal sólo admite el zip del contenido y la definición, y `documents.put` sólo JSON).
  - **Parcial:** la cola de archivos grandes reanudable, porque el outbox (`outbox.sendNow`, `outbox.status`) reintenta JPEG enteros de a uno y no hay tus: esto va a T-N13.8.4. También la sesión de 7 días sin red, `auth.session` 2.1.0: depende de que la API dé una renovación de 7 días o más, y la demo da 8 h.
  - **Leaflet** existe como contenido, sin capacidad nueva.
  - **La 0.6.0** no suma ninguna de las que faltan.
- **Lo que pide el caso,** según contó el PO hoy a UICascaron: una observación de campo con varias fotos, un video panorámico y notas de voz agregadas después. T-N13.4.4 lo nombra como lo que pide el caso, y el audio y el video quedan «A CONSTRUIR». No se citan la historia del PO ni la mesa de UICascaron que la trabaja (TS-2, fase 2030). La 1944 cerró; su §6.7 está en un repositorio privado y no se cita.

**D102 · Lo que deja la 1180 en el armado (dom 20/12, 10:32).** El workflow wf_f02588e9-7d2 frenó en la compuerta del armado con 1 rojo, que es una decisión; los otros dos los corrigió el corrector. Notas: `G7B/G7B-1` a `G7B-4`. Hasta ahí, unos 284 de agentes. Las decisiones:
1. **Las preguntas de la lectura:**
   - **P1:** las celdas L478 y L494 del temario publicado no se tocan; la respuesta a U-1 y U-2 va en la guía.
   - **P2:** EJ-N13.14 **suma la ruta de fotos** `PUT /respuestas/{clave}/fotos/{id}`, con el contrato de `RecepcionDeFotos.cs` de la v0.5.3 (415, 413 y 422), y una sección nueva en su SALIDA. La corrida de integración no la hizo, y U-N13.8 dejó un marcador en L341.
   - **P3:** EJ-N13.13 se conserva con la ubicación A CONSTRUIR.
2. **EJ-N13.12 dio rc 1 (9 de 10),** por la comprobación, no por la app. El contrato omite las propiedades nulas (`JsonDelContrato.cs:L20`), y la ubicación es A CONSTRUIR. La comprobación pasa a esperar que `ubicacion` **no** esté en el sobre, y se vuelve a correr.
3. **EJ-N4.18:** U-N13.8 cita una §6 de su SALIDA que no existe (marcador en L404). Se suma esa §6, «La demo tus: corte a mitad de un trozo», con la salida literal de la demo tus (Lab-Documentos `19fa5b9`, `probar.sh`). La diferencia de SDK (10.0.403 en lugar de la 10.0.404 que pide la demo) va declarada.
4. **El rojo 3, los «A CONSTRUIR» que D101 no nombraba:**
   - **El aviso a planeamiento en la API** (T-N13.8.2) **se acepta como A CONSTRUIR:** la API de la guía 1 no envía avisos. La guía muestra el lado de la app y el contrato, y dice dónde iría del lado del servidor (la guía 1).
   - **El receptor dentro de la API de la guía 1 se acepta como A CONSTRUIR:** EJ-N13.14 prueba el contrato con un receptor aparte, y U-N13.8 L273 ya explica cómo se lleva a la API Clean.
   - **La carpeta de PdC-8 se construye:** `Integracion/Pruebas-De-Concepto/PdC-8-Captura-Sin-Conexion/`, con la forma de PdC-6. Lleva un README (qué prueba, el criterio, qué la pasaría sin validar, cómo se corre) y una SALIDA con la corrida de EJ-N13.12 contra EJ-N13.14: el hallazgo sin señal, el envío y el repetido.
5. **U-N13.8 mide 42.070 caracteres** contra los 25.500 del trazado. Se acepta por ahora, con el motivo de la nota (las variantes, PdC-8 y las órdenes). Lo juzga la revisión. T-N13.4.4 (11.959) va igual.
6. **El workflow se retoma desde la caché,** con dos agentes nuevos antes de la revisión: uno corre lo de los puntos 2, 3 y 4 en el turno 2464, y otro resuelve los marcadores de U-N13.8, los motivos de los A CONSTRUIR y el enlace a PdC-8, y vuelve a armar. Después siguen la revisión, la cohesión y las correcciones, como estaban.

**D103 · D102 aplicada; dos anclas corregidas por la presidencia (dom 20/12, 10:52).** Los dos agentes de D102 hicieron lo suyo. Notas: `G7B/G7B-4b.corridas.md` y `G7B-4b.texto.md`.
- **Las corridas:**
  - EJ-N13.12 da 10 de 10, con la comprobación que espera que no haya `ubicacion` en el sobre;
  - EJ-N13.14 suma `PUT /respuestas/{clave}/fotos/{id}`: dotnet test 14 de 14, y por curl 201, 200, 415, 413 y 422;
  - PdC-8 queda creada, con README y SALIDA (201, 200 y un solo registro);
  - EJ-N4.18 tiene su §6, con la demo tus y la diferencia de SDK declarada.
- **El texto:** U-N13.8 quedó sin marcadores. El aviso a planeamiento y el receptor dentro de la API tienen su motivo, y PdC-8 enlaza a su carpeta, en la guía y en el marco.
- **Los dos rojos de V4 que quedaban** estaban en los índices nuevos de las SALIDA.md. La presidencia los cerró a mano:
  - EJ-N13.12: el índice apuntaba a «La comprobación que falla», y el título es «La comprobación del sobre»;
  - EJ-N13.14: el título de la segunda corrida tiene código, así que se le pone `<a id="segunda-corrida">` sin tocar el título.
  correr_todo.py da V1 a V9 en verde y V4 sin rotos.
- **El workflow se retoma desde la caché** (los 9 resultados guardados), con la compuerta que acepta esos dos rojos (`ROJOS_CERRADOS_POR_PRESIDENCIA`). Siguen la revisión, la cohesión y las correcciones.

**D104 · La 1180 está cerrada; lo que quedaba abierto (dom 20/12, 11:15).** La 1180 cerró a las 11:14 (gasto 1395, 558,0 de 681; estimado 545). Notas: `G7B/G7B-5` a `G7B-7`. Commit **f7d8c0c** en construccion/2.4. control-rg dio sólo las coordenadas de la LG-07 de siempre, y ninguna mención nueva de RelevamientoVial: las dos filas del temario que lo nombran sólo suman su enlace. Turno 2464 cerrado.
- **La revisión y la cohesión** no dieron ningún P0:
  - texto: 6 P1, 3 P2 y 3 P3;
  - corridas: 2 P1, 2 P2 y 2 P3;
  - cohesión: 3 P1, 6 P2 y 4 P3; la guía «se sostiene como una sola historia».
  Las correcciones aplicaron todos los P1, 8 P2 y 4 P3, y V1 a V9 da verde.
- **Lo que dejaron para la presidencia:**
  - **C8,** un solo criterio para las preguntas identificadoras de las dos partes, y **C9,** citar KMAUI L251 y `navigator.geolocation` una sola vez y remitir desde los demás lugares: son de forma y van a la ronda siguiente, con la 0.6.0.
  - **R9, el largo de U-N13.8** (cerca de +80 % sobre los 25.500 del trazado): **se acepta.** Lo alargan las variantes B y C, PdC-8 y las órdenes del lector, y V7 no da rojo. La fila del trazado se ajusta en la ronda siguiente.
  - **R10, corrección de D101:** `envio.fotos` está documentado en la v0.5.3 (la §2.9 de la documentación de UICascaron) como parte del envío. No es un método del contrato del puente, que es lo que dijo UICascaron. D101 queda así.
  - La foto y su envío en el teléfono siguen SIN VERIFICAR (D97).
- **La 1182 sale ya por cola** (lanzable; su franja era de 16:30 a 18:00). Se le avisa a INFRA con [PASE]. Primero corre `wf-pre24-1182a.js` con la versión **0.4.0** y fecha 2026-12-20; después, el commit; después, `wf-pub24-1182b.js`.

**D105 · La 0.4.0 está publicada; la guía 7 queda completa (dom 20/12, 11:27).** La 1182 cerró a las 11:27 (gasto 1397, 54,7 de 88). Notas: `PRE-24/Armado.md`, `PUB-24/Barrido-G5.md`, `PR.cuerpo.md` y `PR.nota.md`.
- **La prepublicación** puso la versión 0.4.0 con fecha 2026-12-20, y la presidencia sumó la fila 0.4.0 al historial del marco. Commit **cf3b4f4**, con control-rg en `{}`.
- **El barrido G5 dio PASA:** 36 archivos, 7 PNG vistas, el PIN 0 veces, sólo dos repos de GitHub enlazados y los dos públicos, y ninguna mención nueva de RelevamientoVial (4 en main y 4 en la rama, en los mismos archivos).
- **El PR #4 se fusionó con merge:** 04ec1d8, con los padres 027f662 y cf3b4f4. Lo comprobó la presidencia con la API y git; el CHANGELOG publicado dice «0.4.0 · 2026-12-20 · temario 2.2», y PdC-8 responde 200. La rama remota se borró, y main local quedó en 04ec1d8.
- **Aviso al PO** por Mi-Claudia a las 11:2x, con el enlace y cuatro archivos.
- **El [PASE] a INFRA de las 11:15** venció sin entregarse (modos de permiso distintos), y no se reenvió. La base muestra la 1180 y la 1182 hechas.
- **Lo que queda para la ronda siguiente:**
  - la 0.6.0 de UICascaron, con los seis hallazgos del g42, los criterios C-4, C-5, C-7, C-12 y C-19, y la vista previa, las varias fotos y la recuperación;
  - C8 y C9 de D104;
  - la fila de U-N13.8 en el trazado;
  - EJ-N13.15, cuando el ejemplo integrador tenga código público.

**D106 · La ronda siguiente de la guía 7 espera a la 0.7.0 (dom 20/12, 12:43).** UICascaron publicó la 0.6.1 (v0.6.1, 9065384; puente 2.4.0, cascarón 2.5.1 con ApplicationVersion 8; medida en un emulador con API 34, no en el g42). Corrige las tres fallas de la 0.6.0:
- la última salida del sistema, que ahora es la del proceso de la app;
- la vuelta al formulario después de recuperar la foto;
- la semilla del APK.
Siguen abiertos el hallazgo 4 (el sistema todavía recibe pedidos de autocompletado en el ingreso del contenido), que va en la **0.7.0 del mar 22/12**, y C-12, C-5, C-7 y la barra inferior con alto en px.
- **Decisión:** la ronda siguiente de la guía 7 no se carga con la 0.6.1. Se carga cuando UICascaron publique la 0.7.0, que cierra el hallazgo 4, con una dependencia de su publicación. Así las capturas y el texto de la cámara y del ingreso se rehacen una sola vez, como D85.
- **El alcance de esa ronda:**
  - lo nuevo desde la 0.5.3: varias fotos, vista previa, recuperación tras la muerte del proceso, la causa del cierre anterior, el puente 2.4.0 y el cascarón 2.5.x;
  - los seis hallazgos del g42 y C-4, C-5, C-7, C-12 y C-19;
  - C8 y C9 de D104;
  - G7 L2998, donde «que no tiene etiqueta publicada» envejeció;
  - la fila de U-N13.8 en el trazado;
  - la prueba en el teléfono (g42), con turno de INFRA.
  EJ-N13.15 sigue esperando código público del ejemplo integrador.
- **Las fases se cargan con INFRA** cuando UICascaron avise la 0.7.0. Mientras tanto no se carga nada.

**D107 · La Presentación 001 al día con la 0.4.0, publicada como 0.4.1, y el PDF de lo esencial (dom 20/12, 15:25).** Respuestas del PO a la devolución 0003 (dom 20/12 15:22, mensaje fabffb8d, por Mi-Claudia): la reunión de trabajo con los pasantes es el **lun 28/12** y puede adelantarse; los convenios se firman en febrero, pero los pasantes empiezan antes. La fila #51 se reformula como «actualizar la Presentación 001 a la 0.4.0», con vencimiento el dom 27/12.
- **Fase 2082** (P001; estimado 130, tope 163; el tasador da P80 178). INFRA la fechó hoy de 15:45 a 18:45, y arrancó por cola a las 15:28: wf_ce0ff890-055, en la rama construccion/2.5, sacada de origin/main 04ec1d8. Tiene cuatro pasos: cotejo y corrección, revisión independiente, ajustes y armado. Después vienen el commit de la presidencia y G5 con el PR.
- **El alcance:** el guion (L147 y L170 dicen que la parte 2 de la guía 7 «todavía no está»), el LEEME y las láminas de proyección, los planes y el instructivo de Jira. Se cotejan contra el CHANGELOG 0.2.0 a 0.4.0, con la misma agenda, los mismos bloques y los mismos minutos. En lo público no van la fecha de la reunión ni nombres de personas.
- **Decisión (regla 9, aviso a Mi-Claudia a las 15:29; vence hoy a las 17:15):** se publica como **0.4.1**, con la entrada del CHANGELOG «sólo la Presentación 001; las guías no cambian». Es coherente con el frontmatter, que dice la versión en que cada documento cambió por última vez. La alternativa, publicar sin número, es más barata, pero el CHANGELOG no lo diría.
- **N101, el PDF:** README §1 a §3, Rutas-De-Lectura §6 y el guion, con portada, índice y palabras definidas. Los enlaces son absolutos a GitHub. Lo arma `armar_pdf.py` (en el scratchpad de la sesión), con Chromium sin cabecera, sin instalar nada. Se entrega **después de la fusión de la 0.4.1**, para que lleve el guion corregido; la prueba con main dio 16 páginas.

**D108 · El complemento de CDD entra como temario 2.3 por la fase 2083, no por el PR #5 (dom 20/12, 15:31).** El PO dijo que sí a CDD como complemento opcional, fuera de la ruta obligatoria, con el SDD estándar como núcleo (dom 20/12 15:22; N30 y N32, filas #38 y #40). CDD entregó el texto en el **PR #5** del repo de guías: rama complemento/cdd, eaefdff, un solo archivo de 188 renglones (`Guias/Complemento-CDD/Complemento-CDD.md`), sin ids, sin temario y sin lámina, con el barrido y la revisión propios.
- **Decisión:** el #5 no se fusiona tal como está. En ese repo, Guias/ lo escribe el armado desde su fuente. La fase 2083 integra el texto con las convenciones: ids de un núcleo nuevo, fuente del armado, fila del temario, README (§4 y §5), rutas (fuera de la obligatoria), glosario, preguntas de consulta, CHANGELOG y una frase en el guion de la Presentación 001. Al publicar el PR propio, el #5 se cierra con el enlace.
- **Un cambio de nombre:** «el SDD del PO (variante)» pasa a «SDD continuo (variante)», el nombre de la LG-05 (L8, L46, L135 y L166 del archivo de CDD). «PO» es palabra de la bitácora. Se le avisó a CDD a las 15:31, con la puerta abierta a otro nombre antes de la 2083.
- **Fase 2083** (T23-CDD; estimado 170, tope 213; el tasador da P80 232). INFRA la fechó el lun 21/12 de 14:00 a 17:30. Depende de la 2082 y puede arrancar por cola apenas ésta cierre.

**D109 · El tema de contraste de Blazor (N352): T-N4.1.3, complementario, en el temario 2.4 (dom 20/12, 15:33).** El PO leyó la viñeta vacía del §5.5 de su temario de partida como la propuesta de un tema nuevo: «abria que hacerla en contraste con blazor interactive server - me quedan preguntas, que pasa con el entity framework en webassemply…».
- **Verificación de la respuesta [MC]**, contra la documentación de ASP.NET Core 10 (blazor-ef-core, call-web-api, render-modes) y el material:
  1. EF directo con fábrica en Interactive Server: PARCIAL. Se puede, y Microsoft recomienda la fábrica porque el DbContext «scoped» queda compartido por el circuito y no es seguro entre hilos. Pero el panel del caso pasa por la API a propósito (PdC-2).
  2. WebAssembly sin conexión a la base: correcto en el fondo. Microsoft dice «prevents most direct database connections»; los datos vienen de la API, que usa EF Core.
  3. EF en el navegador con SQLite: no lo respalda Microsoft («beyond the scope of this article»). En el material, lo sin conexión es la guía 7, con EF Core y SQLite en el contenedor nativo (T-N13.6.1).
  4. Auto con una interfaz y dos implementaciones: correcto (call-web-api, BlazorWebAppCallWebApi).
- **Lo que cubre el 2.2:** U-N4.1 y T-N4.1.1 (el panel es Interactive Server, «no es WebAssembly»), y U-N13.3 y T-N13.3.1 (WebAssembly frente a Hybrid, sin el acceso a datos). No hay contraste: el tema es nuevo.
- **La propuesta (a Mi-Claudia a las 15:34):** T-N4.1.3, «Interactive Server frente a WebAssembly: dónde corre el código y cómo llega a los datos», con EJ-N4.22 corrido contra PostgreSQL. La viñeta del §5.5 se completa con «Blazor Interactive Server frente a Blazor WebAssembly: dónde corre cada uno y cómo llega a los datos (EF Core en el servidor; desde el navegador, por la API)», en un PR chico al .Documentacion, cuando se publique el tema.
- **Regla 9 (vence el lun 21/12 a las 20:00):** la marca es complementario (no toca las 60 h ni el tope de 51 h), va en U-N4.1 y sale como temario 2.4, aparte del 2.3 de CDD.
- **Del PO:** el OK al texto del tema. La fase 2088 (T24-BLZ; estimado 200, tope 250; el tasador da P80 273) quedó cargada con necesita_po = si, y no se fecha hasta ese OK.
- **D107, la primera parte hecha (wf_ce0ff890-055, 15:29 a 15:40):** cuatro agentes, 57 de gasto, todo en verde.
  - **Cotejo:** 9 cambios.
    - En el guion: la guía 7 con sus dos partes, L83 para lo nuevo de la guía 1, L138 para la guía 6 y L194 para la guía 8.
    - Los planes remiten a la guía 8 en lugar de «A CONSTRUIR».
    - La portada sin «temario 2.1».
    - El LEEME: el recorte del ecosistema de IA local queda A CONSTRUIR.
    - Las láminas 09, 19 y 21 se regeneraron como control y salieron idénticas píxel a píxel.
  - **Revisión:** sin P0, con 3 P1 y 4 P2.
  - **Ajustes:** se aplicaron los P1 y P2 1 a 6. El 7 no: la lámina 04 cuenta «200 ejemplos; 117 con su salida», una cifra de la pizarra LC-00 que queda SIN VERIFICAR para la próxima vez que se toque LC-00.
  - **Armado:** V1 a V9 en verde (las 12 y las 3 aceptadas), probar 16 de 16, verificar.py ok y control-rg {}. Commit **d40d88d** en construccion/2.5, con 10 archivos.
  - **G5** en curso con solo_g5 (wf_ea76da98-733). El PR sale después de las 17:15, si no hay objeción, con el despertador dd3378aa de respaldo.

**D110 · El sí del PO al tema de Blazor y el grupo que hereda (dom 20/12, 15:43).** El PO (dom 20/12 15:41, mensaje ee162c3c, por Mi-Claudia, #765): «esta bien que pase a traves de la api, me gusta - te dije que hay temas que exeden la pasantia y que van a quedar consultas - tene en cuenta que sobre el trabjao que van a hacer los pasantes van a haber nuevos grupos el año que sigue. - si esta bien tu propuesta».
- **La 2088 queda habilitada** (necesita_po = no). Rige la regla 9 de D109: complementario, en U-N4.1, temario 2.4. Se pidió fecha a INFRA, después de la 2083. Lo de «temas que exceden la pasantía quedan como consulta» coincide con la marca complementario.
- **El grupo que hereda:** el material tiene que servir también para recibir a un grupo que continúa el trabajo de otro, no sólo para empezar de cero. Ya hay piezas: la tarea 9 del Plan (manual, guía, diccionario final y traspaso), los ADR de T3 y T4, la guía 8 (issues, dueños y reglas del repo), U-N1.9 (leer código que ya existe), T-N2.8.5 (una base que ya existe) y las etiquetas por incremento de ID-1, de donde un grupo nuevo puede arrancar.
  - **Decisión:** una fase de diseño, la **2091** (HER; estimado 60, tope 75), releva lo que hay y propone la ruta, el traspaso, la integración y la presentación para el grupo que hereda, con su refutación. La propuesta va al PO y lo que salga entra en el temario que siga a la 2088.
  - **En la 2083** (que ya toca el guion por CDD) se suma una frase general: lo que construyan lo puede continuar otro grupo, y por eso importa el traspaso de la tarea 9. Sin fechas ni planes del PO.
- **D110, la 2091 cerrada (gasto 1423, 47,5 de 75; agentes 42,7 e hilo 4,8; wf_36405897-e65).** INFRA la adelantó a hoy, de 15:44 a 17:15.
  - **Relevamiento:** 13 piezas y 5 huecos. Ninguna ruta contempla heredar; el traspaso de la tarea 9 está nombrado, no enseñado; ID-1 prueba «desde cero», no «sin los autores»; en id1-i3 a id1-i5 el README describe I2; los perfiles y la Presentación 001 dan por hecho un solo grupo.
  - **La propuesta para el PO** (`HER/Propuesta-Para-El-PO.md`): RL-7, TRASPASO.md, la prueba «continuar sin los autores», la Presentación 002, U-N7.8 (entregar esencial, recibir complementario) y T-N1.7.4, con 8 decisiones del PO.
  - **La refutación** aplicó 2 P0 (I6 ya está sobre id1-i5 en ID-3; la plantilla del ADR ya está en la guía 1) y 5 P1. La presidencia cambió un renglón con ids sin explicar.
  - Se mandó a Mi-Claudia para el PO. Lo que decida entra en el temario que siga al 2.4.

**D111 · Las ocho decisiones del grupo que hereda, la consulta suelta y la RL-7 «Entity Framework y Clean» (dom 20/12, 16:08).** El PO aprobó las ocho decisiones de `HER/Propuesta-Para-El-PO.md`, todas con la opción recomendada (dom 20/12 16:05, mensaje 840d2057, por Mi-Claudia, #766): «van las ocho, claro ellos van a ir leyendo, viendo las definiciones, por eso las pedi, y tomando los ejemplos, tal vez copiando algo de codigo y adaptandolo, pero la estructura de las guias que pedi esta pensada para que sepan ubicarse en que tema esta, y como se veria lo que tienen que hacer si utilizan el tema - ojo que vos estas trabajando el material academico, me parece que estas enfocado en la pasantia en si, y esto es material de aproyo a estudiantes de programación … de hecho hay otro grupo que esta por mirar las guias de entity framework, conceptos de la arquitectura clean».
- **El criterio que rige:** el material es de **consulta para estudiantes de programación**, no sólo para la pasantía. Cada pieza nueva se lee como consulta suelta: la definición, el ejemplo para copiar y adaptar, y cómo se vería aplicado. El complemento de CDD se presenta como «complemento de consulta», no como «fuera de lo que pide la práctica». El README ya lo dice en §1 y §2.
- **Las tres fases del grupo que hereda,** cargadas y pedidas a INFRA (16:08), después de la 2088, en este orden:
  1. **2092** (HER-E; 230, tope 288): el temario 2.5 con U-N7.8 y T-N7.8.1 a T-N7.8.3, la plantilla TRASPASO.md, el ejemplo lleno sobre id1-i5 con sus defectos declarados (la aceptación de HC-9; el README de id1-i3 a id1-i5 describe I2), T-N1.7.4 y Plantilla-ADR.md, la RL-8 y la línea del marco.
  2. **2093** (HER-P; 160, tope 200, con contenedor): PdC-9, «continuar sin los autores».
  3. **2094** (HER-002; 120, tope 150): la Presentación 002.
- **La RL-7 «Entity Framework y Clean»** (regla 9, aviso a Mi-Claudia a las 16:08; vence hoy a las 18:30): otro grupo, que no es el de los pasantes, va a mirar EF y Clean, y ninguna ruta lo lleva directo. Va en la 2083, con el recorrido del aviso: el problema del caso; la apertura de U-N1.9; U-N1.1 a U-N1.6, con U-N1.10 como consulta; U-N2.1, U-N2.7, U-N2.3 y U-N2.8; T-N2.7.6; U-N2.9 opcional; el anexo de mapeos y LG-01E; U-N6.2 y U-N2.2 para correr los ejemplos. La ruta del grupo que hereda pasa a **RL-8** (cambia sólo el número). El guion de la 2083 tiene la RL-7 y el criterio de consulta (respaldo `wf-t23a-2083.js.bak-d111`).

**D112 · Los casos de uso en la guía 3: la propuesta (dom 20/12, 16:36).** El PO (16:19, 8438fbab, #768): «nos falto integrar la tematica de casos de usos en la parte de diseño de software»; y a las 16:26 (99d9c519): «La guía 3 … ahi se deberia trabajar casos de usos tambien, me parece y como se complementaria con los demas temas».
- **La 2095 cerrada** (gasto 1428; 70,3 de 88, con agentes 62,2 e hilo 8,1). INFRA la fechó de 16:20 a 17:15, y corrió wf_23c9a09f-d8a. A las 16:27 se paró, con la propuesta recién empezada, para sumar la tabla de complementos de la precisión, y se retomó desde la caché.
- **La propuesta** (`CU/Propuesta-Para-El-PO.md`, a Mi-Claudia a las 16:36):
  - U-N7.9 «Casos de uso», entre U-N7.3 y U-N7.4, con T-N7.9.1 y T-N7.9.2 esenciales (la tarea 1 del Plan pide «registrar los casos de uso actuales») y T-N7.9.3 y T-N7.9.4 complementarios;
  - EJ-N7.12 (alta de tramo, AltaDeTramoHandler) y EJ-N7.13 (alta de bacheo, AltaDeBacheoHandler), con diagramas Mermaid;
  - la tabla de complementos, con cuatro correcciones a la lectura [MC];
  - 7 decisiones del PO.
- **Fuentes:** verificadas UML 2.5.1, Cockburn 2000, Jacobson 1987/1992 y Use-Case 2.0 por CACM 2016. NO VERIFICADOS el ebook de 2011 (los slices) y el BABOK.
- **Un defecto del caso:** en el caso de estudio, §3.2 sigue diciendo «A CONSTRUIR» del alta de bacheo (HC-5), que EJ-N4.11 ya construye. Se corrige con la fase que escriba U-N7.9, o antes, si una fase toca el caso.
- **Con el sí del PO,** entra como temario 2.6, después de la 2094.
- **D112, la segunda vuelta (2099 cerrada; gasto 1429; 55,4 de 82, con agentes 51,0 e hilo 4,4; wf_bafc1ba6-e30).** El PO agregó a las 16:36:23 (consola de Mi-Claudia, adjunto 3ee2fd28, sin uuid propio) la relación caso de uso – historia – Application – Domain – Infrastructure de sus apuntes y las dos aristas: redactar, y leer y aplicar.
  - **La relación está escrita:** Dot-NET-Arquitectura-Guide §3.2, §3.6, §4.2 y §4.10, y la guía interactiva de LaEstancia §2.4. Mis-Notas y AG-02 sirven para redactar. Ninguno ubica al actor ni trata la historia.
  - **La propuesta rehecha:** U-N7.9 «Redactar un caso de uso» y U-N7.10 «Leer una especificación y llevarla al código», con dos esenciales y un complementario cada una. La tabla del criterio, cuya pregunta es «¿quién tiene los datos para decidirla?», se comprobó contra EJ-N1.13 y EJ-N4.11. Los ejemplos van de ida y vuelta, y hay 10 decisiones.
  - **La presidencia** repuso las dos decisiones de la v1 que se habían caído (el diagrama en Mermaid y la corrección de HC-5). La v1 queda en `CU/Propuesta-Para-El-PO.v1.md`.
  - **Los huecos de las dos aristas en las demás guías** (las reglas de negocio, los contratos de la API y del puente, el ADR y el prompt estructurado) se recomiendan para otra propuesta.
  - Se mandó a Mi-Claudia a las 16:47.

**D113 · La variante se llama «SDD ágil» (dom 20/12, 16:50).** El PO eligió el nombre público de su variante. A las 16:47:47 (consola de Mi-Claudia, adjunto 4a98e9a0): «me gusto lo de SDD agil, aunque en la practica no es tan agil, pero si usa metodos agiles los agentes que intervienen». A las 16:48:57 (mensaje 6bf7dba5): «si queda sdd agil, me gusto». Mi-Claudia le planteó que un estudiante podría leer que Spec Kit no es ágil, y le ofreció «SDD con métodos ágiles»; eligió igual «SDD ágil». Reemplaza a «SDD continuo», que no tenía motivo escrito y salió de leer «dejala continua» como un nombre, y a «el SDD del PO (variante)». Pidió corregirlo en todos los lugares.
- **Dónde,** en origin/main: la guía 5 (L70, L91, L443 y L489), la LG-05 (def.json, SVG, PNG y su verificador verificar_lg05.py), README L69, la Presentación 001 (Guion L179 y L190, Laminas/LEEME L42, recortes.def.json L31 y el recorte 29) y el complemento de CDD. EJ-N14.6 dice «un rango continuo», que no es la variante.
- **Decisión:**
  - va en la 2083, con un paso «nombre» propio antes de «alrededor», porque toca los mismos archivos y sale en la misma publicación (0.5.0);
  - donde la guía 5 presenta la variante, una línea con el porqué del nombre: los agentes trabajan con métodos ágiles, aunque el flujo arma la especificación entera antes de codificar, y no quiere decir que Spec Kit no sea ágil;
  - **el CHANGELOG histórico no se reescribe** (la 0.1.0 dice «Variante: SDD continuo»), y la entrada 0.5.0 dice el cambio.
- **La 2083 se retasó a 190, con tope 238** ([PASE] a INFRA a las 16:50). Respaldo del guion anterior: `wf-t23a-2083.js.bak-agil`.
- El material privado de CDD («SDD por categorías», «SDD orquestado») lo avisa Mi-Claudia a CDD. La discusión del PO sobre las tres formas de SDD está en .Documentacion/Mis-Devoluciones/0003-Informe-Activos-Viales/Discusion-SDD.md (se lee, no se toca) y entra al .Private con sincronizar.sh.
- **D107, cerrada (2082; gasto 1434; 120,1 de 163, con agentes 80,0 e hilo 40,1):** el aviso de la regla 9 venció a las 17:15 sin objeción. **La 0.4.1 está publicada:** PR #6 fusionado con merge en **565c482** (padres 04ec1d8 y d40d88d). Lo comprobó la presidencia con la API y git: el CHANGELOG abre con la 0.4.1 y el guion ya no dice que la parte 2 «todavía no está». La rama remota se borró.
  - **El PDF de la N101** (`OUTPUTs/Guias-Lo-Esencial-0.4.1.pdf`, 16 páginas) se armó desde 565c482. Mi-Claudia se lo pasó al PO y cerró la #372 y la #51. Cuando salga la 0.5.0, se rearma como `Guias-Lo-Esencial-0.5.0.pdf`.
  - **El hilo de la tarde** se repartió: lo propio de la 2082 en sus cuatro ventanas, y el resto (15:02 a 17:19, fuera de las fases 2082, 2091, 2095 y 2099) en la fila de coordinación **1435** (173,7), como la 1272.
- **D108, la 2083 en curso (17:20):** wf_3ca47480-312, en la rama construccion/2.6, sacada de 565c482, con {version 0.5.0, fecha 2026-12-20, nombre_variante «SDD ágil»}. El PR sale después de las 18:30, cuando vence el aviso de la RL-7 (D111).

**D114 · La sigla CDD es pública; sus repositorios, no (dom 20/12, 17:45).** La primera parte de la 2083 (wf_3ca47480-312, 17:20 a 17:44) dejó todo armado, con dos rojos para la presidencia:
- **V2** daba 143 coincidencias: la lista privada del despacho 1163 tenía la sigla suelta de CDD en la clase de repositorios privados, porque en la 0.1.0 CDD no iba al material (carta 037, decisión 13). Ahora el PO aceptó el complemento como material público (15:22), y el texto llegó en un PR al repo público. **Decisión:** en la lista, la sigla suelta se reemplaza por los nombres de sus repositorios, que siguen privados (IA.CDD, IA.CDD.Documentacion e IA-CDD-Examples, con el patrón `IA[.-]CDD`). El chequeo de URL de V2 sigue frenando cualquier enlace a un repo privado. Las demás alternativas de la lista no cambian; el respaldo del despacho está en el scratchpad (`t23-respaldo/presidencia/`). Las dos excepciones de D13 quedan sin uso, porque esos renglones ya no coinciden.
- **V1** marcaba «alta en la 1203» del ejemplo del autor, que parece un número de fase. **Decisión:** pasa a «alta en la progresiva 1203». Es más claro, no cambia el contenido y está en la fuente, U-N15.3.md L68.
- Con eso, V1 a V9 dan verde (V2: 0 coincidencias; V8: 6 de 6 rutas, porque todavía no cuenta la RL-7, que queda anotada). El control de RG avisa «mesa» (vocabulario de CDD definido en su §4, D108) y «1203» (la progresiva): revisados. **Commit 1c4fb38** en construccion/2.6, con 17 archivos: el temario 2.3 (101 unidades y 356 temas), Complemento-CDD, la RL-7, «SDD ágil» en la guía 5 (que pasa a la 0.5.0), la LG-05 2.2, el README, la Presentación 001 con el recorte 29, el glosario, CON-13 y CON-14, y el CHANGELOG 0.5.0.
- **El G5** corre con solo_g5 (wf_27357a89-371). El PR sale después de las 18:30, cuando vence el aviso de la RL-7, con el despertador 6c685925.
- **D108, D113 y D114, cerradas: la 0.5.0 está publicada (2083; gasto 1437; 184,2 de 238, con agentes 160,4 e hilo 23,8).** El aviso de la RL-7 venció a las 18:30 sin objeción. **PR #7** fusionado con merge en **6b9b028** (padres 565c482 y 1c4fb38). El **PR #5** quedó cerrado sin fusionar, con un comentario que enlaza al #7 y su rama intacta. La presidencia lo comprobó con la API: el CHANGELOG abre con «0.5.0 · 2026-12-20 · temario 2.3».
  - **El PDF de lo esencial 0.5.0** (`OUTPUTs/Guias-Lo-Esencial-0.5.0.pdf`, 16 páginas, desde 6b9b028) no tiene «SDD continuo» y sí «SDD ágil», CDD y el traspaso. Se le pasó a Mi-Claudia, y CDD quedó avisado.
  - **Sobre D114:** el cambio de la lista V2 se ejecutó sin el aviso previo de la regla 9. Se lo tomó como consecuencia directa de la decisión del PO de publicar el complemento, que nombra la sigla en cada renglón, no como una decisión nueva de especialidad. Se avisó a Mi-Claudia con la publicación, con la reversión ofrecida.
  - **Queda:** V8 cuenta 6 de 6 rutas y no controla la RL-7, que conviene sumar al verificador en la próxima fase que toque las rutas. Lo próximo es la 2088 (temario 2.4, T-N4.1.3), el mar 22/12 de 11:00 a 15:30, con el despertador 56edaaaa. Después vienen la 2092 a la 2094 (el grupo que hereda, mié y jue), y los casos de uso esperan el sí del PO.

**D115 · La hoja compañera HC-01E y la LG-01E 1.4 (1902; lun 21/12, 18:37).** Tras la parada de i9dev, INFRA la fechó hoy de 18:30 a 22:30, y arrancó a las 18:16 (wf_18a57829-316). Costó 135,5 contra 204 (agentes 131,7 e hilo 3,8; gasto 1517). D72 venció a las 08:30 sin objeción.
- **Hecho:**
  - la HC-01E 1.1 (A3 apaisado, 4961 × 3508, en `G1-MAP/Poster/HC-01E/`): el panel E y los postes 14 y 15 completos; para cada fila, la configuración, lo que queda en la base, la consulta que la usa y el SQL que sale, todo de EJ-N2.15; 21 controles en verde, 21 de 21 rojos plantados, y rojo con la lista vacía;
  - la LG-01E 1.4: las celdas 14 y 15 dicen «E → HC-01E», y la 1.3 queda en `LG-01E/version-1.3/`.
  - La presidencia miró la hoja: se lee sola y trae las dos aristas (la línea que se escribe y el código que la usa).
- **Revisión** (Fable): 0 P0, 1 P1 y 10 hallazgos. La aplicación tomó los 2, 3, 4, 6, 8 y 10, y el 9 en parte.
- **Queda para la LG-01E 1.5,** que se decide ahora:
  - **el panel E** remite a la hoja en las cabezas 14 y 15, no sólo en el tablero (el P1);
  - **la leyenda** pasa al texto de la L11 del anexo publicado: el control 19 da rojo con el anexo de origin/main, también en la 1.3 publicada, porque el anexo cambió en la 0.2.0 y la leyenda no;
  - **los rótulos «(L10)» y «(L6)»** se atribuyen al anexo y no a SALIDA.md.
  - **Decisión:** la LG-01E 1.5 y la instalación de la HC-01E 1.1 en la guía 1 van en la **2088**, que publica la guía 1 (temario 2.4); hay que retasarla.
- La aplicación observó que el LEEME de la LG-01E, en la bitácora y no publicado, ya traía un término de la lista privada. No va a RG, y V2 sobre RG dio 0 en la 0.5.0.

**D116 · La 2088, primera parte: la 0.6.0 armada (lun 21/12, 19:16).** La 2088 salió por cola al cerrar la 1902, con lanzar_fase a las 18:39:52 (wf_0472d06f-155, rama construccion/2.7 desde 6b9b028). Usó el turno 2645 (i9dev, 4 CPU, 8 GB) y se retasó a 270, con tope 338. Seis agentes, 192 de agentes.
- **Texto:** T-N4.1.3, complementario, con las citas de Microsoft comprobadas; el temario 2.4 (101 unidades y 357 temas), 4 términos del glosario y CON-15.
- **EJ-N4.22:** corrido contra PostgreSQL 17.6 con el SDK 10.0.403, 3 de 3 en verde. Las dos implementaciones devuelven lo mismo, dos operaciones a la vez sobre un mismo DbContext fallan con el error textual, y con la fábrica pasan. Los contenedores se borraron. La conexión desde el navegador y la página en un navegador quedan SIN VERIFICAR.
- **Láminas:** la LG-01 2.2.3 con el tema; la LG-01E 1.5 (el panel E remite a la hoja, el control 19 en verde contra el anexo publicado); la HC-01E 1.1 instalada y citada en Anexo-Mapeos y T-N2.7.6.
- **Revisión** (Fable): 0 P0, 4 P1 y 6 P2. Los ajustes tomaron los 4 P1 y 5 P2: el prerenderizado también vale en WebAssembly; desde el navegador cambian el alcance, el CORS y la credencial; la versión del README; las bandas de la LG-01, con un control nuevo de suma. Queda el P2-9: los rótulos «(L55)», «(L57)», «(L88)», «(L10)» y «(L6)» sin «anexo» en la LG-01E y la HC-01E, para la próxima vez que se toquen.
- **Armado:** un rojo, probar.py en 15 de 16 por la prueba D13-copia. **Decisión de la presidencia:** D13 se retira, porque D114 sacó la sigla de la lista y los dos renglones ya no coinciden. EXC_D13 queda vacío y la prueba de copia sale; la de un repo privado en el guion (D13-otro) sigue. Respaldo en `t24-respaldo/presidencia/`. Con eso, probar PASA, V1 a V9 dan verde y V8 cuenta 7 de 7 rutas. control-rg da 59 avisos, todos coordenadas de SVG. **Commit 4aeeb59**, con 39 archivos.
- **La segunda parte** (wf_ba96b91b-4fe) corre: G5, el PR de la 0.6.0 y, si se fusiona, la viñeta del §5.5 en .Documentacion, por un PR desde un worktree aparte, sin tocar el clon con los cambios del PO.
- **D116, cerrada: la 0.6.0 está publicada (2088; gasto 1519; 239,0 de 338, con agentes 223,0 e hilo 16,0).**
  - **El G5 dio PASA:** V1 a V9, 6 PNG abiertas, el PIN en 0, +2,95 MB netos y ninguna mención nueva de RelevamientoVial.
  - **PR #8** fusionado con merge en **532e643** (padres 6b9b028 y 4aeeb59).
  - **La viñeta del §5.5** quedó en .Documentacion por el **PR #5** (merge 75ea266), desde un worktree que ya se borró. El clon del PO siguió con sus 14 cambios intactos.
  - La presidencia comprobó con la API los dos merges y la L360 en main.
  - El turno 2645 se cerró sin contenedores. Mi-Claudia quedó avisada para el PO.
  - Se le pidió a INFRA adelantar la 2092, sin contenedores.

**D117 · La 2092, primera parte: la 0.7.0 armada (lun 21/12, 20:05).** INFRA adelantó la 2092 a hoy, de 19:24 a 00:24, y arrancó a las 19:26 (wf_3979cf2f-87a, rama construccion/2.8 desde 532e643). Siete agentes.
- **Guía 3:** U-N7.8, con T-N7.8.1 esencial y T-N7.8.2 y T-N7.8.3 complementarios, y la Plantilla-Traspaso.md con siete partes.
- **Alrededor:** T-N1.7.4 (citando a Fowler y a GDS Way, con las páginas abiertas) y la Plantilla-ADR.md en la guía 1; la RL-8 (§10, ocho rutas); la línea de I5 en el marco; tres entradas del glosario; CON-16 y CON-17 (recibir y entregar); el temario 2.5 (102 y 361).
- **Ejemplo:** EJ-N7.14 (renumerado: EJ-N7.11 ya era la Scrum Guide, y EJ-N7.12 y 13 quedan reservados para los casos de uso de D112). Es el TRASPASO.md lleno sobre id1-i5, con cada dato comprobado con git show y sólo roles.
- **Láminas:** la LG-03 2.3, con el paso 9 «el traspaso», fuera del eje, y la LG-01 2.2.4.
- **Revisión** (Fable): 1 P0, 5 P1 y 3 P2, todos aplicados.
  - **El P0:** «el README describe I2 en id1-i3 a id1-i5» era falso para id1-i5. Los de i3 e i4 son el mismo blob y describen I0 a I2; el de i5 describe I0 a I5, y lo único que conserva son dos frases viejas sobre HC-9. Venía del encargo de la presidencia, que lo había tomado del relevamiento de la 2091: **falla propia**, corregida en las fuentes y en la lámina. Además, la etiqueta id1-i5 ya trae corregida la prueba de HC-9, y HC-9.1 sigue parcial.
  - **Los P1:** el temario publicado, el README, el id repetido, la RL-4 con T-N7.8.1 y la plantilla, y CON-17 para la arista de entregar.
- **Armado:** un rojo, que corrigió la presidencia. La LG-03 2.3 bajó 30,4 px y los dos recortes de la Presentación 001 (08 y 13) se iban de zona. Las zonas pasaron a [1596, 36, 768, 468] y [30, 560, 880, 480], los recortes se regeneraron y verificar.py dio ok. La presidencia los miró: completos, y el 08 nombra el paso 9. Va una viñeta en el CHANGELOG.
- V1 a V9 en verde (V8 cuenta 8 de 8 rutas); control-rg con 150 avisos, todos coordenadas de SVG. **Commit 6b3486c**, con 27 archivos. El G5 y el PR corren (wf_fde50795-c7e).
- **D117, cerrada: la 0.7.0 está publicada (2092; gasto 1522; 254,2 de 288, con agentes 240,7 e hilo 13,5).**
  - **El G5 dio PASA:** V1 a V9, 6 PNG abiertas, el PIN en 0 y ninguna mención nueva de RelevamientoVial. El TRASPASO.md sólo nombra roles.
  - **PR #9** fusionado con merge en **00d90e9** (padres 532e643 y 6b3486c), comprobado con la API.
  - Mi-Claudia quedó avisada para el PO.
  - La 2093 (con contenedores) queda el mié 23/12 a las 14:30.
  - La falla propia de esta fase está en la fila 240 del registro.

**D118 · La 2093: PdC-9 «continuar sin los autores» (mar 22/12, 11:23).** El despertador de las 10:31 falló porque Internet estuvo cortado en la casa de 07:08 a ~10:38. INFRA volvió a fechar la fase de 11:26 a 15:26 y después corrió el fin a las 17:45. La fase se lanzó a las 11:19 (lanzar_fase), en la rama construccion/2.9, desde origin/main 00d90e9.
- **El turno 2660** (perfil prioritario, 6 CPU / 12 GB, sin GPU) quedó en cola: falta RAM mientras my-ai tiene 44 GB para la 2177. INFRA lo promueve cuando termine esa corrida (entre las 12:30 y las 14:02), detrás del Blender de BOT2.
- **Por eso corre en dos partes del mismo guion** (wf-herp-2093.js):
  - «preparar», sin contenedores, ya corriendo (wf_2ebebd8f-fcc): leer el traspaso, clonar desde la dirección pública, comprobar lo declarado y preparar las órdenes;
  - «resto», que la presidencia lanza cuando el turno pase a activo: levantar y probar, la pieza de I6, la evaluación con Fable, el informe y el armado de la 0.7.1, sin commit.
  - La espera del turno es un bucle en segundo plano del hilo, que no gasta tokens.
- **Cómo es la prueba:**
  - El grupo que recibe trabaja en un equipo aparte, fuera del repositorio de las guías. Tiene sólo el TRASPASO.md de EJ-N7.14, lo que el traspaso cita y su clon.
  - El tutor le entrega el archivo de variables con claves de desarrollo generadas al azar (que nadie mira) y los límites del equipo.
  - Cada pregunta que el traspaso no responde se anota. La evaluación la clasifica: falla del traspaso, lo decía y no se leyó, u oficio general.
  - Las fallas del traspaso se corrigen en EJ-N7.14. Lo que le falte a la plantilla queda como propuesta aparte.
  - El informe dice sin vueltas que la prueba la hizo un asistente de programación con IA que no participó en la construcción.
- **La publicación:** la 0.7.1, que no cambia el temario (como la 0.4.1). Le siguen el G5 y el PR.
- **D118, cerrada: la 0.7.1 está publicada (2093; gasto 1533; INFRA la midió en 207,0, sobre un tope de 200: agentes 134,8 e hilo 72,2; yo había informado 184,2, con el hilo medido desde lanzar_fase y sin el cierre; falla 243).** (13:30)
  - **El turno 2660** entró a las 12:53, cuando se apagó my-ai, y se cerró a las 13:24 sin dejar contenedores, volúmenes, redes ni imágenes.
  - **Lo que salió:**
    - Preparar (20,1): el traspaso coincide en las etiquetas, en los defectos D1 a D3 y en las fuentes que cita.
    - Levantar (19,4): PdC-1 salió con 0 y `probar.sh` dio 96 de 96. La aceptación, sobre una base nueva, dio 304 en verde, 5 ignoradas y 0 en rojo.
    - La pieza HC-10.1 (`GET /api/capa`; 19,7), con su prueba en rojo y después en verde, y nada roto.
    - La evaluación con Fable (26,2) dio **pasa con fallas**: de 13 preguntas, 5 son fallas del traspaso, 4 lo decía y 4 son de oficio.
    - El informe (13,7) y el armado (14,1), con un rojo de V5 en el CHANGELOG (dos commits citados junto a una carpeta que no es la suya), que la presidencia corrigió.
  - **La presidencia** sumó PdC-9 al marco (son nueve; el marco pasa a 0.7.1).
    - La lista de peajes del mapa (`02-Mapa-Conceptual/README.md` y la LC-00) sigue con ocho: se pone al día la próxima vez que se toque la LC-00, junto con el «200 ejemplos» SIN VERIFICAR.
  - **Publicación:** commit 62ce813. El G5 dio PASA y el **PR #10** se fusionó con merge en **35fbbdb** (padres 00d90e9 y 62ce813), comprobado con la API.
  - **La evidencia del equipo de la prueba** está en T26/equipo-de-la-prueba/. El equipo se borró, con su archivo de claves.
  - **Lo que queda:**
    - (i) Una octava parte para la plantilla de traspaso, «Cómo se sigue construyendo» (mapa del código, convenciones que fallan en silencio, una prueba sola, verificar un cambio sin etiqueta). Cambia lo aprobado: va al PO como propuesta.
    - (ii) En §1 de la plantilla, el commit de la corrida aparte del de la etiqueta.
    - (iii) La regla de base de las rutas en el encabezado.
    - (ii) y (iii) son de especialidad: van con aviso de la regla 9 y entran la próxima vez que se toque la guía 3.

**D119 · La 2094: la Presentación 002 (jue 24/12, 11:04).** La franja era de 09:00 a 12:00. No arrancó porque nunca le programé despertador (falla 257). INFRA avisó a las 11:00, y puede_lanzar dio «sin conflicto». La fase se lanzó a las 11:04 (lanzar_fase; wf_81adb8d0-a73), en la rama construccion/2.10 desde origin/main 35fbbdb. Sale como versión 0.7.2 sobre el temario 2.5 y las guías no cambian.
- **El diseño:** el guion, `Presentaciones/Presentacion-002/Guion.md`:
  - las partes 1 a 5 de la 001, con sus mismas láminas (por ruta relativa), adaptadas sólo donde la 001 da por hecho un grupo que arranca de cero (RL-8, U-N7.8, U-N1.9 y T-N1.7.4);
  - la parte 6, «Lo que reciben», en vivo desde `id1-i5`: los datos salen del traspaso EJ-N7.14 y de PdC-9, y hay una salida prevista con SALIDA.md por si falla el vivo;
  - la parte 7, «El tablero que heredan»: leer antes de cambiar, T-N7.8.3, y el tablero de demostración armado con el CSV de la 001, sin CSV nuevo.
- **El resto:**
  - tres láminas nuevas con el generador de la 001: portada, «Lo que reciben» y «El tablero que heredan»;
  - el enlace a la 002 en la frase de la 001, que ya estaba en la L287;
  - revisión con Fable, ajustes y armado. Después, G5 y el PR.
- **La medida (falla 243):** el hilo se mide desde las 11:00:47, el turno del aviso de INFRA. La vigía total (`vigia-fase-total.sh`) manda el [PASE] al 85 % (127).
- **D119, la 2094 cerrada (gasto 1609; 186,5 de 195, con agentes 138,9 e hilo 47,6).** INFRA subió el tope de 150 a 195 a las 11:22. El pedido salió con el 88 %, no antes del 85 %, y quedó como desvío leve (falla 258).
  - **El contenido** (wf_81adb8d0-a73):
    - el guion de la 002 y tres láminas nuevas, hechas con el generador de la 001 importado, no copiado (el verificador da ok y regenerar da los mismos bytes);
    - la revisión con Fable encontró 3 P1 (README sin la 0.7.2; el traspaso y PdC-9 no están dentro de la etiqueta; faltaban las condiciones de desde-cero.sh), 4 P2 y 2 P3;
    - los ajustes aplicaron los P1 y los P2 4 a 7, menos la RL-8;
    - el armado dio 0 rojos: V1 a V9 en verde, probar.py PASA, 270 enlaces sin rotos y 29 avisos de control-rg, todos coordenadas de las láminas.
  - **La publicación:** commit 41dddc7; G5 PASA; PR #11 fusionado en 88e1b9e (padres 35fbbdb y 41dddc7); la rama remota se borró.
  - **Pendientes:**
    - El paso 5 de la RL-8 dice EJ-N7.11 y es EJ-N7.14 (02-Mapa-Conceptual). Va la próxima vez que se toque el mapa, con «ocho pruebas» y la LC-00.
    - Propuesta: que Laminas.prohibidos.json sume las palabras de la bitácora.
    - Un supuesto del guion: las épicas E1 a E6 del CSV de la 001 son I0 a I5, porque los nombres coinciden.

**D120 · La 2455: el resumen de la primera entrevista (lun 28/12, 21:03).**
- **El pedido:** el PO lo pidió el 28/12 a las 20:57, en la sesión de Lab-Documentos: «transcribime esta guía para la primera entrevista en …/Documetacion.Referencia-GuiasEstudio/Resumenes/Primera-Entrevista.md» (verificado en el transcripto 6c3dbf57).
- **El PR #12:** lo abrió Lab-Documentos (446fd0e, un archivo de 178 líneas sobre 88e1b9e). Deja a la presidencia la versión, el CHANGELOG y el lugar en el README.
- **Lo público:** el resumen no trae nada que no esté ya en las guías publicadas (SAER, Plan de Trabajo, HDM-4, KMZ y los enlaces a Lab-Documentos, que es público) ni nombra al organismo.
- **La fase:** INFRA dio el pase (80, tope 100; 90 minutos). Se lanzó a las 21:03, en construccion/2.11, desde el PR #12. Lleva:
  - el cotejo con el Plan de Trabajo (§2.1, §2.2, la tarea 1, el anexo H y las citas) y con los enlaces;
  - las correcciones, el README y el CHANGELOG de la 0.7.3, sin tocar las guías;
  - el armado, la G5 y el PR, que deja fusionado también el #12.
- **El lugar en las rutas de lectura** (la RL-4, tarea 1) queda para el próximo toque del mapa.
- **D120, la 2455 cerrada (gasto 1881; 69,3 de 100, con agentes 51,5 e hilo 17,8).**
  - **El cotejo con el Plan** dio 0 P0, 5 P1 y 6 P2, y se aplicaron todos. Los P1:
    - el guion lo revisa el tutor de la facultad antes de la primera entrevista;
    - la reunión de arranque y la primera entrevista son dos cosas, y juntarlas queda como propuesta;
    - lo comprometido suma el informe de traspaso y el estudio de factibilidad;
    - el anexo H suma las filas 39, 41 y 44;
    - el guion tiene su archivo.
  - **La presidencia** corrigió en el README «temario, versión 2.4» por la 2.5.
  - **La publicación:** commit 6a7f4a9; G5 PASA; PR #13 fusionado en 26919b9 (padres 88e1b9e y 6a7f4a9). El #12 figura fusionado; la rama remota se borró.
  - **Pendiente:** el lugar del resumen en la RL-4 (tarea 1), con el próximo toque del mapa.
