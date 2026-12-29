# RUA-1 · Lectura de UICascaron 0.2.0 para la ronda (1711)

Fase 1711, vie 18/12/2026, 12:50. Sólo lectura (`fetch`, `git show` y `diff`, grep, API de GitHub). Siglas: `G7` = `07-Aplicaciones-Moviles-UICascaron/` de las fuentes; `RG` = repositorio de las guías; `AM` = `RG/Guias/07-…/Aplicaciones-Moviles-UICascaron.md`; `ART` = `ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`.

## 1. ¿Salió? Sí: la 0.2.0, en verde

- **Etiqueta.** `v0.2.0` (`1ec0444` → `252f9ca`, 18/12 12:14), en `ls-remote origin`. Nota: «Paquetes 0.2.0: ingreso Api (ADR-0002, pieza B), puente 2.0.0 y auth.session 2.0.0». `origin/main` = `252f9ca` (0 commits después).
- **Paquetes.** API, `paquetes.yml/runs`: `50324227543 · v0.2.0 · 252f9ca · push · completed · success` (15:16Z).
- **La guía cita la 0.1.5,** no la 0.1.6: `G7/U-N13.1.md:L26` («etiqueta `v0.1.5` (commit `492255b`)») y L32; `grep -c '0\.1\.6' G7/U-N13.*.md` da 0. Son dos versiones de atraso, el tope de la regla.
- **El aviso, comprobado en la etiqueta.** `declaracion-del-contenido.json`: `compatibleConPuente` de `>=1.4.0 <2.0.0` a `>=2.0.0 <3.0.0`, y `auth.session` (`>=2.0.0 <3.0.0`) pasa de `optional` a `requires`. `versionado/puente.json` 2.0.0; `contrato.json:L536` 2.0.0; `VersionDePaquetes` 0.2.0. `IngresoDelCascaron.targets`: `FcIngreso` vale `Ninguno` por defecto; `FcModoDeIngreso`, o `FcOidcAutoridad` sin `FcIngreso`, dan `<Error>`; `Api` exige `https://` y un host que no termine en `.invalid`. `guion.sh:L110` corta con `FC_OIDC_EMISOR` (exit 2); `cuenta-nueva` en L266; `servir` pasa `--ingreso-api` (L280-L281). `Demo/infra/keycloak/` borrada (2 archivos, 290 líneas). Sin desbloqueo con `Api`: `07-Red-Y-Autenticacion.md` §2.4.3 y `Demo/README.md:L505`. **No hallado:** el literal «puente-2»; `Demo/semilla/indice.json` dice `"puenteMayor": 2`. Lo mira la 1712.
- **Citas viejas** (fuente → armado):
  - Keycloak: `G7/U-N13.6.md:L1055` → `AM:L4709`; `RG/Ejemplos/07-Movil/EJ-N13.9-Red-Y-Cuenta/SALIDA.md:L52` (ahí también `FC_OIDC_EMISOR`). ROPC y «emisor de ensayo»: `U-N13.6:L1023, L1025, L1136, L1147` → `AM:L4677, L4679, L4790, L4801`; `ART:L1338` → `RG/00-Temario/README.md:L487`.
  - `FcModoDeIngreso`, `FcOidcAutoridad`: 0 citas.
  - Puente 1.x y `compatibleConPuente`: `U-N13.3:L616, L642, L645`; `U-N13.4`, 22 líneas, de L271 a L566; `U-N13.5`, 8 líneas, de L297 a L701; `U-N13.6:L827`; `U-N13.7:L572, L577`; `Plantillas/Plantilla-Publicacion-De-Contenido.md:L29, L33`; `Plantilla-Capacidad-Del-Puente.md:L11, L47, L67, L70`. En `AM`, 36 líneas (de L2027 a L5408). `LG-07.def.json`, de L341 a L353.
  - `auth.session` como opcional: `U-N13.4:L261, L277, L321`; `U-N13.2:L268, L294-L297`; `U-N13.6:L1019, L1033, L1158`; `ART:L1327` → temario L476; `LG-07.def.json:L324, L350, L501`.
