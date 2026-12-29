# Despacho de la fase 1144 (anexo de la carta 019)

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
- Esta fase (G1-a): N1, con AJ-9. Capítulos (TR §2 y §3): U-N1.0 (cap. 1); U-N1.9 (caps. 2 y 10); U-N1.1 (cap. 3); U-N1.10 (caps. 4 y 7); U-N1.2 (5); U-N1.3 (6); U-N1.4 (8); U-N1.5 (9); U-N1.6 (11); U-N1.7 (12); U-N1.8 (13). EJ-N1.20 es de la ola 3.
- DET = CT/ARTIFACTs/Temas/01-Arquitectura-Clean-NET-Y-Dependencias.md; N = CT/OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md.
- U-N1.1: la sección del piloto (BR/Guias/01-Arquitectura-NET-Clean/Capitulos/U-N1.1/T-N1.1.2.md y 00-Apertura.md) se integra en U-N1.1.md, ajustada al resto del capítulo, sin reescribirla. Su salida (BR/Piloto/EJ-N1.1-SALIDA.md) la copia el ejecutor de U-N1.1 a la carpeta de EJ-N1.1 en RG/, como SALIDA.md (molde M3), con la orden como la correría el lector.
- U-N1.6 enseña un proyecto por capa: la cadena que crece es su ejemplo vivo.
- La lámina LG-01 dibuja Panel → Application y el código hace Panel → Contracts (K-I.1): rige el código; el texto describe el código, y la lámina se corrige con la respuesta de quien pidió sobre las pizarras.
- P-14 (el autor desde QGIS): U-N1.7 lo deja como ADR abierto, con las opciones y lo que falta para decidir.
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza (Integracion-2/Propuestas-Prerrequisitos.md §2).
- Cotejo con TR §3 y §8 (presidencia, 9/12 03:2x). Ejemplos por capítulo:
  - cap. 2: EJ-N1.17 (AC) y EJ-N1.19 (E);
  - cap. 3: EJ-N1.1 (E, del piloto);
  - cap. 4: EJ-N1.21 (AC), EJ-N1.2 (E*) y EJ-N1.3 (E);
  - cap. 5: EJ-N1.11 (cadena) y EJ-N1.10 (Ext, sólo lectura);
  - cap. 6: EJ-N1.14 (AC);
  - cap. 7: EJ-N1.22 (AC) y EJ-N1.7 (E*);
  - cap. 8: EJ-N1.12 (cadena) y EJ-N1.4 (E);
  - cap. 9: EJ-N1.13 (cadena), EJ-N1.5 (E) y EJ-N1.16;
  - cap. 10: EJ-N1.18 (AC);
  - cap. 11: EJ-N1.6 (E) y EJ-N1.8 (Er);
  - cap. 12: EJ-N1.15 (AC) y EJ-N1.9 (E).

  EJ-N1.16 es de integración: va en Integracion/ y queda A CONSTRUIR para la etapa 4 (Coordinacion-Trazados.md, «Carpetas»). EJ-N1.22 lo necesita la 1214: queda completo, con su SALIDA.md.
