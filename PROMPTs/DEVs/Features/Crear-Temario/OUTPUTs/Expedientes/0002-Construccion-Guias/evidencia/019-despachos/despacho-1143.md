# Despacho de la fase 1143 (anexo de la carta 019)

- Pieza: Complemento-Entorno. TR = BR/Guias/Complemento-Entorno/Trazado.md. Capítulos de esta fase: U-N6.1, U-N6.2 y U-N6.3 (son la parte 1 del complemento: van antes de la guía 1; ninguno pide nada de otra guía).
- Archivos: BR/Guias/Complemento-Entorno/U-N6.1.md, U-N6.2.md y U-N6.3.md; notas en BR/Guias/Complemento-Entorno/Notas/.
- DET = CT/ARTIFACTs/Temas/06-Entorno-Contenedores-Git-CICD.md; N = CT/OUTPUTs/Bitacoras/Nucleos/06-Entorno-Contenedores-Git-CICD.md.
- Carpeta de ejemplos: RG/Ejemplos/Complementos/Entorno/EJ-N6.k/ (las rutas «Entorno/EJ-N6.k/» de TR §3 cuelgan de RG/Ejemplos/Complementos/).
- Imágenes permitidas: mcr.microsoft.com/dotnet/sdk:10.0.403 (trae git; sirve para los ejemplos de Git) y postgis/postgis:18-3.7.
- Ejemplos a correr: U-N6.1 → EJ-N6.3 (AC: repositorio con licencia, autores, avisos de terceros, .gitignore y .env.example, una rama corta y su integración; el PR real se captura con la publicación, carta §4). U-N6.2 → EJ-N6.6 (AC: PostGIS en un contenedor con volumen nombrado guias-ej-n6-6, que sobrevive a borrar y recrear el contenedor; capturá el digest de la imagen). U-N6.3 → todos existentes (EJ-N6.7, EJ-N6.17, EJ-N6.8, EJ-N6.16): sólo ruta y revisión, sin corrida, salvo que no tengan salida registrada.
- Decisiones de la presidencia: las de la carta §4 (PV privado: EJ-N6.2 sale y PV no se nombra; LE público; PostGIS 18-3.7; el PR de EJ-N6.3).
- Medidor de fuentes: sí, en esta fase (VIS sirve para todas las que siguen).