- **El túnel de la 1713. Por lectura, sí.** `UICascaron.Shell.csproj:L91` da de ejemplo `-p:FcCanalUrl=https://xxxx.trycloudflare.com`; `FcReceptorUrl` sale de `FcCanalUrl` (L108) y `FcApiUrl` de `FcReceptorUrl` (targets). La URL del túnel pasa las dos reglas (https; no es `.invalid`), y el receptor con `--ingreso-api` es la API. La red del APK de depuración confía en las CA del sistema (`Red/ConCaDeDemo/network_security_config.xml`: `<certificates src="system" />`). **La nota P11 dice lo mismo:** `guion.sh:L71-L80`, sin líneas de P11 ni de `tunel` en el diff 0.1.5→0.2.0. Tres reparos: (a) `tunel` es `solo_en_el_framework` (L123-L125, L322): en una app de la plantilla falla; va desde `Demo/` del clon, o con `FC_URL_CANAL` a mano; (b) la URL es efímera y queda compilada: primero `tunel`, después `apk`; (c) la clave de `cuenta-nueva` viaja por un medio público: cuenta descartable, y fuera de las capturas. Si falla, el teléfono muestra el contenido con `Ninguno` y el ingreso corrido queda en la 1712.

## 2. El diff (0.1.5 → 0.2.0)

`git diff v0.1.5 v0.2.0 --shortstat`: 97 archivos, +4236 −1074 (desde la 0.1.6: 93, +4151 −1052).

| Zona | Archivos, + y − | Lo que importa |
|---|---|---|
| `Demo/plantilla` | 2, +25 | `template.json`: `chmod` posterior (R-0020, de la 0.1.6) |
| `Demo/scripts` | 4, +112 −33 | `guion.sh` +98 |
| `Demo/src` | 43, +1129 −337 | `Auth/`, declaración, contrato, `recorrido.mjs` (+81 −50) |
| `Demo/tools` (receptor) | 6, +554 −23 | `IngresoApi/` (3 archivos nuevos); `RecepcionDeRespuestas.cs`: sólo comentarios |
| Documentación | 14, +1139 −197 | `07-Red…` +167 −74; ADR-0002 |

- **Las tres bases.** Las citas van a `e63fe48`, `c7b7ff4` y `b5a215a`, que no se mueven. Lo que citan cambió de sentido: el ejercicio 10 de `Developer-Guide.md` es ahora «Red y cuenta» con `cuenta-nueva` y `FC_INGRESO=Api` (L430-L446), sin Keycloak.
- **Sin cambio:** `MauiProgram.cs`, `Demo/Directory.Build.props`, `global.json`.
- **El contrato de EJ-N13.14.** `POST /respuestas` no cambia de forma. Pero el ingreso Api emite tokens opacos y el dueño es `api:{id}`; EJ-N13.14 valida un JWT con `sub`, que hoy corresponde a `Oidc` (teoría). De `DISENO-RED-Y-AUTENTICACION.md` (102 líneas) sale `keycloak.sh`.
- **Reportes.** R-0020, «cerrado en los paquetes 0.1.6»; R-0011, por el PR #21 (`cascaron.yml`); ninguno nombra la 0.2.0.

## 3. N34: publicado

