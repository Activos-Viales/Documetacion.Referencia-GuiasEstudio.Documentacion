Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T02:13-03:00
Quién: presidencia de la mesa

# Carta — las capturas en emulador de la guía 7 (fase 1222, G7-a-emu)

**Qué es.** Dos ejemplos de la guía 7 piden una app corriendo en un emulador Android:
- **EJ-N13.7, «V1 a V2»** (U-N13.5): la app recibe por el canal una versión nueva del contenido y pasa de V1 a V2;
- **EJ-N13.9, «Red y cuenta»** (U-N13.6): la app sin red y con red, y la cuenta.

Los dos son E\*: se adaptan de lo que ya existe y no se inventan. i9dev no tiene `/dev/kvm`, así que **el emulador corre en hpdev**. INFRA fechó esta fase de 02:15 a 04:00. Lo pide el barrido de prerrequisitos (`CT/OUTPUTs/Bitacoras/Integracion-2/Propuestas-Prerrequisitos.md` §1; `Propuestas-Prerrequisitos-C.md`, filas 15 y 16).

Las rutas y reglas son las de la carta 019 (§1, §2.2, §4 y §5). Además:
- `TR-G7` = `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Trazado.md`: §3 (filas de U-N13.5 y U-N13.6), §8 (tanda 2) y §9; sus siglas están en su línea 10.
- `EM/` = `RG/Ejemplos/07-Movil/`.
- `INS` = `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Insumos-UICascaron.md`: la plantilla v0.1.2, `--prefijo`, el receptor por `FcReceptorUrl` y sus rutas.

**La receta.** UICascaron mandó a las 02:2x su receta probada, con el build, el canal, el emulador, adb y la captura, y una corrección: la 0.1.2 no pasó por el emulador, sólo la 0.1.1. Está en `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Insumos-Emulador-UICascaron.md`. **Se sigue esa receta,** con nombre, puertos, volúmenes y canal propios: no se toca nada de UICascaron. Si la 0.1.2 falla en el emulador, se asienta como hallazgo para UICascaron y se captura con la 0.1.1, diciéndolo en `SALIDA.md`.

## 1. Lo que se construye y se captura

Para cada ejemplo, en `EM/EJ-N13.7-V1-A-V2/` y en `EM/EJ-N13.9-Red-Y-Cuenta/`:
- **Lo mínimo para correrlo:** la app creada con la plantilla de UICascaron v0.1.2 (`dotnet new uicascaron-app`), el contenido V1 y V2 y el receptor, según `TR-G7` §3 y las fuentes de su fila (`DG` ej. 9 y 10, `T01`, `T02` y `POC/`). Lo que ya existe en `POC/` se cita y no se copia (`TR-G7` §9), salvo lo que el ejemplo necesita para correr.
- **El build del APK en i9dev,** con la imagen `fc-demo-build` (ya usada) y turno (`correr-con-turno.sh`). Los paquetes salen de un **feed local** armado desde la etiqueta `v0.1.2` de UICascaron (`scripts/paquetes.sh`), sin token ni credenciales. Si el feed local no se puede armar, escribís BLOQUEO, sin pedir un token.
- **La corrida en el emulador de hpdev:**
  - **Primero el turno kvm:** `select * from infra.pedir_turno_perfil('kvm','workspace-dev-9d',189,2,4,now()+interval '90 minutes','1222 G7-a-emu')` (con `Infra/Infra/herramientas/infra-db/infra-db.sh`). Al terminar, `infra.cerrar_turno(<id>)`.
  - **Después el emulador:** en hpdev se levanta y se baja sólo con `recurso.sh emu levantar|bajar`, del protocolo de turnos de emuladores de hpdev (`tools/medios/recursos/PROTOCOLO.md` en hpdev; la imagen es `android-emu:local`). No se toca ningún emulador ajeno, como `fc-android-emu-hpdev`, que es de UICascaron.
  - El APK se instala con `adb` y se capturan las pantallas que pide el tema: V1, la llegada de V2 y V2 en EJ-N13.7; sin red, con red y la cuenta en EJ-N13.9.
- **`SALIDA.md`:**
  - las órdenes como las correría el lector;
  - la salida completa;
  - las capturas en `capturas/*.png`, con su nombre en el texto;
  - la versión del SDK, de la plantilla y de la imagen del emulador, y la fecha.

  El turno va en las notas, nunca en `RG/` (carta 019 §5 y carta 021 §2.2, H11).

Al terminar no queda nada encendido: ni emulador, ni contenedores, ni turno abierto.

## 2. Los roles

- **Constructor y ejecutor (un agente).** Hace todo §1. Escribe `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Notas/Emulador-1222.md`, de 3.500 caracteres como máximo, con lo que hizo, los turnos, las versiones y lo que la 1155 tiene que saber para escribir U-N13.5 y U-N13.6. Si algo no se puede, escribe BLOQUEO con el motivo y no rodea el protocolo. Su texto final tiene 3 líneas como máximo.
- **Revisor (un agente, sin cómputo).** Contrasta los dos ejemplos con `TR-G7` §3 y §9 y con sus fuentes, y las capturas con lo que dice `SALIDA.md`. Mira que no quede en `RG/` nada de la bitácora ni ningún secreto, y que no haya quedado nada encendido (`docker ps` en hpdev, sólo lectura). Escribe `Notas/Emulador-1222.revision.md`, de 3.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA. Su texto final tiene 3 líneas como máximo.
