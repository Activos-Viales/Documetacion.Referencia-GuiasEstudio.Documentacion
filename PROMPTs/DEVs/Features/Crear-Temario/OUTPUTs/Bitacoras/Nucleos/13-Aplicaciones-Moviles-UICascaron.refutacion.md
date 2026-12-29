| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador N13 (carta `EXP2/evidencia/003`, ronda 2.1) |
| Corrige | — |
| Secciones leídas | N13 entero (§0 a §12); carta 002 entera; `REV` entero; `PLAN` L92, L201, L229, L242, L257, L297-L346, L451, L504; N10 §5; `ART` §0 y líneas citadas; `UIC/` @ `e63fe48` por línea; `PERFIL`; `IDEA` L113-L127, L195-L198; `NI` L52, L104, L407; `MS-HWV`, `MS-HOST`, `NUGET` |

# Refutación de N13 — Aplicaciones móviles con UICascaron

Sin P0 ni P1. Las anclas sostienen casi todas: el commit, las rutas y las tres fuentes web están verificados. Los hallazgos son de forma, de fundamentos huérfanos y de jerga interna en el texto que va a la guía.

## Hallazgos

**H-N13.1 · P2 · La firma digital queda huérfana.** [E1] `grep -c -i 'firma digital\|ECDSA' CT/OUTPUTs/Bitacoras/Nucleos/06-*.md` → 0 en los tres archivos. En `ART`, «firma» sólo aparece como clave JWT (L431, L689, L711). Sin embargo, N13 §1.2 remite «CI y firma en general: N6», y U-N13.5 pide U-N6.2 (contenedores) y U-N6.3 (entorno fijado), que no tratan la firma (`ART:L1084-L1085`). El perfil de entrada dice que el lector «no conoce … firma digital» (`DG:L63`), y T-N13.5.2 sólo dice «ECDSA P-256 … no es HTTPS». **Impacto:** el autor de la guía tiene que volver a decidir dónde se explica qué es firmar y verificar, y la cadena del novel salta de «¿quién publicó?» a ECDSA sin pasos intermedios. **Corrección:** sumar a U-N13.5 un tema dueño, «Firmar y verificar: clave privada, clave pública y hash», o declarar una remisión a una unidad que exista. Corregir la fila de §1.2 y los prerrequisitos de U-N13.5.

**H-N13.2 · P2 · La adaptación de los ocho fundamentos está mal declarada y pierde contenido.** [E4] `REV:L62`: el fundamento 3 es «Blazor: componentes, ruteo, inyección de dependencias y publicación WebAssembly». En N13, el 2 (`HybridWebView`) y el 3 se funden en U-N13.3, y T-N13.3.4 sólo trata «Componentes y publicación». El ruteo y la inyección en el host WebAssembly no tienen tema: la unidad de AJ-9 enseña el host de ASP.NET Core, y T-N13.2.1 el de MAUI. Además, §9 justifica «siete unidades de fundamentos» sólo por la fusión de red y sesión. No dice que el 2 y el 3 también se fundieron, ni que U-N13.1 no es un fundamento. **Corrección:** en §9, el motivo exacto, con las dos fusiones. En U-N13.3, un tema «El arranque del contenido: `Program.cs` de WebAssembly, rutas e inyección», que remite a AJ-9 por el porqué, o la remisión declarada a N4 con su id.

**H-N13.3 · P2 · Las marcas de V-NOV que la comisión da por tratadas no se aplicaron.** [E1] §2 L82 dice que «arranque en frío» pasa a «la app se abre con su proceso cerrado». Pero el término sigue sin glosa en U-N13.5 (Objetivo, L177) y en T-N13.5.1 (L181), y «en frío» está en T-N13.2.4 (L142). «Idempotencia» sigue como título de T-N13.6.3 sin la glosa prometida, y «carta muerta» no está definida en ningún lado. El «predicado de compatibilidad» (`T02` §2.5, L120) tiene glosa en §2, pero ningún tema trata el concepto. **Corrección:** aplicar las glosas en la primera aparición dentro de la unidad. Definir «carta muerta» (`MFG:L1225`). Decidir si el predicado entra en T-N13.4.3 o queda fuera, y declararlo.

**H-N13.4 · P2 · Forma: 27 de 30 temas tienen una sola pregunta guía.** [E1] El conteo de `?` en la columna «Guías» de `^| T-N13` da 27 temas con 1 y 3 temas con 2 (T-N13.1.1, T-N13.1.2 y T-N13.2.2). N10 §5.2 pide «al menos dos guías de producción o evaluación». N10 §5.5 pide además que se diga qué punto de la definición de terminado (`PA:L239`) se ejercita, y U-N13.1 a U-N13.5 evalúan con «identificación», «lectura comentada» o un ejercicio, sin ese punto. **Corrección:** completar la segunda guía de cada tema y anclar la evaluación de U-N13.1 a U-N13.5 a un punto de esa definición, o declarar «sólo identificación», como hace `ART:L733`.

