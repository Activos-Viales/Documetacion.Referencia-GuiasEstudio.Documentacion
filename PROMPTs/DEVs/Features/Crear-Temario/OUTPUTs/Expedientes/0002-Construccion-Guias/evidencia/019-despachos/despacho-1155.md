# Despacho de la fase 1155 (anexo de la carta 019) · BORRADOR (carta 030)

- Pieza: 07-Aplicaciones-Moviles-UICascaron. TR = BR/Guias/07-Aplicaciones-Moviles-UICascaron/Trazado.md (TR-G7, 1.4). La guía va partida (TR §8):
  - **esta, la 1155 (G7-a):** U-N13.1 a U-N13.7, sin T-N13.4.4 (27 secciones), y el apartado «Si encontrás una falla o tenés una duda» en la parte 7 de T-N13.7.2 (TR §5);
  - **la 1180 (G7-b):** U-N13.8, T-N13.4.4 (EJ-N13.13, espera U-1), T-N13.8.4 y EJ-N13.11, .12 y .15, más el frontmatter (`00-Frontmatter.md`) y los conocimientos de MAUI y Blazor WebAssembly.
- Orden (TR §8): tanda 1, U-N13.1 a U-N13.4 en paralelo; tanda 2, U-N13.5 y U-N13.6, después de la tanda 1; U-N13.7 al final, después de U-N13.3 (usa EJ-N13.3). El ejecutor de U-N13.2 espera al de U-N13.1 (EJ-N13.1). Orden con `despuesDe` en el workflow.
- Archivos: BR/Guias/07-Aplicaciones-Moviles-UICascaron/U-N13.k.md; notas en …/Notas/. Plantilla: PL 0.4 (fase 1216), con la carta 019 §5.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Rigen sobre la carta 019 donde choquen. Cada pregunta guía lleva su pista (línea 10), y cada paso que se manda reproducir, su orden (línea 11). En RG/ no va nada de la bitácora (fases, turnos, sesiones, hosts, ids K-/P-/R-).
- DET: no hay archivo de N13 en CT/ARTIFACTs/Temas/; rige ART §5.7.1. N = CT/OUTPUTs/Bitacoras/Nucleos/13-Aplicaciones-Moviles-UICascaron.md.
- **Ya escrito, que la fase usa** (`ls`, 9/12): en BR/Guias/01-Arquitectura-NET-Clean/, U-N1.2, U-N1.10, U-N2.1, U-N2.7, U-N3.1, U-N3.3, U-N3.4, U-N3.6, U-N4.1, U-N4.6, U-N4.8, U-N4.9 y U-N4.10; en Complemento-Entorno/, U-N6.1 a U-N6.3. **Todavía no:** U-N5.2 y T-N5.1.4 (1149) y U-N6.6 (1150), que U-N13.7 necesita; son dependencias de la 1155 en la base. Las guías 3 y 5 (variantes B y C) van por remisión de una línea (TR §4), por id y marcadas para la etapa 6.
- **Fuentes y revisiones:** `UIC/` (DG, MFG, T01, T02, T04, T07, POC/, ADR1) en `e63fe48`; la plantilla, en la etiqueta **`v0.1.3`** (`c7b7ff4`; dependencia 1230); las rutas del receptor, en `b5a215a` (`Demo/DISENO-RED-Y-AUTENTICACION.md` §4.2 y §6.6). KUIC (`UIC/Conocimientos/Knowledge-App-Hibrida-OTA-Offline-First.md`) se cita (P-N13.3). LD/ en `19fa5b9` (EJ-N4.16 versionado); LE/ es público (carta 019 §4). Las capturas de la 1222 son de la 0.1.2 y se citan así; en la 0.1.3 la barra muestra el nombre de la app.
- **R-0009 sigue abierto** (el receptor como herramienta, fase 1231, jue 10/12): la guía lo cita como límite de la versión. El lector necesita el repo del framework para el receptor.
- **Imágenes** (ninguna nueva):
  - `fc-demo-build:f327f6144f9b`, ya usada (1185, 1222). Es la huella de `Demo/contenedor/Dockerfile` en `v0.1.3` (`sha256sum | cut -c1-12`, igual a la de `v0.1.2`; `scripts/imagen.sh` L12). La app compila adentro con `FC_CONTENEDOR=env scripts/guion.sh …`. Si `imagen.sh` pide otra huella, BLOQUEO: no se construye otra imagen;
  - `mcr.microsoft.com/dotnet/sdk:10.0.403` (EJ-N13.14) y `mcr.microsoft.com/playwright:v1.62.1-noble` (captura del contenido en el navegador, EJ-N13.3);
  - en hpdev, `android-emu:local` (API 33, WebView 109), ya usada.
