# Despacho de la fase 1146 (anexo de la carta 019)

- Pieza: 01-Arquitectura-NET-Clean. TR = BR/Guias/01-Arquitectura-NET-Clean/Trazado.md (TR-G1). La guía 1 se publica en cuatro documentos, uno por núcleo (PL §2); el capítulo es la unidad. La guía 1 se escribe por olas (TR §8): esta fase es la ola 1 de su núcleo.
- Plantilla: PL 0.4 (fase 1216), con el capítulo partido, la ficha de hueco y las reglas de la carta 019 §5. Si una forma no está en PL 0.4, seguís TR §10 y lo anotás.
- Archivos: BR/Guias/01-Arquitectura-NET-Clean/U-N<n>.k.md, uno por unidad. Si TR §2 parte la unidad en dos lugares (apertura y cierre, núcleo y cierre, continuación), las dos partes van en el mismo archivo, cada una con el encabezado y el número de capítulo de TR §2, como dice PL 0.4. Notas en BR/Guias/01-Arquitectura-NET-Clean/Notas/.
- El caso dado: BR/01-Marco-De-Referencia/Caso-De-Estudio.md (CDE 0.2.0: historias HC-1 a HC-9, diccionario v1, catálogo v1 y matriz). La guía 1 lo usa como dato y remite a él por id; no lo redefine (ART §4.3.1).
- La cadena de código que crece (fases 1202, 1213 y 1233): EJ-N1.11 → EJ-N1.12 → EJ-N1.13 → EJ-N2.7 (dos partes) → EJ-N2.14 → EJ-N3.3 → EJ-N3.16, cada carpeta la solución completa en su paso, con un proyecto por capa; EJ-N2.15 aparte. Leé BR/Guias/01-Arquitectura-NET-Clean/Notas/Cadena.1.md a Cadena.5.md, Cadena.panel-y-validaciones.md, Cadena.revision-2.md y Cadena.revision-3.md. Cada paso trae el proyecto Panel (Panel → Contracts, K-I.1), como el esqueleto de punta a punta de I1. EJ-N3.3 nace de unir EJ-N2.14 con la segunda parte de EJ-N2.7 y suma la migración Bacheos: el texto lo explica. No se reconstruyen: el ejecutor del capítulo construye sólo los demás ejemplos, sobre la cadena cuando la piden (copia del paso que corresponda), sin editar sus carpetas. Decisiones que valen para el texto (carta 021 §2.2): la ruta inexistente y los datos fuera del diccionario (rango y decimales de las progresivas, formato del código y de la ruta) dan 422, validados en el dominio y en el alta (1233); confirma el caso de uso con IUnidadDeTrabajo, no el controlador; las pruebas con base llevan [Category("Base")] y su propia variable.
- Carpeta de ejemplos: RG/Ejemplos/01-Clean/<carpeta de TR §3>. Imágenes permitidas: mcr.microsoft.com/dotnet/sdk:10.0.403 y postgis/postgis:18-3.7 (volumen en /var/lib/postgresql, nunca en …/data: medido en la 1143). Paquetes: los de RG/Directory.Packages.props; si un ejemplo pide un paquete que no está, el ejecutor toma la versión estable vigente de nuget.org con su fecha, la suma a la raíz y lo anota.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-): en SALIDA.md la orden se escribe como la correría el lector (docker run …), y el turno va en las notas.
- La ola 3 (EJ-N1.20, EJ-N2.I, la prueba de autor de EJ-N2.11, U-N4.8 y H-1) se escribe en la 1215: las secciones que la citan la dejan A CONSTRUIR con la marca «se construye en la ola 3», sin predecir su salida.
- P-ENM-D.2 está resuelta: las equivalencias son con Spring y React (carta 019 §1, regla 4).
- Decisiones de la presidencia: las de la carta 019 §4 y §5 y la carta 021 §2.2.
- Esta fase (G1-c): la ola 1 de N3 y N4. Capítulos (TR §2 y §3): U-N3.1 (cap. 25); U-N3.2 (26); U-N4.1 (27); U-N4.9 (28); U-N4.4 (36); U-N4.6 (38). La identidad (U-N3.3 a U-N3.7) es de la 1214, y el resto de N4, de la 1147 y la 1215.
- DET = CT/ARTIFACTs/Temas/03-Web-API-Identidad-Y-Autorizacion.md (N3) y 04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md (N4); N = los núcleos de la misma carpeta de Bitacoras/Nucleos/.
- U-N3.1 y U-N3.2 (AJ-8): controladores con DTO, y Minimal APIs como contraste. EJ-N3.3 y EJ-N3.16 son de la cadena. La prueba del contrato compara nombres y tipos JSON (H8).
- El panel sin datos (U-N4.1, U-N4.9, U-N4.4, U-N4.6): EJ-N4.19 y los demás ejemplos del panel los construye el ejecutor del capítulo, sobre el esqueleto de la cadena (Panel → Contracts, K-I.1). La 1214 los va a necesitar: dejalos completos, con su SALIDA.md.
- Scalar.AspNetCore 3.4.4 y NetTopologySuite 2.6.0 (igual a la transitiva): el ejecutor de EJ-N3.6 hace restore y build sin NU1605 ni NU1608, y los suma a la raíz con fecha.
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza (Integracion-2/Propuestas-Prerrequisitos.md §2).
- Cotejo con TR §3 y §8 (presidencia, 9/12 03:2x). Ejemplos por capítulo:
  - cap. 25: EJ-N3.1 (E), EJ-N3.2 (E*) y EJ-N3.3 y EJ-N3.16 (cadena); EJ-N1.20 es de la ola 3;
  - cap. 26: EJ-N3.4 (E), EJ-N3.5 (E*) y EJ-N3.6 (AC, el contrato OpenAPI, que lo usan la 1214 y la guía 2: queda completo);
  - cap. 27: EJ-N4.1, EJ-N4.2 y EJ-N4.4 (E*);
  - cap. 28: EJ-N4.19 (AC, el cascarón del panel, que lo necesita la 1214);
  - cap. 36: EJ-N4.13 (AC), EJ-N4.6 y EJ-N4.7 (E*);
  - cap. 38: EJ-N4.18 (E*).

  El panel es Blazor Interactive Server (ART L843, del Plan de Trabajo). Los E* del panel que salen de un conocimiento de IA.Knowledge.Base (KB-PANEL) se trasladan sin nombrarlo (PLAN §5.7). Los que salen de un repo público se citan con su revisión.