La 1708 dejó la ADR-0002 (`482d621`, PR #25, 15/12 13:47) y el PR #28 `auth/ingreso-api` (`252f9ca`, 18/12 12:14; 23 commits), etiquetado como v0.2.0.

**Supuesto:** el «ejemplo 10» de N34 es el ingreso con cuenta, el ejercicio 10 del framework, que en la guía es EJ-N13.9 y T-N13.6.5; EJ-N13.10 es la compuerta. Cambia: `U-N13.6:L1055` («El ingreso con cuenta queda SIN CAPTURA… Keycloak») pasa a mostrarlo corrido con `Api`; L1023, L1025, L1136 y L1147 dejan Keycloak y ROPC como teoría (`Oidc`: «compila y queda sin verificar», targets); se suma la limitación del desbloqueo.

## 4. N33: no publicada

`Lab-Documentos` es público (`private=false`), pero `git log origin/main -- Guides/RestAPI` sale vacío y `ls-tree origin/main Guides/` no la trae. Está en el PR #86 (`docs/guia-restapi` → `main`, abierto) y el #87 (abierto, sobre esa rama). Las guías no la citan hoy: `grep -rn RestAPI`, 0 fuera de `Notas/` y `Cohesion/`, y 0 en `RG`; D3 (`Decisiones-Presidencia.md:L15`) sacó esos ejemplos. **La guía 1 queda como está.** Si el #86 se fusiona antes de la 1714, vuelve con D3; si no, espera.

**N24.** El folio 041 (L23) sólo aprueba la guía 5 y sus láminas. Sin marcas de aprobación pendiente en `RG/Guias/05-*` ni en sus fuentes (grep): no pide texto.

## 5. Clase C. El teléfono va

- **C** (§2 del plan): la declaración del contenido que enseña U-N13.4 cambia de sentido, el contrato del puente pasa a 2.0.0, el receptor suma un ingreso y una orden de `guion.sh` corta. Trae además el arreglo A de la 0.1.6 (R-0020). Hipótesis hasta la 1712.
- **1713, sí:** cambia lo que va dentro de la app (`Demo/src`, puente, receptor y declaración), y N34 pide el ingreso corrido. `tailscale status`: `hpdev … active`. No comprobé el g42 ni `adb`.
- **Depende de la 1713:** el ejemplo de T-N13.6.5 (`U-N13.6:L1053-L1055`), la sección nueva de EJ-N13.9 y, si se recaptura, v1→v2 de EJ-N13.7 (`U-N13.5:L92-L152, L627-L674`). **Se escribe antes,** con las capturas que hay: U-N13.1, U-N13.4, U-N13.7, el `chmod`, Keycloak a teoría, las plantillas y la fila del temario.

## 6. Lo que tocaría, frente a la 2.2

| Fase | Archivos |
|---|---|
| 1712 | `RG/Ejemplos/07-Movil/`: sección nueva en `SALIDA.md` y README de EJ-N13.1, .3, .6, .9, .10 y .14; `Directory.Packages.props:L5, L17, L24, L26`; `EJ-N13.14/…/Hallazgos.Receptor.csproj:L20` |
| 1713 | `RG/Ejemplos/07-Movil/EJ-N13.9-Red-Y-Cuenta/capturas/` y `EJ-N13.7-V1-A-V2/capturas/` (archivos nuevos) |
| 1714 | Fuentes: `G7/U-N13.1` a `U-N13.7` (líneas de §1 y del Inventario §1), las dos de `G7/Plantillas/`, y **`ART:L1327, L1338`**. `RG/Guias/07-…/LG-07.def.json` |
| 1715 | Armado: `AM`, las dos plantillas, `LG-07.svg` y PNG en `RG/Guias/07-…/`, **`RG/00-Temario/README.md:L476, L487`** |
| 1716 | **`RG/CHANGELOG.md`** (entrada nueva; L6 es «Sin publicar · temario 2.2») |

`git -C RG diff --stat origin/main construccion/2.2`: 95 archivos, en `Ejemplos/01-Clean` (39), `Ejemplos/06-Capa-IA` (34), `Guias/06-Capa-IA` (9), `Guias/01-…` (7), y `00-Temario/README.md`, `Anexos/Glosario.md`, `CHANGELOG.md`, el `Directory.Packages.props` de la raíz, `02-Mapa-Conceptual/` y `tools/`. Nada de `Guias/07-*` ni de `Ejemplos/07-*`. De D59 a D67: `06-Capa-IA/U-N12.4.md`, las fuentes de EF de la guía 1 y el `ART` (347 temas).

**No es sólo la guía 7.** Se cruza con la 2.2 en tres archivos: `ART` (dos filas de N13), `00-Temario/README.md` y `CHANGELOG.md`. No toca la guía 1 (N33 sin publicar), el glosario (0 entradas con Keycloak o ROPC) ni el `Directory.Packages.props` de la raíz. Las dos filas cambian descripción, no la cuenta de temas; §2 del plan deja al PO una C que toca el temario, y N34 ya es decisión suya: lo pesa la presidencia.

## 7. El despacho

- **1712** (contenedores con turno; feed local de `v0.2.0`): EJ-N13.1 con `@0.2.0`, `ls -l scripts/` sin `chmod`; EJ-N13.10 en verde y con el rojo provocado; EJ-N13.6 sin `chmod`; EJ-N13.3 (el recuento cambia: el incompatible pasa a 3.0.0); el ingreso sencillo (`cuenta-nueva`, `FC_INGRESO=Api … servir`, ingreso por `curl`); los cortes de la migración (`FC_OIDC_EMISOR`, `-p:FcModoDeIngreso`); EJ-N13.14 contra la 0.2.0; el canal con `puenteMayor` 2. GitHub Packages: no probado, sin `read:packages`.
- **1713** (g42 por USB en hpdev): túnel desde `Demo/`, APK con `FC_INGRESO=Api`; capturas del mismo tamaño: formulario, sesión iniciada, «Diagnóstico», el aviso del desbloqueo y v1→v2 con el puente 2.
- **1714:** las filas de §6; cada ejemplo dice con qué versión corrió; `Oidc`, SIN VERIFICAR.
- **1715:** armado, V1 a V9; grep en 0 de Keycloak como camino, de `FC_OIDC_EMISOR` y de «0.1.5, la versión que instala el lector»; LG-07 regenerada; el clon intacto.
- **Estimados (propuesta, [SIN MEDIR]: la C no tiene ancla).** 1712, de 80 a 110; 1713, de 90 a 110; 1714, de 180 a 220 (suma LG-07 y el temario); 1715 y 1716, sin cambio.
