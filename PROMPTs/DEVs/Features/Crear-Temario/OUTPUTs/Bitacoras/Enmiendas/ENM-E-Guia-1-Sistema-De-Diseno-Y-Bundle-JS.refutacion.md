| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador ENM-E (carta `EXP2/evidencia/003-carta-refutador-version-2-1.md`) |
| Corrige | — |
| Secciones leídas | ENM-E entera (27.992 caracteres, `wc -m`); carta 002 §1-§5; `REV` §1 (L20-L32); `ART` §0, L305-L489, L540, L722-L762, L1127-L1151, L1182-L1235; `N4` §5 (L298-L306); `N9` L58, L235-L248, L294; N10 §5.1-§5.2; `PLAN` L96-L108, L195, L226-L228, L345; `PC` L178, L229-L234, L340; `PA` L239; los ocho `KB-…` en las líneas citadas |

# Refutación de ENM-E

## Hallazgos

**H-ENM-E.1 · P1 · D3 se apoya en una fuente que dice lo contrario.**
- Ancla [E1]: `sed -n 215p KB/Knowledge-Bundle-JS.md` → «una pieza puede resolver contra la API **del propio host** por una URL que el anfitrión le pasa […]; **nunca contra un tercero (§0.3)** ni con una URL escrita en el bundle». Y L58 (§0.3, «Qué queda afuera»): «Un bundle que integra una API de terceros con clave y carga remota | Documento hermano futuro, con especialista de seguridad».
- ENM-E dice: «la URL de teselas la pasa el anfitrión (matiz de L215)». Las teselas de OSM son de un tercero, así que el matiz no las cubre.
- Además, Leaflet como dependencia de ejecución deja la costura fuera del caso medido: «sin dependencias de ejecución» (L99) y la corrida de L880. L376 sólo dice qué empaquetador conviene, no que la costura esté verificada con dependencias. ENM-E declara la nueva medición para Node 24 (R4), pero no para Leaflet.
- La compuerta nueva, «ninguna URL `http` literal en `src/`», la pasa un bundle con `//tile…` sin protocolo o con la URL armada por concatenación (R2).
- **Impacto:** la guía enseñaría como verificado algo que la fuente excluye. Es justo lo que T-N4.10.4 dice que no es: «compila, entonces anda».
- **Corrección:** en D3, citar L215 y L58 tal cual. La decisión de Leaflet con OSM se ancla en `PC:L234`, no en `KB-BJS`. EJ-N4.21 declara «costura con dependencia de ejecución y fondo de terceros: fuera del caso medido, A MEDIR en el piloto». La compuerta se completa: la URL del fondo sólo entra por la opción de montaje, y la batería verifica que el bundle sin esa opción no pide nada. Hay una alternativa más chica: EJ-N4.21 con un bundle sin dependencias que dibuja el tramo en SVG, y Leaflet sólo en EJ-N9.6.

**H-ENM-E.2 · P2 · Dos dueños del paso de la capa al mapa.**
- Ancla [E1]: `sed -n 58p N9` → «el paso de la capa de C# a la librería de mapa es de N9 (T-N9.4.7), porque N4 se lo entrega». Y `N9:L248`, la guía de T-N9.4.7: «¿Qué parte del paso es de N4 y cuál es del mapa?».
- P-E.2 cita `N9:L58` para el reparto inverso («N4 queda dueña de **cómo cruza**»). E7 sólo cambia «Por la interop de N4» y deja intacta la pregunta de T-N9.4.7, «¿Cómo llega la capa […] a la librería del navegador?». Esa pregunta coincide en sustancia con la de T-N4.10.2.
- Además, EJ-N4.21 trae «un tramo como línea» y la «atribución OSM visible», que son contenido de T-N9.4.6 y de EJ-N9.6 (`N9:L235`, L294).
- **Impacto:** la carta 003 §7 lo prohíbe: dos guías enseñarían el mismo paso, y quien integra tendría que decidir de nuevo.
- **Corrección:** escribir la frontera en las dos fichas. N4 se queda con el contrato, la cadena y la verificación, con un dato mínimo y sin fondo. N9 se queda con la capa GeoJSON, el fondo y la atribución. La pregunta de T-N9.4.7 se reescribe sobre «qué capa» y no sobre «cómo llega». En E7, citar `N9:L58` como lo que se modifica, no como apoyo.