**H-N13.5 · P2 · Hay jerga interna de la casa en el texto que se integra a la guía.** [E1] U-N13.2 dice «en contenedor y con turno» (L144), y §8 «con contenedor y turno» (L269). El turno es un procedimiento interno, y el pasante no lo tiene. U-N13.8 (Objetivo, L218) y §4.0 (L108) dicen «la plantilla de la fase 537». La fase es un id de la base de gestión, sin sentido para el lector: `REV:L76` la describe como «CI, paquetes 0.1.0, plantilla y app externa». §4.0 (L110) y la tabla de L112 dicen «la de la casa», aunque referido a versiones y no a la IA. No es P0 por la carta 003, pero AJ-4 marca «de la casa» como «raro» (`REV:L25`). **Corrección:** en el texto para la guía, «en un contenedor», «la app de plantilla de UICascaron (paquetes 0.1.0)» y «la versión que fija el framework en `e63fe48`». Los ids de fase quedan sólo en §6 y §8.

**H-N13.6 · P3 · El ancla de la vuelta atrás es débil.** [E1] T-N13.5.3 cita «sin “Listo” en dos cargas, vuelve a la anterior (`T02` §2.5)». `T02` §2.5 (L120-L124) es el predicado de compatibilidad, donde `bridge.ready` es el `Listo(version)`, y no dice nada de «dos cargas». Lo que sostiene la regla es `MFG:L468` («vuelve a `previous` tras dos cargas sin `Listo`»), `MFG:L836` y `01-Actualizacion-Sin-Tienda.md` §4.3 (L171). Algo parecido pasa en T-N13.5.2: *staging* no está en `MFG` §3.6 (L752-L760), sino en `MFG:L251` y L284. **Corrección:** cambiar las anclas.

**H-N13.7 · P3 · Hay una versión sin consultar, y era una sola consulta.** [E1] La tabla de §4.0 dice «`Microsoft.EntityFrameworkCore.Sqlite` | 10.0.11 | no consultado». `curl https://api.nuget.org/v3-flatcontainer/microsoft.entityframeworkcore.sqlite/index.json` → la última de la línea 10.0 es 10.0.16, y la última estable, 11.0.1 (2026-12-08). **Corrección:** completar la celda.

**H-N13.8 · P3 · Una ruta ambigua y un estado incoherente en §5.** [E1] EJ-N13.5 dice `…/Contracts/Puente/CatalogoDeCapacidades.cs` después de una fila cuyo prefijo es `POC/src/UICascaron.Shell/`. El archivo está en `POC/src/UICascaron.Core/Contracts/Puente/` (`find` → `./src/UICascaron.Core/…`). Además, §5 (L232) dice que lo de `POC/` sin salida registrada «cuenta como A CONSTRUIR hasta pasar G2», pero EJ-N13.2, .4, .5 y .8 van con «E», sin asterisco. **Corrección:** escribir la ruta completa y aclarar si E sin asterisco significa «lectura de código, no requiere corrida».

**H-N13.9 · P3 · U-3 frena temas que no existen, y falta una forma de captura de `IDEA`.** [E2] La pregunta U-3 dice que frena «la lista y el mapa de U-N13.8», pero U-N13.8 no tiene un tema de lista del día ni de mapa: el mapa remite a U-N9.5 y la lista sólo aparece como pregunta guía de T-N13.8.1. `IDEA:L118-L119` («un problema que ocupa un tramo … se registra con un botón que se prende al empezar y se apaga al terminar») no aparece en T-N13.8.1. **Corrección:** que U-3 apunte a T-N13.8.1, o sumar el tema. Mencionar el hallazgo por tramo en T-N13.8.1, o declararlo fuera.

**H-N13.10 · P3 · La corrección de concepto no consigna el aviso a quien pidió.** [E4] `REV:L58`: «Es una corrección técnica de la presidencia, que se le avisa a quien pidió». N13 §1.1 dice «Donde AJ-2 dice “blazor hibrido”, N13 lee eso», y no dice que la lectura es una corrección pendiente de aviso. No es P0: no la presenta como decisión de quien pidió, porque K-N13.2 la atribuye a UICascaron. **Corrección:** una línea en §1.1 con `REV:L58`.

## Tabla de anclas verificadas

