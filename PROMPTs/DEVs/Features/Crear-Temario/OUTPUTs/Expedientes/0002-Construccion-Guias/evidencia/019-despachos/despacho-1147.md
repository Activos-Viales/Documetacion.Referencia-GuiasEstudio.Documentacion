# Despacho de la fase 1147 (anexo de la carta 019)

- Pieza: 01-Arquitectura-NET-Clean. TR = BR/Guias/01-Arquitectura-NET-Clean/Trazado.md (TR-G1). La guía 1 se publica en cuatro documentos, uno por núcleo (PL §2); el capítulo es la unidad. La guía 1 se escribe por olas (TR §8): esta fase es la ola 2 de N4, los capítulos del panel que piden la API. U-N4.5 (cap. 37) pasó a la 1214, porque pide U-N3.3 y U-N3.4 (ART L847).
- Plantilla: PL 0.4 (fase 1216), con el capítulo partido, la ficha de hueco y las reglas de la carta 019 §5. Si una forma no está en PL 0.4, seguís TR §10 y lo anotás.
- Archivos: BR/Guias/01-Arquitectura-NET-Clean/U-N<n>.k.md, uno por unidad. Notas en BR/Guias/01-Arquitectura-NET-Clean/Notas/.
- El caso dado: BR/01-Marco-De-Referencia/Caso-De-Estudio.md (CDE 0.2.0: historias HC-1 a HC-9, diccionario v1, catálogo v1 y matriz). La guía 1 lo usa como dato y remite a él por id; no lo redefine (ART §4.3.1). Los flujos y las pantallas del panel trabajan sobre las historias del caso.
- La cadena de código que crece (fases 1202, 1213 y 1233): EJ-N1.11 → EJ-N1.12 → EJ-N1.13 → EJ-N2.7 → EJ-N2.14 → EJ-N3.3 → EJ-N3.16, cada carpeta la solución completa en su paso, un proyecto por capa, con el proyecto Panel (Panel → Contracts, K-I.1: el panel consume la API por loopback). Leé BR/Guias/01-Arquitectura-NET-Clean/Notas/Cadena.panel-y-validaciones.md y Cadena.revision-3.md. No se tocan sus carpetas. Lo que el texto dice del alta vale aquí: la ruta inexistente y los datos fuera del diccionario dan 422, y el panel tiene que mostrar ese 422 como un mensaje del campo, no como un error genérico.
- Lo que ya escribió la 1146 y esta fase usa (leé el capítulo y su ejemplo antes de construir): U-N4.1, U-N4.9 y EJ-N4.19 (el cascarón del panel, en RG/Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/), U-N4.4 con EJ-N4.13 (la biblioteca Razor, con Dialog y Wizard) y U-N4.6 con EJ-N4.18; y U-N3.1 y U-N3.2 con EJ-N3.6, el contrato de la API.
- **Los ejemplos del panel con datos.** Cada uno es la solución completa: una copia de EJ-N3.16 con el panel de EJ-N4.19, más lo que el tema agrega, con los mismos nombres de proyecto (prefijo del ejemplo, RootNamespace sin prefijo) y su .slnx.
  - EJ-N4.20 (el ABM de tramos) usa los Dialog y Wizard de EJ-N4.13.
  - EJ-N4.14 (la usabilidad del alta) es una copia de EJ-N4.10 (el flujo del alta). El workflow hace que el ejecutor de U-N4.7 empiece cuando terminó el de U-N4.2. Si el ejemplo del que partís no está o no compila, escribís BLOQUEO y no lo rehacés.
  - Las pruebas del panel que piden la API corren la API y la base en contenedores, con turno, por loopback.