- **Paquetes:** feed local con `scripts/paquetes.sh` desde `v0.1.3`, sin token (receta de `Insumos-Emulador-UICascaron.md`, pasos 1 a 3). Antes, borrar `uicascaron.*/0.1.3` de la caché NuGet propia. El primer paso del lector (`GITHUB_PACKAGES_TOKEN` con `read:packages` y `GITHUB_PACKAGES_USUARIO`) se escribe como lo da `Insumos-UICascaron.md` y queda SIN VERIFICAR. Copias propias de `keystore` y `nuget`; nunca las de UICascaron.
- **Carpeta de ejemplos:** RG/Ejemplos/07-Movil/ (EM/). Los E\* llevan `README.md` y `SALIDA.md`, sin `src/` (TR §9, E4); la app generada se arma fuera de RG/. Los E se citan por ruta y commit, sin carpeta.
- **Quién construye qué:**
  - ejecutor de U-N13.1: **EJ-N13.1** (E\*, `EM/EJ-N13.1-Compilar/`): `dotnet new uicascaron-app -n guia-movil` con la 0.1.3 y el build en contenedor (DG ej. 1, L275-L284, adaptado). Usa EJ-N4.16 sin construir;
  - ejecutor de U-N13.3: **EJ-N13.3** (E\*, `EM/EJ-N13.3-Contenido-Navegador/`): el contenido en el navegador (DG ej. 8, L401-L408), con captura de Playwright;
  - ejecutor de U-N13.5: **EJ-N13.6** (E\*, `EM/EJ-N13.6-Firmar-Y-Romper/`): claves, firmar, verificar y el índice alterado que no pasa (DG ej. 6, L350-L385). Si hay turno kvm, completa **EJ-N13.7** (abajo);
  - ejecutor de U-N13.6: **EJ-N13.14** (AC, `EM/EJ-N13.14-Envio-A-La-API/`, pasado de la 1180): ASP.NET Core con `POST /acciones/{accion}`, `POST /respuestas` y `GET /referencias/{conjunto}`; el autor sale de la identidad como en U-N3.6 (EJ-N3.15 por ruta relativa, sin copiar) y la clave de T-N13.6.3 hace que el mismo envío dos veces deje un registro. Se prueba con dos `curl` iguales. Lleva el props anidado `07-Movil/Directory.Packages.props`, que importa el raíz (Sqlite y WebAssembly 10.0.11): sonda de `restore` sin NU1605;
  - ejecutor de U-N13.7: **EJ-N13.10** (E\*, `EM/EJ-N13.10-Compuerta/`): la compuerta en verde y los tres parches de `POC/etapas/` en rojo (DG ej. 2 a 4), sobre `e63fe48` exportado con `git archive`, sin tocar el clon;
  - U-N13.2, U-N13.4 y lo demás: leen los E (EJ-N13.2, .4, .5, .8) y EJ-N4.15 como contraste.
- **EJ-N13.7, la vuelta atrás.** La 1222 no corrió `publicar sin-listo` ni capturó «current / previous» tras V2 (SALIDA.md L32, SIN VERIFICAR). Con turno kvm, el ejecutor de U-N13.5 lo corre con la 0.1.3 y suma capturas rotuladas «0.1.3»; sin turno, T-N13.5.3 no lo escribe como corrida y queda para la 1180. Emulador: `pedir_turno_perfil('kvm','workspace-dev-9d',189,2,4,now()+interval '75 minutes','1155 G7-a emu')`, después `recurso.sh emu levantar guias-emu-1155 …` con puertos propios (no 5042/6092) y al final `bajar` y `cerrar_turno`. Canal propio en i9dev con turno (puerto libre, no 8099); la captura no lleva IP ni tailnet.
- **T-N13.6.5, la cuenta:** sin Keycloak (ver «Para la presidencia»), «Esta app no usa cuenta» (captura 5 de EJ-N13.9) y el ingreso de DG ej. 10 SIN CAPTURA. Con respuesta, se captura DG ej. 10.
- **El apartado de fallas** (T-N13.7.2, parte 7): las direcciones ya existen (`Insumos-UICascaron.md`, 8/12 21:50) y van en lugar de los marcadores: issues con la plantilla «Falla» (`.github/ISSUE_TEMPLATE/falla.yml` en `v0.1.3`), Q&A e Ideas en Discussions y la wiki, publicada (200 y «Fallas y dudas», 9/12). El permiso: el pasante le pasa su usuario a su tutor y lo da de alta el responsable; sin el alta, lee pero no escribe. Sin datos del organismo.
- **Cómputo:** todo `docker run` con Gestion/herramientas/infra-db/correr-con-turno.sh (build MAUI: perfil prioritario, sólo i9dev tiene la imagen); nombres `guias-g7-…`; nunca un contenedor ajeno (`fc-android-emu-hpdev` es de UICascaron).
- **Decisiones de quien pidió:** P-1 no toca la pieza. P-7 sin respuesta: EJ-N13.14 no cita `LD/Guides/RestAPI` (sin versionar) y remite a U-N3.1 por id; con respuesta, se cita con su revisión. P-2, P-3, P-4 y P-6 no tocan la pieza: ninguna clave ni modelo.
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza (P-5 sin respuesta).
- Cotejo con TR §3 y §8. Ejemplos por capítulo:
  - U-N13.1: EJ-N13.1 (E\*, esta fase), EJ-N4.16 (E\*, LD, lo usa);
  - U-N13.2: EJ-N13.1, EJ-N13.2 (E, `Sh/`), EJ-N4.15 (E\*, LE, contraste);
  - U-N13.3: EJ-N4.16, EJ-N13.4 (E), EJ-N13.3 (E\*, esta fase); 3.5 sin ejemplo (`Co/Program.cs`);
  - U-N13.4: EJ-N13.5 (E); EJ-N13.13 (AC) es de T-N13.4.4, en la 1180;
  - U-N13.5: EJ-N13.6 (E\*, esta fase), EJ-N13.7 (E\*, 1222; vuelta atrás si hay kvm);
  - U-N13.6: EJ-N13.8 (E), EJ-N13.14 (AC, esta fase), EJ-N13.9 (E\*, 1222);
  - U-N13.7: EJ-N13.10 (E\*, esta fase), EJ-N13.3.
