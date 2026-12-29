# Insumos de UICascaron para la guía 7 (consulta 44)

Lo registra la presidencia el 2026-12-08 a las 21:25. Son las respuestas de la sesión UICascaron, y se cita por commit o por etiqueta.

## Respuesta del 8/12 a las 20:3x (U-5)

- **La app de plantilla no trae un receptor propio.** Toma `FcCanalUrl` y `FcReceptorUrl` al compilar.
- **Las rutas del receptor:**
  - `POST {receptor}/acciones/{accion}`;
  - `POST {receptor}/respuestas`;
  - `GET {receptor}/referencias/{conjunto}`.
- **Un endpoint de ASP.NET Core que respete esas rutas reemplaza al receptor didáctico** (contrato en DISENO-RED-Y-AUTENTICACION §4.2 y §6.6, puente 1.4.0, UICascaron #8). Sirve para EJ-N13.14.

## Respuesta del 8/12 a las 21:3x (la fase 1185 cerró; la dependencia de la 1155 está cumplida)

- **Paquetes 0.1.1,** en GitHub Packages de UICascaron-Framework: UICascaron.Core, UICascaron.Content.Kit, UICascaron.Tools (`dotnet uicascaron`) y UICascaron.Templates.
- **La plantilla:** primero `dotnet new install UICascaron.Templates` y después `dotnet new uicascaron-app -n MiApp`. Trae:
  - `src/MiApp.Shell`: el contenedor MAUI, con Core como paquete. Las acciones del negocio van en `Hosting/AccionesDeLaApp.cs`;
  - `src/MiApp.Content`: el contenido Blazor WebAssembly mínimo, con el Kit;
  - `scripts/guion.sh`: publica, firma, arma la semilla, el TLS y el APK, todo en el contenedor de compilación.
- **Probado:** una app creada así fuera del repo («Ensayo») llega a «Listo» y a «En línea» en el emulador. La bitácora es UICascaron.Documentacion L-0004, y el README de la demo tiene las secciones «Paquetes del framework» y «Plantilla de app».
- **Para los pasantes, en el primer paso de la guía:** instalar desde GitHub Packages pide un token de GitHub con `read:packages`, aunque los paquetes sean públicos. El `nuget.config` de la plantilla lo lee de `GITHUB_PACKAGES_TOKEN`.
- **Cita:** la etiqueta `v0.1.1` es la de la plantilla. EJ-N13.11 (Ext pendiente) pasa a existir.

## Corrección del 8/12 a las 21:33: hay que citar la v0.1.2, no la v0.1.1

La revisión independiente de la T1-7 encontró una falla. La app de la plantilla no le pasa `GITHUB_PACKAGES_TOKEN` al contenedor de compilación, así que la restauración desde GitHub Packages, que es lo que van a hacer los pasantes, falla. Con el feed local anda, y así se había probado.

La fase **1189** de UICascaron (T1-8b) arregla esa falla y además genera un ApplicationId válido cuando el nombre de la app tiene guion o empieza con un número. Cierra con los paquetes **0.1.2**. **La guía 7 cita `v0.1.2`.** La 1155 depende de la 1189.

## La 1189 cerró: se publicó la `v0.1.2` (8/12, 21:41)

- **La guía 7 cita la etiqueta `v0.1.2`.**
- **El primer paso de la guía:** definir `GITHUB_PACKAGES_TOKEN` (un token de GitHub con `read:packages`) y `GITHUB_PACKAGES_USUARIO`. `scripts/contenedor.sh` se los pasa por nombre al contenedor, y la app restaura desde GitHub Packages adentro del contenedor.
- **El paquete Android sale saneado del nombre:** `dotnet new uicascaron-app -n mi-app` da `com.uicascaron.miapp`. Con `--prefijo com.miempresa` cambia el dominio.
- **La CI de UICascaron** instancia y compila la plantilla antes de cada publicación.

## Respuesta a los puntos 1, 3, 4 y 5 (8/12, 21:42)

La base es la propuesta Creacion-UICascaron, §5.5, §6.7 y §6.8.

- **1. RelevamientoVial** es la tarea 191 de INFRA, con una sola fase, la **1191**: «Fase Previa y confirmación de las capacidades de §6.7», SIN MEDIR. **La 1180 (G7-b) depende de la 1191.**
  - Los conocimientos de MAUI y Blazor WebAssembly todavía no se cargan: salen del informe conjunto con CDD (consulta 39), que espera el OK del PO.
  - Cuando estén, se suman como dependencias de la 1180.
- **3. U-3, el estilo:** las apps **no** usan el sistema de diseño V2 tal cual.
  - Toman los tokens de Estilo-Web con un **subestilo de campo** (pantallas chicas, uso al sol) y una paleta propia de UICascaron: grises neutros y un color principal propio, que hoy es un supuesto (D14).
  - Los tokens de CSS y XAML y la guía de estilo los produce la **594** (T1-12), sin fecha hasta el OK del PO.
  - **La 1180 depende de la 594,** porque enseña el estilo. La 1155 no: la plantilla trae los estilos de la PoC.
- **4. Las capacidades** se confirman en la 1191.
  - **U-1:** hoy el catálogo tiene `device.info`, `network.status` y `auth.session`. Las nuevas son cámara, grabación de audio, ubicación continua (con permiso y consumo de batería declarados), vibración y sonido.
    - Cada una entra al catálogo con su versión, y el contenido la declara en `declaracion-del-contenido.json` como `requires` u `optional` (P12).
    - Cada capacidad nueva cambia el contenedor y sale por tienda.
    - Las geocercas pueden ir en el contenido, si la ubicación llega por el puente.
  - **U-2, la evidencia grande:** **no** pasa por el puente como JSON. La sube el contenedor nativo, con una **cola de archivos grandes y subida reanudable (tus)**. El contenido le pasa la referencia del archivo, y el contenedor lo sube al depósito de evidencias del producto. El outbox de hoy es para documentos JSON.
  - **U-4, el mapa:** va **en el contenido, con Leaflet en JavaScript dentro del Blazor WebAssembly**, por bundle JS. **No** es una capacidad nativa con Mapsui. Falta decidir si las teselas sin conexión viajan por el canal OTA o por el servidor del producto.
    - **Errata para el temario (2.1.2): T-N9.5.2 elige Mapsui,** y con esta respuesta pasa a Leaflet en el contenido. K-N13.3 queda resuelta. Hay que aplicarla antes de escribir N9 (fase 1150).
- **5. Issues, discusiones y wiki:** UICascaron los arma esta noche y pasa las direcciones, las categorías y cómo se pide permiso. A los pasantes los suma el PO o quien él designe.

## Punto 5: los canales, para el apartado «Si encontrás una falla o tenés una duda» (8/12, 21:50)

Ya están habilitados, todos en el repo público UICascaron:
- **Fallas:** https://github.com/UICascaron-Framework/UICascaron/issues/new/choose, con la plantilla «Falla»: versión o commit, pasos, lo esperado, lo observado y dónde. Cada falla pasa a un R-NNNN de UICascaron.Documentacion/Reportes, y el issue se cierra con la versión que la resolvió.
- **Dudas:** https://github.com/UICascaron-Framework/UICascaron/discussions/categories/q-a
- **Ideas:** https://github.com/UICascaron-Framework/UICascaron/discussions/categories/ideas
- **Anuncios,** donde escribe sólo el equipo: https://github.com/UICascaron-Framework/UICascaron/discussions/categories/announcements
- **Wiki:** https://github.com/UICascaron-Framework/UICascaron/wiki. Trae páginas para empezar: instalar los paquetes, crear una app con la plantilla, acciones sin red, publicar y actualizar, y «Fallas y dudas».
  - Hoy la fuente está en `wiki/` del repo.
  - Se publica cuando el PO crea la primera página desde la web, que es un paso de GitHub.
- **Categorías:** Q&A, Ideas y Announcements. Los nombres están en inglés porque son los de GitHub; si el PO los traduce, UICascaron avisa.
- **El permiso para escribir:** el repo tiene el límite de interacción «sólo colaboradores». Todos leen y escriben sólo los colaboradores.
  - El pasante le pasa su usuario de GitHub a su tutor.
  - Lo da de alta como colaborador con permiso de lectura el PO, o quien él designe.
  - Sin ese alta puede leer todo, pero no abrir issues ni escribir en Discussions.
  - La página «Fallas y dudas» de la wiki lo explica igual: la guía la enlaza.
- **Lo que suma la guía, desde la devolución 0002 de quien pidió:** todo es público, así que no se escriben datos del organismo ni de su proyecto.

## Pendiente de UICascaron (en una fase aparte, después de su 538)

- **Punto 1:** RelevamientoVial y los conocimientos de MAUI y Blazor WebAssembly como tareas.
- **Punto 3:** la guía de estilo, U-3.
- **Punto 4:** U-1, U-2 y U-4.

## La versión 0.1.3 (UICascaron, 9/12 03:3x)

Etiqueta `v0.1.3`, PR #14 de UICascaron; la fase 1230 está cerrada. Corrige tres de los cuatro límites que encontró la fase 1222:
- **R-0007, nombre con guion:** `dotnet new uicascaron-app -n guia-movil` conserva el guion en el guion de la app, el README, `ApplicationTitle` y el nombre del contenido, y `guion.sh publicar v1` anda sin `FC_CONTENIDO`.
- **R-0008, la barra:** dice «guia-movil · contenido 1.0.0+local». UICascaron lo probó en el emulador con una app `guia-movil` armada sólo con su guion.
- **R-0010, el Dockerfile:** `contenedor/Dockerfile` vuelve a ser un archivo, y el guion de la app arma su contenedor.
- **R-0009, el receptor como herramienta de .NET,** sigue abierto: es la fase 1231, el jue 10/12 de 18:05 a 20:05. Hasta entonces la guía lo cita como límite de la versión.
- **Nuevo:** `FC_CONTENEDOR=env scripts/guion.sh …` corre con el .NET de la máquina. Reemplaza el `sed 's#^C=.*#C=env#'` que se usaba dentro de la imagen.

**Para subir la guía a 0.1.3:**
- `VersionUICascaron`, en `Directory.Build.props` y en `.config/dotnet-tools.json`, pasa a 0.1.3;
- `versionado/puente.json` no cambia: sigue en 1.4.0.

Con un feed local, antes hay que borrar `uicascaron.*/0.1.3` de la caché de NuGet, por si quedó otra 0.1.3 de prueba.

Las capturas de la 1222 (EJ-N13.7 y EJ-N13.9) son de la 0.1.2 y se citan así. En la 0.1.3 la barra muestra el nombre de la app.