- **U-N4.4, de la 1146, cita EJ-N4.20** para T-N4.4.3, .4.4 y .4.6. Si dejó esas secciones con una marca hacia esta fase, el ejecutor de U-N4.3 anota en sus notas la línea exacta. No edita U-N4.4: lo completa la 1215.
- **EJ-N4.12 lo construye la 1214,** con U-N4.5. U-N4.3 lo nombra por id y remite a U-N4.5, sin citar su salida.
- **EJ-N4.21, la costura del mapa (U-N4.10, A MEDIR):**
  - la imagen node:22-alpine, que ya está en i9dev (22.23.5, id 1314fb30ec37), por digest;
  - un package.json con versiones exactas: esbuild 0.28.2, typescript 7.0.2, leaflet 1.9.4, bootstrap 5.3.9 y @types/node de la línea 22, con su package-lock.json;
  - `npm ci` y el bundle, con turno, y la salida en SALIDA.md;
  - el mapa es Leaflet (carta 020); la costura con Blazor va por JS interop aislado (como EJ-N4.18).

  Si una versión no existe en el registro, el ejecutor toma la estable vigente con su fecha y lo anota. El fin de soporte de Node 22 queda SIN VERIFICAR (TR §9) si no se mide.
- Carpeta de ejemplos: RG/Ejemplos/01-Clean/<carpeta de TR §3>.
  - Imágenes permitidas: mcr.microsoft.com/dotnet/sdk:10.0.403, postgis/postgis:18-3.7 (volumen en /var/lib/postgresql, nunca en …/data) y node:22-alpine.
  - Paquetes .NET: los de RG/Directory.Packages.props. Si falta uno, el ejecutor toma la versión estable vigente de nuget.org con su fecha, la suma a la raíz y lo anota.
  - Cada ejemplo entra en Ejemplos/Ejemplos.sln y en Ejemplos/README.md.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-). En SALIDA.md, la orden se escribe como la correría el lector, y el turno va en las notas. Las capturas de pantalla del panel, si las hay, van en capturas/*.png, con su nombre en el texto.
- La ola 3 se escribe en la 1215: U-N4.8 (cap. 41), H-1 (que pide los flujos de U-N4.2) y las costuras que deje esta fase. Las secciones que la citan la dejan A CONSTRUIR con la marca «se construye en la ola 3», sin predecir su salida.
- P-ENM-D.2 está resuelta: las equivalencias son con Spring y React (carta 019 §1, regla 4).
- Decisiones de la presidencia: las de la carta 019 §4 y §5 y la carta 021 §2.2. El panel es Blazor Interactive Server (ART L843, del Plan de Trabajo).
- Esta fase (G1-d). Capítulos (TR §2 y §3), en este orden: U-N4.2 (cap. 34); U-N4.3 (35); U-N4.10 (39); U-N4.7 (40).
- DET = CT/ARTIFACTs/Temas/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md (N4); N = los núcleos de la misma carpeta de Bitacoras/Nucleos/.
- Los E\* y criterios que salen de un conocimiento de IA.Knowledge.Base (KB-HPC, KB-HPR, KB-PANEL, KB-BJS) se trasladan sin nombrarlos (PLAN §5.7). Lo que el ejemplo no demuestre va como criterio del material, SIN VERIFICAR (TR §3, ancla pública PLAN:L366). Los que salen de un repo público se citan con su revisión.
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza (Integracion-2/Propuestas-Prerrequisitos.md §2).
- Cotejo con TR §3 y §8 (presidencia, 9/12 07:2x). Ejemplos por capítulo:
  - cap. 34: EJ-N4.3 (E\*, de MU), EJ-N4.9 (E\*, de DOC-UX) y EJ-N4.10 (AC);
  - cap. 35: EJ-N4.5 (E\*, de MU), EJ-N4.11 (AC, el alta del bacheo, sobre la migración Bacheos de EJ-N3.3) y EJ-N4.20 (AC, el ABM, con su SALIDA.md: ancla pública de T-N4.3.4 y T-N4.3.5); EJ-N4.12 es de la 1214 y se nombra por id;
  - cap. 39: EJ-N4.21 (AC, A MEDIR);
  - cap. 40: EJ-N4.14 (AC, copia de EJ-N4.10).