- **Al terminar no queda nada encendido.** Cada ejecutor, antes de su texto final, corre `docker ps --filter name=guias-` en i9dev (y en hpdev si usó el emulador), frena lo que levantó y cierra sus turnos. Su nota lo dice en una línea. Hoy no hay ningún `guias-` en hpdev (`docker ps -a`, 9/12).

## Decisiones de la presidencia (9/12 10:5x), que rigen sobre lo de arriba

1. **Keycloak** (`quay.io/keycloak/keycloak:26.7.5`, en i9dev) es software de terceros: la presidencia lo pregunta a quien pidió (P-8), con vencimiento a las 13:45. **Sin respuesta rige la rama sin cuenta** (T-N13.6.5: «Esta app no usa cuenta», con la captura 5 de EJ-N13.9, y el ingreso de DG ej. 10 SIN CAPTURA). Con un «sí», se captura DG ej. 10 en un contenedor propio con turno, sin datos reales, y se borra al terminar.
2. **El emulador de hpdev** (INFRA, 9/12 11:0x): de 13:40 a 14:55 (INFRA, 11:1x; la fase se adelantó), con turno kvm y `recurso.sh emu levantar|bajar`. **El ejecutor de U-N13.5 hace esa parte primero, apenas arranca, y baja el emulador antes de las 15:20**, porque desde esa hora hpdev queda para otra sesión y tiene techo de 2 CPU. Si a las 15:15 no terminó, lo baja igual, y lo que falte de la vuelta atrás de EJ-N13.7 pasa a la 1180, con BLOQUEO en sus notas. Ningún otro ejecutor usa hpdev.
3. **Las dos plantillas** quedan en `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Plantillas/` hasta la cohesión, como en las otras guías.
4. **La previsión** sube de 1.065 a unos 1.400, con la tarifa medida (la presidencia avisa a INFRA). El vigía avisa al 85 % del tope.
5. **Las dependencias** las controla `puede_lanzar`. Si al escribir U-N13.7 faltan U-N5.2 o U-N6.6, se remite por id y no se espera.

## Decisión de la presidencia (9/12 12:4x), que rige sobre lo de arriba

6. **El emulador lo maneja un ejecutor propio, que arranca al abrir la fase.** U-N13.5 está en la tanda 2, y la ventana del emulador no espera a la tanda 1. Este ejecutor hace sólo la vuelta atrás de EJ-N13.7, con las reglas de la decisión 2:
   - turno kvm, `recurso.sh emu levantar|bajar`, puertos propios y capturas rotuladas «0.1.3»;
   - **sin corte a las 15:20** (INFRA, 9/12 12:4x: hpdev queda libre desde esa hora, y esto rige sobre el corte de la decisión 2): sigue hasta terminar, siempre dentro de la fase. Al terminar baja el emulador y cierra el turno. Sólo si no puede terminar, lo que falte pasa a la 1180, con BLOQUEO;
   - escribe `Notas/EJ-N13.7.emulador.md`, de 2.500 caracteres como máximo.

   El ejecutor de U-N13.5 construye EJ-N13.6 en la tanda 2, lee esa nota para EJ-N13.7 y no usa hpdev. La mesa de escritura de U-N13.5 espera a los dos.
7. **P-8 (Keycloak), vencida a las 13:45 sin respuesta** (presidencia, 13:4x). Es software de terceros, así que no se aplica solo: **rige la rama sin cuenta** (decisión 1). T-N13.6.5 dice «Esta app no usa cuenta», con la captura 5 de EJ-N13.9, y el ingreso de DG ej. 10 va SIN CAPTURA. No se levanta ningún Keycloak. La pregunta sigue abierta para la 1180.