**H-ENM-E.3 · P2 · El motivo de los «dos niveles» del menú lateral está mal atribuido, y falta el menú de la barra superior.**
- Ancla [E1]: `sed -n 649,653p KB/…Sistema-De-Diseno-V2.md` → «### 5.5 Menús de tres niveles / Horizontal, en la barra superior. […] el nivel 3 del artefacto abre sólo por hover». L1532 es ese mismo defecto.
- T-N4.9.2 (menú **lateral**) dice «dos niveles, porque el tercero se abría sólo con el mouse (L1532)». El ancla real de los dos niveles es `KB-HPC:L675`: «Menú lateral (dos niveles, 4 ítems de ejemplo)».
- El literal de AJ-6 nombra «menu o barra superior» (`REV:L28`). T-N4.9.1 trata la barra (marca, usuario, tema), pero no el menú horizontal de §5.5, que la fuente repara «por foco». Tampoco lo excluye con un motivo.
- **Impacto:** el novel aprende una regla falsa: que el lateral no admite tres niveles por el hover. Y queda sin decidir una pieza del literal.
- **Corrección:** anclar los dos niveles en `KB-HPC:L675`. Además, incluir en T-N4.9.1 el menú horizontal, con apertura por clic y por foco (HV2 §5.5), o declararlo excluido con su motivo.

**H-ENM-E.4 · P2 · La hoja mínima no alcanza a los ejemplos nuevos de N4, y su paleta propia no tiene motivo.**
- Ancla [E1]: E1 dice «sólo con las clases de EJ-N4.19 y EJ-N4.20». Pero D6 y `PLAN:L345` dicen que «los nuevos van en V2», y `N4:L303-L305` lista EJ-N4.11, EJ-N4.12 y EJ-N4.13 (`Dialog` y `Wizard`), los tres A CONSTRUIR.
- El asistente, que AJ-6 nombra («asistentes»), queda sin ejemplo en V2 y sin clases en la hoja.
- Sobre la paleta propia, «sin copiar los valores del producto»: `sed -n 1638p KB/…Sistema-De-Diseno-V2.md` → «(d) valores de la familia de marca primaria […] a valores neutros de ejemplo no medidos». La fuente ya no trae valores del producto.
- **Impacto:** quien construya EJ-N4.11 a EJ-N4.13 tiene que volver a decidir. Y una paleta inventada sin necesidad aleja la guía de «el mismo estilo» (`REV:L28`).
- **Corrección:** la hoja cubre las clases de todo ejemplo AC de N4, `Wizard` incluido, o nombra cuáles quedan fuera. Los valores se toman de los neutros de la fuente; si no, se declara otro motivo con su ancla.

**H-ENM-E.5 · P2 · Para noveles: una pregunta que no distingue y términos sin marcar.**
- Ancla [E1]: `sed -n 753p ART` → T-N4.6.1 «¿Cómo uso desde C# una biblioteca escrita en JavaScript?». Leaflet es una biblioteca escrita en JavaScript, así que esa pregunta también lleva a U-N4.10. La de T-N4.10.1 («una biblioteca del ecosistema npm que se compila con su propia cadena») da por sabidos npm y «cadena».
- La cadena de V-NOV marca «insumo de construcción», «único generador», «manifiesto de estáticos» y «fixture». No marca «npm», «TypeScript», «bundle», «biblioteca Razor» ni «RCL», «prerenderizado», «circuito SignalR», `DotNetObjectReference` ni «target de MSBuild», que aparecen en E4.
- **Impacto:** las dos preguntas identificadoras se pisan, y quien recién empieza se pierde en el primer párrafo de U-N4.10.
- **Corrección:** reescribir las dos preguntas con el rasgo que las separa: «¿escribo yo el JS, o viene de otro proyecto que se construye aparte?». Sumar esos términos al glosario (N10 §4) y a la cadena de V-NOV.

**H-ENM-E.6 · P3 · Dos anclas imprecisas.**
- (a) `sed -n 122p KB/…Sistema-De-Diseno-V2.md` describe la distribución en un paquete Razor; no dice que el paquete sea privado. Eso lo dicen L78 y L1614 («en un repositorio de código privado; no viaja»).
- (b) Leaflet 1.9.4 se ancla «por `LF-REF` (2026-12-06)», pero `LF-REF` (reference.html), abierta hoy, documenta otra versión: «This reference reflects Leaflet 2.0.0-beta.6, a prerelease». La versión 1.9.4 sí se sostiene con https://leafletjs.com/install.html, abierta el 2026-12-08: «Leaflet 1.9.4 is the last 1.x release, and npm install leaflet installs it until 2.0.0 is out».
- **Impacto:** la versión se sostiene, pero con un ancla que ya no la muestra. Además, `ART:L472` (K-I.5) quedó desactualizado; queda como aviso para la integración.
- **Corrección:** anclar en L1614 y en install.html, con la fecha.

**H-ENM-E.7 · P3 · Lo agregado sin pedido y una solución más chica.**
- E6 (el «No disponible» en T-N4.2.2) no sale de AJ-6.
- EJ-N4.22 es el mismo proyecto que EJ-N4.21 con tres fallas provocadas, y la fuente las trata como parte de la verificación (`KB-BJS:L780-L796`).
- **Impacto:** se suma un ejemplo AC más de los necesarios (son 4) y una línea fuera del alcance.
- **Corrección:** EJ-N4.22 pasa a ser una sección «fallas provocadas» de EJ-N4.21. E6 se declara agregado de oficio o se quita.

