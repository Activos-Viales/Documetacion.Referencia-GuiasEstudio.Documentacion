# G7E-2b · Grupo lector de la 1987 (UICascaron 0.5.1)

Sáb 19/12, 09:39-09:46. Rama `construccion/2.3` (comprobada). Turno 2408 activo (hasta 11:39), compartido; no se pidió otro.

## Recursos y nombres
- Contenedores con `--cpus 2 --memory 4g`, `infra.dueno=Activos-Viales`, `infra.tarea=turno-2408`, `av-1987-lector-<paso>`, --rm. Volúmenes `av-1987-lector-nuget`/`-home`.
- Imagen `fc-demo-build:f327f6144f9b`: el Dockerfile no cambia (`git diff --quiet v0.5.0 v0.5.1 -- Demo/contenedor/Dockerfile` rc 0); sólo se usó.
- Informe parcial (≈70 %): todo hecho; falta sólo esta nota.

## Puntos
| Punto | Estado | rc y línea |
|---|---|---|
| EJ-N13.1 @0.5.1 | hecho | 0: «UICascaron.Templates@0.5.1 instaló correctamente»; Shell rc 0 (74 s); `ContenidoPage.xaml` L10 `NavigationPage.HasNavigationBar="False"`, 0 `ToolbarItem`; `ApplicationVersion` 5, puente `"version": "2.3.0"`; `scripts/tokens.py` copiado; `menu-diagnostico` en `MainLayout.razor` |
| APK | igual | 49.410.638 B (mismo tamaño que la 0.5.0; sha 073da40b…) |
| Cortes migración | no corridos | el diff no toca `guion.sh` ni `IngresoDelCascaron.targets` |
| EJ-N13.10 verde | hecho | 0: «base: v0.5.1:Demo»; 350/350, 117/117, **130/130** (antes 129) |
| EJ-N13.10 rojo | hecho | 1: «…la versión del puente sigue en 2.3.0; corresponde subir el MAYOR (P3)»; 129 de 130 |
| EJ-N13.6 y .14 | no corridos | `git diff --stat v0.5.0 v0.5.1 -- Demo/tools Demo/scripts/guion.sh Demo/scripts/contenedor.sh Demo/global.json Demo/Directory.Build.props`: vacío, rc 0 |
| Versiones de paquete | sin cambio | el mismo diff (Directory.Build.props y `tools/UICascaron.Receptor`) vacío |

## Versiones
v0.5.1 = 60bacf4 (etiqueta anotada 46cf931). SDK 10.0.400. Paquetes y plantilla 0.5.1 de feed local (paquetes.sh rc 0, 19 s), sin token; GitHub Packages SIN VERIFICAR.

## Archivos de RG cambiados
- `Ejemplos/07-Movil/Directory.Packages.props` (L5, L17, L24, L26) y `EJ-N13.14…/src/…Receptor.csproj` (L20): «v0.5.0» → «v0.5.1».
- `SALIDA.md` de EJ-N13.1 y EJ-N13.10: §13 «Corrida con UICascaron 0.5.1», con entrada 13 en el índice, «Diferencias con la corrida de la 0.5.0» y marcadores `<usuario>` y `<tmp>`. §12 intacta.

## Lo que cambiaría en cada README
- EJ-N13.1: 0.5.1 (`60bacf4`), §13.3, `Templates@0.5.1`; sumar §13 y la página sin barra (Diagnóstico en el menú ⋮).
- EJ-N13.10: §13, `FC_BASE_REF=v0.5.1`, 350/117/130 y rojo 129 de 130 con puente 2.3.0.
- EJ-N13.6 y .14: si nombran 0.5.0, pasan a 0.5.1; sin corrida nueva.

## Para UICascaron
- Nada distinto del aviso. `guion.sh` ya no tardó 4-8 s: publicar 13 s, firmar y verificar 1 s cada uno.

## Docker
- Antes y después (`ps -a`, `volume ls`, `network ls`, `image ls` filtrados por av-1987): vacíos; `diff` rc 0. Volúmenes míos borrados sin -f. Carpeta de trabajo vaciada.
