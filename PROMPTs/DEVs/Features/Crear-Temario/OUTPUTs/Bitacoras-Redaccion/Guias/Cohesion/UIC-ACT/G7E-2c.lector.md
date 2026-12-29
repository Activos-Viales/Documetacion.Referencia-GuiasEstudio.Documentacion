# G7E-2c · Grupo lector de la 1997 (UICascaron 0.5.2)

Sáb 19/12, 10:13-10:21. Rama `construccion/2.3` (comprobada). Turno 2415 activo (hasta 12:12), compartido; no se pidió otro.

## Recursos y nombres
- Contenedores `--cpus 2 --memory 4g`, `infra.dueno=Activos-Viales`, `infra.tarea=turno-2415`, `av-1997-lector-<paso>`, --rm. Volúmenes `av-1997-lector-nuget`/`-home`.
- Imagen `fc-demo-build:f327f6144f9b` (huella de `Demo/contenedor/Dockerfile` de v0.5.2; el diff no lo toca): sólo se usa.
- Docker antes (filtrado av-1997): vacío.
- v0.5.2 = 0d3c710 (anotada d81a017).


## Puntos
| Punto | Estado | rc y línea |
|---|---|---|
| EJ-N13.1 @0.5.2 | hecho | 0: «UICascaron.Templates@0.5.2 instaló correctamente»; Shell rc 0 (96 s); `ApplicationVersion` 6, 2.4.0; puente `"version": "2.3.0"`; `StaticResource Cascaron*` en las 5 pantallas, `Componentes.xaml` en `App.cs` L25; `emblema.svg`/`icono.svg`, `Maui.SplashTheme`, `@mipmap/icono`; `app.css` L234 `.fc-nav:not(:has(> :nth-child(2))) { display: none; }`. Pantallas, Componentes y app.css = Demo (diff vacío) |
| APK | +80.108 B | 49.490.746 B (antes 49.410.638) |
| EJ-N13.10 verde | hecho | 0: «base: v0.5.2:Demo»; 350/350, 117/117, **134/134** (+4, `PantallasDelCascaronTests`) |
| EJ-N13.10 rojo | hecho | 1: «…la versión del puente sigue en 2.3.0; corresponde subir el MAYOR (P3)»; 133 de 134 |
| EJ-N13.6 y .14 | no corridos | `git diff --stat v0.5.1 v0.5.2 -- Demo/tools Demo/scripts/guion.sh Demo/scripts/contenedor.sh Demo/global.json Demo/Directory.Build.props Demo/contenedor/Dockerfile`: vacío, rc 0 |
| Versiones de paquete | sin cambio | ese diff vacío; sólo cambia `VersionDePaquetes` 0.5.1→0.5.2 (no está en nuestro props) |

## Versiones
v0.5.2 = 0d3c710 (anotada d81a017). SDK 10.0.400. Cascarón 2.4.0 (AV 6), puente 2.3.0. Paquetes y plantilla 0.5.2 de feed local, sin token; GitHub Packages SIN VERIFICAR.

## Archivos de RG cambiados
- `Ejemplos/07-Movil/Directory.Packages.props` (4 líneas) y `EJ-N13.14…/…Receptor.csproj` (L20): «v0.5.1» → «v0.5.2».
- `SALIDA.md` de EJ-N13.1 y EJ-N13.10: §14 «Corrida con UICascaron 0.5.2», entrada 14 en el índice, «Diferencias con la corrida de la 0.5.1», marcadores `<usuario>` y `<tmp>`. §12 y §13 intactas.
- Las capturas de EJ-N13.3 que muestra `git diff --stat` no son de este grupo.

## Lo que cambiaría en cada README
- EJ-N13.1: 0.5.2 (`0d3c710`), `Templates@0.5.2`; sumar §14: cascarón 2.4.0, pantallas con estilo, splash/ícono, sin barra inferior con sólo Inicio; APK 49.490.746 B.
- EJ-N13.10: §14, `FC_BASE_REF=v0.5.2`, 350/117/134, rojo 133 de 134.
- EJ-N13.6 y .14: si nombran 0.5.1, pasan a 0.5.2; sin corrida nueva.

## Para UICascaron
- Nada distinto del aviso. Los `x:Class` siguen en `UICascaron.Shell.*`, como antes.

## Docker
- Antes y después filtrados por av-1997-lector: vacíos, `diff` rc 0. Volúmenes míos borrados sin -f. Al cierre había `av-1997-navegador-home`/`-nuget` (del otro grupo; no se tocaron). Carpeta de trabajo vaciada.
