# G7E-1 · Lectura de UICascaron 0.5.0 para la guía 7 (1953)

Fase 1953, sáb 19/12/2026, 09:00-09:11. Sólo lectura; las 48 capturas, vistas. `G7` = fuentes `07-Aplicaciones-Moviles-UICascaron/`; `RG` = repositorio de las guías; `AM` = `RG/Guias/07-…/Aplicaciones-Moviles-UICascaron.md`; `EJ` = `RG/Ejemplos/07-Movil`. Las rutas sin sigla son de UICascaron en `v0.5.0`. «Por lectura» = no corrió.

## 1. La versión, en verde

- `v0.5.0` → `e91bd96` (PR #32, 18/12 20:50). Nota: «Paquetes 0.5.0: estilo por defecto […] y reemplazable (ADR-0003)». API, `paquetes.yml/runs`: `50413533756 · v0.5.0 · e91bd96 · push · completed · success` (23:52Z). **VERDE.**
- `paquetes.props` 0.5.0; `puente.json` y `contrato.json:L2` 2.2.0; `version-cascaron.props` 2.0.0/2 → 2.2.0/4.
- `EJ/Directory.Packages.props`: **no cambia ninguna versión de paquete** (`Demo/Directory.Build.props` sin diff); cambia el texto «v0.2.0» de L5, L17, L24 y L26. `grep '0\.2\.0' EJ`: 89 líneas en 15 archivos; fuera de README y SALIDA, sólo el `.csproj:L20` de EJ-N13.14.

## 2. El diff 0.2.0 → 0.5.0 (112 archivos, +6379 −824)

Plantilla: `plantilla.sh` +9; su README, sin diff. Guiones: `guion.sh` +98 −20, `tokens.py` nuevo. Demo/src: 44 archivos; Kit 10. Puente: `contrato.json` +41. Receptor: las fotos. Documentación: `02-…` +56, `07-…` +57, `Demo/README.md` +82, ADR-0003. De 199 rutas citadas, 43 tienen diff; las citas con línea van contra las tres bases, que no se mueven.

- **0.3.0:** `IngresoDelCascaron.targets:L14-L17, L29, L62`: `FcDesbloqueo` es `Ninguno` por defecto («no se ofrece y auth.enableUnlock contesta -32002») o `Sistema` (obligatorio; pide Android 11 y bloqueo de pantalla, o la app no abre). `MainActivity.cs:L18-L22`: FLAG_SECURE. `02-…:L196-L199`: puente 2.1.0. `guion.sh:L71`: `FC_DESBLOQUEO`.
- **0.3.1:** `guion.sh:L75-L78` `FC_PREFIJO` (por defecto `fc-demo`), `L82-L90` `FC_SESION` (no borra lo ajeno: corta), `L34, L73` `FC_CLAVE`.
- **0.4.0:** `02-…:L253-L280` (§2.9: `camera.capture {maxLado, calidad}`, `camera.discard`, -32003, `envio.fotos`); `Demo/README.md:L608-L650`; `RecepcionDeFotos.cs:L15` (PUT `/respuestas/{clave}/fotos/{id}`); `AndroidManifest.xml:L19-L20` (CAMERA y WRITE_EXTERNAL_STORAGE: **cinco permisos, dos pedidos en el uso**); `CatalogoDeCapacidades.cs:L68`. El envío suma `Fotos` opcional: EJ-N13.14 no cambia, por lectura.
- **0.5.0:** ADR-0003 §2 (L44-L70) y §6; `Guia-De-Estilo.md` §7 (L363-L431); `estilo/ejemplos/` (alternativo y sin contraste); `tokens.css:L14, L28` (`--secundario` #1F5FA6 → #57534E; `--primario` #7B3A7A → #1D5E84); `Tokens.xaml:L30`; `EstiloDelCascaron.targets`.

## 3. El estilo en nuestros ejemplos

- **¿python3 al compilar? No.** Los dos targets corren sólo con `'$(UICascaronEstilo)' != ''` (`UICascaron.Content.Kit.targets:L43`, `EstiloDelCascaron.targets:L23`). **¿Versionar `estilo.css`? No:** sólo existe con `UICascaronEstilo` (guía de estilo §7.4).
- **«Alcanza con subir» vale para los colores.** El paquete trae `tokens.css`; la barra, la navegación y el teclado están en `MainLayout.razor`, `app.css`, `index.html` y `Estilo/Tokens.xaml`, que la plantilla **copia** a la app (`plantilla.sh:L70, L102-L110`). Nuestros ejemplos generan la app de cero: toman todo. Una app ya generada los toma de la plantilla nueva: va en `G7/U-N13.7.md:L121`.
- **Nada lo pisa.** `EJ` no tiene `.css`, `.razor`, `.xaml`, `index.html` ni `tokens.json` (find: 0); grep de `UICascaronEstilo` y de colores: 0; ningún SALIDA edita hojas.
- **La barra nativa no se oculta en la 0.5.0 (por lectura).** `ContenidoPage.xaml` no tiene diff y su L8 sigue con `<ToolbarItem Text="Diagnóstico" …>`; `App.cs:L61-L63` arma la `NavigationPage` con `Primario`; `HasNavigationBar="False"` sólo está en `ArranquePage.xaml:L7`. El menú ⋮ trae «Versiones» y «Sesión» (`MainLayout.razor:L58-L64`), no «Diagnóstico». **En el teléfono siguen dos barras, y «Diagnóstico» se toca donde la guía dice.** No coincide con la premisa de D85 y D86; lo confirma la 1954 en el emulador.
- **Las 48 capturas: cambian las 48.** Con puente 1.3.0 o 1.4.0.

| Capturas | Hoy | Con la 0.5.0 |
|---|---|---|
| EJ-N13.3: `01`, `e63fe48/01`, `02`, `10` | Inicio: cabecera verde, pestañas arriba, «En línea» dos veces | Barra blanca con chip y ⋮; navegación abajo; el estado una vez |
| `03`, `05`, `06`, `14` | Formulario; `14`: «No disponible: Esta versión…» | Campos a todo el ancho; `14`: «La foto llega en una versión próxima de la app.» y «Detalle técnico» (`Formulario.razor:L169`) |
| `04`, `11-actas`, `11-red`, `12-actas`, `12-red`, `13` | Banda y pie con «Por enviar», «Enviar ahora» y motivo | Chip y detalle de envíos; «Por enviar» neutro |
| `07`, `08`, `09` | Capacidades, incompatible, sin puente | El marco; `08`, otras versiones |
| `21`, `23`-`25`, `26`, `26a`-`26d`, `27` | Sesión e ingreso; «el municipio» | Marco y texto; la sesión, sólo en Inicio |
| `22`, `28` | El desbloqueo ofrecido | **Ya no existen** en el recorrido (trae `22-…-del-sistema`, `29`, `30`) |
| EJ-N13.7: `0.1.3-1/3/4`, `0.1.5-1/3/4`, `1`, `2`, `4` | Emulador: barra nativa, cabecera verde, pestaña «Inicio» | Barra blanca y navegación abajo, un solo destino; la nativa sigue, en #1D5E84 |
| `0.1.3-2/5`, `0.1.5-2/5`, `3`; EJ-N13.9 `5` | «Diagnóstico» | Sólo el color de la barra (`DiagnosticoPage.xaml` sin diff) |
| EJ-N13.9: `1` a `4` | Bandas de red y pie | Como EJ-N13.3 |

  Las de EJ-N13.7 llevan la versión en el nombre: se suma el juego `0.5.0-*`. El recorrido trae 36 nombres; `13-camara-foto` y `14-camara-negada` repiten número con dos nuestras.
- **Textos que quedan falsos**:
  - «En línea» fijo arriba: `U-N13.6:L891, L903` → `AM:L4566, L4578`. «Por enviar» en el pie: `U-N13.3:L574, L635`; `U-N13.6:L198, L212, L289, L922` → `AM:L1990, L2051, L3873, L3887, L3964, L4597`.
  - «No disponible»: `U-N13.4:L248, L301, L306, L310, L366` → `AM:L2577, L2630, L2639, L2695`.
  - Barra y color: `U-N13.5:L132` → `AM:L3035`; `U-N13.2:L454` → `AM:L1160`. Tokens: `U-N13.3:L269, L579`; `U-N13.1:L280-L283`.
  - «Diagnóstico»: 32 líneas en G7 y 32 en `AM` (L857 a L4748), no 48. **Siguen ciertas** mientras la barra nativa siga.
  - El desbloqueo ofrecido: `U-N13.6:L1073, L1177`; `U-N13.1:L26`. «0.2.0»: 55 líneas en G7.

## 4. Los criterios del Knowledge (§6) para la 1957

- A 360 × 800, con el guion de §5.2: C-2 (lo fijo, menos del 20 %), C-3 (navegación abajo, 3 a 5 destinos), C-16 (`campoVisible`), C-17 (`chicos`, 48 × 48), C-18 (`recortes` y `altoRenglon` al 200 %), C-20 y C-21 (4,5:1 y 3:1), C-23 (escala de grises), C-24 (`role="status"` vacío).
- Por búsqueda en hojas y marcado: C-4, C-11, C-14, C-15, C-19, C-22, C-25, C-26.
- Por inventario de textos y capturas: C-5 (un indicador y un aviso), C-7, C-8, C-10, C-12.
- Sólo en el teléfono o el emulador: C-1 y C-31.

Antes, la 1957 lee §3.3 (qué mal diseño pasaría cada medida).

**Choques con la guía 7.** C-1 y C-31: la guía enseña a llegar a «Diagnóstico» por la barra nativa (`U-N13.2:L454`; `U-N13.5:L652-L655`) y la 0.5.0 la mantiene. C-12: la guía hace leer versiones y nombres de capacidades en Inicio (`U-N13.5:L90`; `U-N13.4:L248`), y la cabecera sigue con «contenido @Version» (`MainLayout.razor:L29`). C-3: la app de la plantilla tiene un solo destino. Se miden y van a §7.

## 5. El desbloqueo y el teléfono: hace falta

Sólo el g42 muestra las dos barras, el diálogo del sistema y el permiso de la cámara. La 1955:
1. La app de la plantilla 0.5.0 con `FC_DESBLOQUEO=Ninguno`: Inicio y «Diagnóstico», capturables.
2. La cámara, con la PoC (la plantilla no trae Formulario): el diálogo, «Ahora no» (banda, -32003), la foto y `guion.sh respuestas` con el `.jpg`.
3. `FC_DESBLOQUEO=Sistema`: FLAG_SECURE deja en negro toda captura de la app. Va sin captura: `logcat` (`FC`), la captura negra como prueba y los pasos de `Demo/README.md:L508-L530`; se ilustra con las `22`, `23` y `30` del navegador, dichas simuladas.

**Pedido:** `Sistema` exige bloqueo de pantalla y el g42 estaba «sin pantalla de bloqueo» (RUA-3:L49). Ponerle un PIN lo decide la presidencia.

La llave del APK vive en el volumen `$FC_PREFIJO-keystore`: con otro prefijo cambia, y `com.ejemplo.guiamovil` se desinstala antes. Al final queda la de `Ninguno`, que no depende del PIN (propuesta). Orden del lector: `FC_DESBLOQUEO=Sistema FC_RID=android-arm64 FC_URL_CANAL=https://<receptor>:8099 scripts/guion.sh apk`. **De la 1956 dependen del teléfono** `U-N13.6:L1073, L1177`, el párrafo de la cámara de T-N13.2.2 y las secciones nuevas de EJ-N13.7 y EJ-N13.9.

## 6. La cámara, sin construir T-N13.4.4

- `AM:L930, L1003` (`U-N13.2:L224, L297, L337`): «tres permisos, ninguno pide nada» vale para `e63fe48`; con la 0.5.0 son cinco y dos se piden en el uso. `AM:L1005`: «ILUSTRATIVO: no está en ninguna revisión» es **falso** (`AndroidManifest.xml:L19`). `AM:L1011`: el pase a T-N13.4.4 sigue; el contrato ya está en `02-…` §2.9.
- `AM:L471, L505, L1019` valen si dicen «en un contenedor anterior a la 0.4.0».
- Aviso P12 de EJ-N13.10 §11 (`SALIDA.md:L1702`): es de la v0.2.0. El catálogo ya trae `camera.capture` y `Empaquetador.cs:L201` sólo avisa si falta: no debería salir.
- «camara-no-disponible» sigue siendo el ejemplo de la opcional ausente (el simulador no trae la cámara sin `?camara=1`), pero **su orden falla**: `camara-no-disponible.mjs:L66` exige «No disponible». El motivo «Esta versión de la app no trae…» sigue en `BridgeSession.cs:L158`, dentro de «Detalle técnico».

## 7. «Para UICascaron»

| Asunto | En la v0.5.0 |
|---|---|
| Aviso P12 de `camera.capture` | Resuelto por lectura; sale si la 1954 no lo ve |
| README de la plantilla sin `FC_INGRESO` ni `cuenta-nueva` | **Queda** (sin diff; grep 0) |
| 76 y 40 frente a 108 | **Queda** (`Developer-Guide.md:L406`, `Demo/README.md:L163`); el recorrido pasó de 104 a 162 líneas de `comprobar`: 108 tampoco vale, mide la 1954 |
| `adb reverse` para P11 | **Queda:** 0 menciones en `Demo/scripts` y en los `.md` |

Candidatos nuevos, por lectura: la barra nativa (§3); `EstiloDelCascaron.targets:L16` busca `scripts/tokens.py`, que `plantilla.sh:L32` no copia: `UICascaronEstilo` fallaría en el contenedor nativo de una app generada; el destino único de la plantilla.

## 8. Clase C. El temario, pregunta al PO

**C** (§2 del plan), hipótesis hasta la 1954: falla una orden enseñada (§6) y cambian de sentido los permisos (T-N13.2.2), el catálogo (T-N13.4.2) y el desbloqueo, que ya no se ofrece por defecto (T-N13.6.5). El puente sigue compatible y el receptor sólo suma.

**Filas** de `RG/00-Temario/README.md`: L467 («cámara, micrófono y ubicación no»), L476 («declara `camera.capture` como opcional sin tenerla») y L487 («se desbloquea con la seguridad del teléfono»), con sus pares en el `ART` y en `LG-07.def.json`. L478 (T-N13.4.4) no se toca. Glosario: nada.

**Pregunta, sin resolver:** entendí que cambia la descripción de tres filas, no la cuenta de temas, y que una C que toca el temario es del PO. ¿Se reescriben, o se anclan a `e63fe48` como L478?

## 9. El despacho

| Fase | Qué hace | Archivos |
|---|---|---|
| 1954 (i9dev) | EJ-N13.1 con `@0.5.0`; EJ-N13.3 (recorrido, el `.mjs` corregido y `?camara=1`); EJ-N13.6; EJ-N13.10 con `FC_BASE_REF=v0.5.0`, verde y rojo; receptor con fotos; EJ-N13.14; EJ-N13.7 y EJ-N13.9 en el emulador | `EJ/*/SALIDA.md` y README, `capturas/`, `Directory.Packages.props`, el `.csproj:L20`, el `.mjs:L64-L66` |
| 1955 (g42) | §5 | `capturas/` de EJ-N13.7 y EJ-N13.9 |
| 1956 | §3 y §6; «Versiones» (`U-N13.1:L26`); la subida (`U-N13.7:L121`); el estilo y su reemplazo; las filas de §8 si el PO aprueba; lámina y armado | `G7/U-N13.1` a `.7`, `LG-07.def.json`, `AM`; `ART` y `00-Temario`, condicional |
| 1957 | §4, en las capturas nuevas y en el navegador | — |

**Estimados** [SIN MEDIR]: la 1954 queda corta en 135 (suma el emulador, 19 capturas): 165, bajo su tope de 169. La 1955 (100) alcanza si `adb reverse` anda a la primera. La 1956 (200) alcanza: «Diagnóstico» no se reescribe. La 1957 (110), justa. 1958 y 1959, sin cambio.
