# U-N4.8 (cap. 41) · ejecución · fase 1215

Rol: ejecutor (carta 019 §2.2; despacho 1215, pieza 4). **Este capítulo no tiene nada que correr:** el despacho dice que EJ-N4.15 y EJ-N4.16 (E\*) se citan, y que EJ-N4.17 no se construye. No se usó turno, no se levantó ningún contenedor y no se escribió nada en `RG/`.

| Ejemplo | Estado | Ruta y revisión | Corrida |
| --- | --- | --- | --- |
| EJ-N4.15 (MVVM en MAUI, contraste; T-N4.8.2) | E\*, se cita | `LE/src/MovilidadUrbana.MAUI/Pages/` (las tres páginas `*.xaml`/`.xaml.cs`, que asignan su `BindingContext`); los ViewModels están en `Presentation/Encuestas/` y `Presentation/Localidades/`. Repo público (`VIS`). Clon local `59399ba6678c56c3219988a5f9666fc4e0047160`, 18 commits detrás de `origin/main` `1f02f402054f8b256489e875e10879852dcfc16d` (fetch del 2026-12-09); `git diff` entre las dos sobre `src/MovilidadUrbana.MAUI/` sale vacío, así que vale citar la del remoto. | No se corre: el proyecto es `net10.0-android` con `UseMaui`, y la imagen `sdk:10.0.403` no trae el workload de MAUI ni el SDK de Android. |
| EJ-N4.16 (contenido WebAssembly en un contenedor MAUI; remite a T-N13.3.1) | E\*, se cita | `LD/Concepts/Framework-Concept/Demo/`. Repo público (`VIS`). `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` = `origin/main`; el último commit que toca `Demo/` es `820541c` (2026-11-02). El clon tiene 12 cambios sin commit, todos fuera de `Demo/` (documentos movidos de `Framework-Concept/` a `Docs/`, y `Guides/RestAPI/`). | No se corre. |
| EJ-N4.17 (captura de un toque) | no se construye | Se remite a EJ-N13.12 de la guía 7 (TR §9; K-N13.1). La errata (cambia la cuenta de 97 A CONSTRUIR) va al expediente 0002. | — |

Los dos E\* siguen contando como A CONSTRUIR hasta pasar G2 (`ART` §0): la sección no puede dar ninguna salida por corrida (M5).

**Aviso a la presidencia:**
- `Demo/` trae `FrameworkConcept.Demo.SinMaui.slnf` (Core, Content, Tools y tres proyectos de pruebas), y eso se podría compilar y probar con `sdk:10.0.403` si la guía 7 o G2 piden una corrida de EJ-N4.16. Este despacho no la pide.
- El clon local de `LE/` está atrasado: conviene un `pull` antes de que otra fase lo use como modelo.

Al terminar, `docker ps --filter name=guias-` no muestra nada: no quedó nada encendido.