**H-ENM-E.8 · P3 · U-N4.9 enseña a cerrar la sesión antes de que exista la sesión.**
- Ancla [E1]: T-N4.9.1 incluye «cerrar sesión es un `form` POST» (`KB-BSDD:L192`). El prerrequisito es sólo U-N4.1, y E10 fija la ruta «U-N4.1 → U-N4.9 → U-N3.3», donde U-N3.3 es la autenticación (`ART:L687`).
- **Impacto:** el menú de usuario no tiene sesión que cerrar en el punto de la ruta donde se enseña.
- **Corrección:** en U-N4.9, el menú de usuario va con un usuario ILUSTRATIVO, y el cierre real remite a U-N3.3 y U-N4.5. La otra opción es sumar U-N3.3 como prerrequisito de ese tema.

## Tabla de anclas verificadas

| Grupo | Abiertas | Sostienen | No sostienen |
| --- | --- | --- | --- |
| `KB-BJS` (L11, 58, 65, 99, 100, 107-108, 193, 199, 201, 215, 259, 266, 376, 396-398, 765, 776, 793-796, 815, 819, 880) | 25 | 24 | L215, por cómo se usa (H.1) |
| `KB-HV2` (L122, 157-170, 195, 253, 258, 286, 390, 706, 1021, 1529, 1532, 1534, 1543, 1547) | 14 | 12 | L122 (H.6); L1532, aplicada al lateral (H.3) |
| `KB-HPC` (L315, 346, 351, 357, 358, 540, 544, 548, 552, 559, 561, 563, 566, 569) | 14 | 14 | — |
| `KB-HPR` (L133, 140 «Intacto», 142, 165, 169, 170, 179) | 7 | 7 | — |
| `KB-PANEL` (L68, 146, 147, 149, 266, 275, 357, 359); `KB-BSDD` L192; `KB-BV2` L141, 147, 337, 339, 358; `KB-BV2C` L217; Mesa L293 | 16 | 16 | — |
| `ART` (L305, 322, 335, 345, 366, 418, 459, 468, 472, 483, 489, 542, 722-731, 741, 744, 753, 762, 1127, 1151, 1186, 1195, 1204, 1229, 1235) | 29 | 29 | (L472 queda desactualizado, H.6) |
| `N9` L58, 235, 294; `PLAN` L96, 97, 108, 195, 226-228, 345; `PC` L178, 229, 231, 234, 340; `PA` L239; `REV` L28, L29 | 20 | 19 | `N9:L58`, por cómo se usa (H.2) |
| URL: `MS-JS` (las 4 citas, dentro del rango aspnetcore-10.0, `updated_at` 2026-12-02); `NODE-REL` (fila v22 literal; la columna es «Last updated», no el fin de soporte, como ya declara la enmienda); leafletjs.com/download.html (redirige) | 3 | 3 | — |
| `LF-REF` (reference.html, hoy 2.0.0-beta.6) | 1 | 0 | H.6 |
| Rutas `ls` (E1): `MU/Components`, `MU/wwwroot/css`, `LE/src/WebBlazor.HolaMundo`, `LD/…/TusDemo.Web/Components/Pages/Home.razor` | 4 | 4 | `RG/Ejemplos` no existe: correcto para AC |
| IDs nuevos: `grep -cP` = 0 en `ART` para los 9 patrones | 9 | 9 | — |

Total: **142 anclas abiertas; 137 sostienen**. No hay archivos tocados fuera del propio: `ART` (15:27), `PLAN` (15:41), `N4` y `N9` (12-06) tienen fecha anterior a la enmienda (16:58). N13 y `git` no aplican a este ítem.

## Lo que revisé y está bien

1. **Lo privado.** Las guías no nombran PushDispatch, MyAI, ningún host, «de la casa» ni `Empresa.…`. «pushdispatch» aparece sólo dentro del literal de `REV:L28` en §1 de la bitácora, no en el texto para integrar. No hay datos de SigmaVial ni del organismo, y los ejemplos van ILUSTRATIVOS.
2. **Los literales de AJ-6 y AJ-7** están copiados tal cual de `REV:L28-L29`. Las propuestas de la presidencia figuran como «adoptada» o «adaptada», nunca como decisión de quien pidió.
3. **D1, D2, D5 y T-N4.3.4-T-N4.3.5** coinciden con sus fuentes: el menú anclado desde 992 px; el modal con estado y sin funciones globales, confirmado además en `MS-JS` («Imported JS no longer pollutes the global namespace»); y el acuse sobre el resultado.

Sigue: aplicación · aplicador ENM-E