| Clase | Anclas | Comando o cita | Resultado |
| --- | --- | --- | --- |
| E1 git | HEAD, árbol limpio, 6 archivos en el commit | `git -C …/UICascaron/UICascaron log --oneline -1` → `e63fe48 Merge pull request #7`; `status --porcelain` vacío; `diff --stat e63fe48` vacío; `ls-tree -r e63fe48` (DG, MFG, 02, 04, `Demo/README.md`, `Demo/global.json`) → 6; `.github` → `84f311b` | sostiene. El BLOQUEO de §0 se reprodujo: `-C UICascaron-Framework/UICascaron` → «no es un repositorio git» |
| E1 ls | 12 rutas de §5 y §4 | `ls -d` de `MauiProgram.cs`, `AndroidManifest.xml`, `ServidorDeContenido.cs`, `ContenidoPage.xaml.cs`, `CatalogoDeCapacidades.cs`, `declaracion-del-contenido.json`, `SincronizadorDelOutbox.cs`, `etapas/` (3 parches + README), `global.json`, `Directory.Build.props`, `README.md`, `LD/Concepts/Framework-Concept/Demo/` | 12 de 12 |
| E1 PoC | `global.json:L3-L4`; `Directory.Build.props:L26`, L32, L33; `MauiProgram.cs:L24-L52`; `AndroidManifest.xml:L12-L14`; `ContenidoPage.xaml.cs:L37-L43`; `CatalogoDeCapacidades.cs:L37-L49`; `declaracion-del-contenido.json` (`camera.capture` opcional); `README.md:L10-L12`, L16 | `sed -n` | 11 de 11 |
| E1 DG | L5-L9, L34, L63, L77, L129-L136, L145, L173-L179, L189-L192, L206-L213, L220, L240-L244, L275, L350, L401-L408, L431, L511-L512, L523 | `sed -n` | 23 de 23 |
| E1 MFG | L16, L143-L145, L207-L211, L219-L222, L350-L362, L815, L856, L1209, L1309, L1315-L1318; L752 | `sed -n` | 13 sostienen; L752 parcial (H-N13.6) |
| E1 T02/T04/ADR1 | `T02:L45-L47`, L55-L56, L63-L67, L85-L87, L93-L97, L109-L114, L163-L168; §2.5; `T04:L44-L46`, L51-L52; `ADR1:L35` | `sed -n` | 12 sostienen; §2.5 parcial (H-N13.6) |
| E2 PERFIL | L28, L38, L55, L57 | `sed -n` | 4 de 4 |
| E4 REV | L23 (fragmentos literales de AJ-2), L56-L57, L62, L68, L72-L77 | `cat -n` | sostiene; L58 no consignada (H-N13.10) |
| E2 PLAN | L92, L201, L229, L242, L257, L297, L310, L319, L345, L346, L451, L504 | `sed -n` | 12 de 12 |
| E2 ART/Plan | `ART:L142`, L145, L154, L691, L733, L1071, L1153, L1256; `grep -c N13 ART` → 0; `PM:L95-L97`, `PA:L72`, L191, L239, `PC:L231` | `sed -n`, `grep` | 14 de 14 |
| E2 IDEA/NI/KB-MESA | `IDEA:L113-L127`, L195, L196, L198; `NI:L52`, L104, L407; `KB-MESA:L289`, L293 | `sed -n`, `grep` | 9 de 9 |
| URL | `MS-HWV` (net-maui-10.0; monikers 9.0, 10.0 y 11.0) | «enables hosting arbitrary HTML/JS/CSS content in a web view»; «can intercept and respond to web requests … supplying local responses»; «Android does not support custom schemes»; sección «Invoke C# from JavaScript» | sostiene las 4 atribuciones |
| URL | `MS-HOST` (aspnetcore-10.0; la canónica es la 11.0) | «There's no offline support. If the client connection fails, interactivity fails»; «client-side in the browser on a WebAssembly-based .NET runtime»; «Razor components run directly in the native app (not on WebAssembly)»; tabla de modelos | sostiene las 4 atribuciones |
| URL | `NUGET` | Maui.Controls: 10.0.130 / 11.0.20; Components.WebAssembly: 10.0.16 / 11.0.1; EF Core Sqlite: 10.0.16 / 11.0.1 | sostiene (y completa H-N13.7) |

## Lo que revisé y está bien

1. **No hay nada privado.** No aparecen PushDispatch, MyAI, hosts ni enlaces a `KB/` en el texto para la guía (`grep`). `IA.Knowledge.Base` sólo se nombra en la cabecera y en §8.5, que es interno. Los datos viales van como ILUSTRATIVO.
2. **La corrección de UICascaron se aplica bien.** El contenido es Blazor WebAssembly en `HybridWebView`, y Blazor Hybrid queda como contraste con `MS-HOST`. La cita es por commit y por concepto. RelevamientoVial va como inexistente (`PERFIL:L28`). El endpoint de la guía 1 va como PROPUESTA (`REV:L73`).
3. **Los dueños están resueltos.** U-N4.8 está elevada como K-N13.1 con alias, sin cambiar ids. U-N3.7 remite a T-N13.6.5. El mapa espera a U-4, y T-N5.1.4 y la unidad de AJ-9 son prerrequisitos y no se repiten. La extensión, 37.827 caracteres, está dentro de 24.000-38.000.

Sigue: aplicación · aplicador N13
