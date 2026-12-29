| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador ENM-E (carta `EXP2/evidencia/004-carta-aplicador-version-2-1.md`) |
| Documento | `ENM-E-Guia-1-Sistema-De-Diseno-Y-Bundle-JS.md`: 1.0 (27.992 caracteres) → 1.1 (31.045 caracteres, `wc -m`) |

# Aplicación de la refutación de ENM-E

| Hallazgo | Verificación | Decisión | Cambio | Comprobación |
| --- | --- | --- | --- | --- |
| H-ENM-E.1 · P1 · D3 contra su fuente | `sed -n 215p KB-BJS`: «nunca contra un tercero (§0.3) ni con una URL escrita en el bundle»; L58: «Un bundle que integra una API de terceros con clave y carga remota»; L99 «sin dependencias de ejecución»; L880, corrida sin dependencias. Se sostiene | Aplicado | D3 cita L215 y L58 tal cual; Leaflet con OSM se ancla en `PC:L234`; EJ-N4.21 con Leaflet empaquetado, sin fondo, «fuera del caso medido, A MEDIR en el piloto»; el fondo OSM va a EJ-N9.6, también A MEDIR; compuerta: la URL del fondo entra sólo por la opción de montaje y la batería verifica que sin ella el bundle no pide nada. Alternativa SVG rechazada con motivo en P-E.2 (AJ-6 liga el bundle a los mapas, `REV:L28`; el Plan fija Leaflet, `PC:L234`) | `grep` en D3, E8 (EJ-N4.21) y E6: el matiz de L215 ya no se usa para las teselas |
| H-ENM-E.2 · P2 · dos dueños del paso al mapa | `sed -n 58p N9`: «el paso de la capa de C# a la librería de mapa es de N9 (T-N9.4.7)»; `N9:L248`: «¿Qué parte del paso es de N4 y cuál es del mapa?»; `ART:L1151`. Se sostiene | Aplicado | E6 (antes E7) declara que modifica `N9:L58`: N4 dueña de cómo cruza (contrato, cadena, verificación, dato mínimo sin fondo), N9 de qué capa (GeoJSON, fondo, atribución). T-N9.4.7: contenido y pregunta reescritos sobre «qué capa»; guía de `N9:L248` reemplazada. T-N4.10.2 escribe la frontera. EJ-N4.21 sin «atribución OSM»; EJ-N9.6 la suma. P-E.2 cita L58 como lo que se modifica. §8 ítem 1, que la usaba de apoyo, pasa a `PLAN:L227` | `grep -n "N9:L58"`: sólo como objeto de modificación |
| H-ENM-E.3 · P2 · dos niveles mal anclados y falta el menú horizontal | `sed -n 649,653p KB-HV2`: §5.5 es el menú horizontal de la barra superior; L1532 su defecto; `sed -n 675p KB-HPC`: «Menú lateral (dos niveles, 4 ítems de ejemplo)». `REV:L28` nombra «menu o barra superior». Se sostiene | Aplicado | T-N4.9.2 ancla los dos niveles en `KB-HPC:L675`; T-N4.9.1 suma el menú horizontal con apertura por clic y por foco (`KB-HV2:L649-L653`) y su pregunta incluye cambiar de sección; objetivo de U-N4.9 lo nombra | `grep -w L1532` = 0 en el documento |
| H-ENM-E.4 · P2 · la hoja no alcanza a los AC de N4 y paleta sin motivo | `N4:L303-L305`: EJ-N4.11, 4.12 y 4.13 (`Dialog`, `Wizard`), A CONSTRUIR; `KB-HV2:L88-L89`: los valores son «neutros y no medidos». Se sostiene | Aplicado | La hoja mínima cubre las clases de EJ-N4.19, 4.20, 4.11, 4.12 y 4.13 y toma los neutros de la fuente; P-E.4 deja de decir «sin copiar los valores del producto» | E1 y P-E.4 releídos |
| H-ENM-E.5 · P2 · preguntas que se pisan y términos sin marcar | `ART:L753`: T-N4.6.1 «¿Cómo uso desde C# una biblioteca escrita en JavaScript?»; T-N4.10.1 daba por sabidos npm y «cadena». Se sostiene | Aplicado | E5: la pregunta de T-N4.6.1 pasa a «¿Cómo uso desde C# un JS que escribo yo, dentro del proyecto?»; T-N4.10.1: «Si el JS no lo escribo yo sino que viene de otro proyecto que se construye aparte, ¿cómo llega a la app Blazor?». La cadena de V-NOV suma npm, TypeScript, bundle, RCL, prerenderizado, circuito SignalR, `DotNetObjectReference` y target de MSBuild, con destino al glosario (N10 §4); §6 lo lista | Las dos preguntas se distinguen por el rasgo que pidió el refutador |
| H-ENM-E.6 · P3 · dos anclas imprecisas | (a) `sed -n 122p KB-HV2` describe el paquete Razor, no su privacidad; L1614: «en un repositorio de código privado; no viaja». (b) https://leafletjs.com/reference.html, abierta el 2026-12-08: «This reference reflects Leaflet 2.0.0-beta.6»; https://leafletjs.com/install.html, abierta el 2026-12-08: «Leaflet 1.9.4 is the last 1.x release, and npm install leaflet installs it until 2.0.0 is out»; `download.html` redirige a `install.html`. Se sostiene | Aplicado | E1 y P-E.4 anclan en `KB-HV2:L1614`; sigla `LF-INS` en la cabecera; la fila de Leaflet ancla en `LF-INS`; §6 avisa a la integración que `ART:L472` (K-I.5) quedó con un ancla desactualizada; §7 actualizado | `grep -w L122` = 0; `grep -c LF-INS` = 5 |
| H-ENM-E.7 · P3 · agregado sin pedido y ejemplo de más | E6 «No disponible» no sale de AJ-6 (`REV:L28`); `KB-BJS:L780-L796` trata las fallas como parte de la verificación. Se sostiene | Aplicado | E6 retirada (el §5 declara que T-N4.2.2 no cambia); EJ-N4.22 pasa a sección «Fallas provocadas» de EJ-N4.21; E7-E10 pasan a E6-E9; recuentos: +3 AC (§6 de `ART`, §6 y §7 de `PLAN`) | `grep -c "no se pudo cargar"` = 0; `EJ-N4.22` sólo en el control de cambios |
| H-ENM-E.8 · P3 · cerrar sesión antes de la sesión | `ART:L687`: U-N3.3 es la autenticación; `ART:L730`: U-N4.5 tiene U-N3.3 de prerrequisito; U-N4.9 sólo pide U-N4.1. Se sostiene | Aplicado | T-N4.9.1: el menú de usuario va con un usuario ILUSTRATIVO; el cierre real (`form` POST, `KB-BSDD:L192`) se arma en U-N3.3 y U-N4.5 | T-N4.9.1 releído |

## Resultado

- 8 hallazgos: 8 aplicados, 0 aplicados en parte, 0 rechazados. Ninguno de clase C.
- Preguntas abiertas: ninguna nueva.
- **Largo:** el documento cierra en 31.045 caracteres, sobre el tope de 28.000 de la carta constructora. El exceso viene de las citas literales y las fronteras que piden H.1 a H.5; no se recortó texto que ningún hallazgo tocara, para no rediseñar. Lo decide la integración.
- **Avisos a la integración:** `ART:L472` (K-I.5) y `N9:L58`/`L248` cambian por esta enmienda; la numeración E6-E9 es nueva respecto de la refutación.
- Páginas abiertas: `install.html`, `download.html` y `reference.html` de leafletjs.com. 0 búsquedas.
- Escribí sólo el documento del ítem y este informe.

Sigue: integración de la versión 2.1 (fase 1134) · presidencia
