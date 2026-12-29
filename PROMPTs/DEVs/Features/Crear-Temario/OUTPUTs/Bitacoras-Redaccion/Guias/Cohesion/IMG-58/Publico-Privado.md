Método: git de sólo lectura, API de GitHub, V1 y V2 en memoria, grep de nombres de imagen
Fecha-hora: 2026-12-12 20:04-20:30 -03
Quién: relevador «rel», consulta 58 (N203)

# Público y privado: inventario para Pub-DOC

`DOC` = .Documentacion; `CT` = `DOC/PROMPTs/DEVs/Features/Crear-Temario`; `RG` = repo de las guías; `KB` = base de conocimientos; `LD` = guías de Lab-Documentos. La lista V2 se usó en memoria.

## 1. Los repos

| Repo | `private` (API) | origin/main | Sin subir |
|---|---|---|---|
| RG | false | `02be85b`, merge del PR #1, hoy a las 20:01 | **0** (`construccion/escritura` = `5593d63`, ya en main) |
| DOC | false | `5610891` (28/10), 14 archivos | 2.155 sin seguimiento, 10 borrados, 2 modificados |
| .Private | true | `f0c4264` | 0; 2.237 archivos, 367 imágenes |

**Cambió desde la consulta:** el PR #1 llevó **57** commits a main (5.368 archivos, 171,2 MB, 220 imágenes).

**DOC sin versionar** (bajo CT):

| Carpeta | Arch. | MB | Imágenes (MB) |
|---|---|---|---|
| OUTPUTs/Laminas | 496 | 221,7 | 342 (218,3) |
| OUTPUTs/Bitacoras-Redaccion | 1.323 | 42,6 | 15 (17,8) |
| INPUTs | 18 | 29,9 | 4 (29,8) |
| OUTPUTs/Bitacoras | 149 | 3,0 | 0 |
| OUTPUTs/Expedientes | 149 | 0,9 | 0 (más 6 ignoradas en `0001/evidencia/local`) |
| ARTIFACTs, notas al PO, Plan, 2 prompts | 18 | 0,9 | 0 |
| `DOC/Mis-Devoluciones/` | 2 | 0,08 | 0 |
| **Total** | **2.155** | **299,1** | **361 (265,8)** |

Sin abrir: `DOC/Mis-Devoluciones/` (71.435 B y 10.430 B) y `CT/Establecer-Planificacion-Y-Temario.md` (8.653 B), ninguno versionado. No existe `CT/INPUTs/Mis-Devoluciones/`. Borrados: los prompts de `PROMPTs/Crear-Temario*` (movidos a CT); modificados: `PROMPTs/Indexado/*.md`.

## 1 bis. Las imágenes (367, de ellas 324 PNG)

«Cita» quiere decir que un .md de DOC o de RG nombra el archivo; «sha RG», que en RG hay un archivo igual byte a byte.

| Grupo | N | MB | Papel | Cita | sha RG | Destino |
|---|---|---|---|---|---|---|
| Laminas/<L>/ vigentes | 36 | 125,9 | lámina | RG (32) | 36 | ya en RG |
| Laminas/*/version-* | 36 | 32,3 | versiones anteriores | LEEME y bitácora | 0 | .Private |
| Laminas/*/recortes* | 269 | 58,9 | capturas de revisión | 67 en notas de revisión; 202 sin cita | 0 | .Media (copia en .Private) |
| LC-00/insumos/mapa-simple-referencia.png | 1 | 1,2 | referencia (molde) | cartas y LEEME | 0 | .Private |
| Preliminar/Images | 3 | 16,4 | captura preliminar | bitácoras | 3 | ya en RG |
| Cohesion/armado/laminas/antes | 12 | 1,3 | evidencia previa al armado | no | 0 | expediente (.Private) |
| Expedientes/0001/evidencia/local | 6 | 0,4 | evidencia cruda | no | 0 | local, ignorada |
| INPUTs/mapa-simple.bmp | 1 | 25,1 | insumo del PO (ciclo Scrum, 2732×3068) | RG `02-Mapa-Conceptual/Mapa-Simple.md:26` (dice que no está en RG) | 0 | .Private |
| INPUTs/Equivalencia-…-Vs-SDD.bmp | 1 | 4,5 | esquema de terceros | cartas 028 y 029 | 0 | .Private; público: ruta y sha256 `c9e228e1de35…` |
| INPUTs/Images/mapa-1.jpg y mapa-2.jpg | 2 | 0,1 | captura de terceros (mapa web) | carta 007 y bitácoras | 0 | .Private; público: ruta y sha256 `e265f21baa9e…`, `8bf7fc48d753…` |

**Ninguna imagen de DOC la cita un documento que pase a DOC público**; las citadas desde RG ya están allí (mismo sha256).

## 2. Qué de DOC no debería ser público

V2 (`lista()` de V2_privados.py) y V1 (`PATRONES`) sobre 1.736 archivos de texto (`comun_v.EXT_TEXTO`). rp = repo u org. privada, rl = ruta local, se = sesión, ho = host, pe = persona.

| Carpeta | Texto | V2 | V1 | Clase |
|---|---|---|---|---|
| raíz: README.md, .gitignore | 2 | 0 | 0 | **público** |
| ARTIFACTs (temario y Temas) | 11 | 149 (rp 124, rl 22, se 3) | 1.912 | privado (la versión pública está en RG/00-Temario) |
| INPUTs | 14 | 9 rp | 8 | privado: insumos del PO |
| Redaccion-Guias-Y-Ejemplos.md | 1 | 22 (rp 20, se 2) | 24 | privado: prompt del PO |
| PROMPTs/Indexado | 2 | 5 rp | 0 | privado |
| OUTPUTs, sueltos | 5 | 39 (rp 9, rl 2, se 28) | 273 | privado |
| OUTPUTs/Bitacoras | 149 | 836 (ho 65, rp 394, rl 123, se 254) | 8.698 | privado |
| OUTPUTs/Bitacoras-Redaccion | 1.222 | 1.114 (en Guias, 998: ho 174, pe 1, rp 601, rl 140, se 82) | 16.812 | privado: borradores (Plan §5.7) |
| OUTPUTs/Expedientes/0001 | 57 | 345 (rp 246, rl 67, se 32) | 1.178 | privado |
| OUTPUTs/Expedientes/0002 | 92 | 402 (ho 74, pe 3, rp 42, rl 160, se 123) | 2.564 | privado |
| OUTPUTs/Laminas | 181 | 60 | 1.144 | **mixto**: vigentes, ya en RG; LEEME, Revision, Aplicacion, versiones y recortes, privados |

Los 105 archivos que pasan V1 y V2 limpios son borradores o generadores viejos de lo que ya está en RG.

**Ya publicado en origin/main de DOC:** 5 coincidencias rp, en `PROMPTs/Crear-Temario-Guias-Ejemplos/Crear-Temario-Y-Definir-Guias-Estudio-y-Ejemplos.md:57` (2) y en `…/INPUTs/Idea-Inicial-Ejemplo-Integrador.md:64,66,68`.

**Datos personales y de la institución:**
- correos: sólo el noreply de coautoría (7 archivos, como `Expedientes/0002/evidencia/013-carta-base-tecnica.md:31`) y dos plantados para V3 (`verificar/probar.py:146`);
- teléfonos, DNI y listas de pasantes con nombre: 0. Los aciertos de teléfono son rangos de renglones y puertos; «legajo» es una metáfora (`Laminas/LC-00-Conjunto/conceptos/Concepto-B.md:39`);
- IP de red privada: `Bitacoras-Redaccion/Guias/Complemento-Entorno/U-N6.5.md:569` (y su copia), `Bitacoras-Redaccion/Preliminar/Notas/Armado.md:28` y `Bitacoras-Redaccion/Integracion/ID-1/Notas/Verificacion-1157.md:24`;
- persona (V2): 4;
- institución: la ruta del repo institucional, 64 veces en 35 archivos (por ejemplo `INPUTs/Fundamentos-Proyecto.md:8`), y 45 menciones de facultad, universidad o municipalidad;
- costos (ktok, tokens): unos 2.000.

**RG publicado:** V2 da 0 hallazgos y 3 excepciones D13 (`Presentaciones/Presentacion-001/Guion.md:180,190`). **Ningún V mira píxeles:** V1 a V3 leen texto, SVG incluido (`comun_v.py:31`); V4 sólo comprueba que la imagen exista (`V4_enlaces.py:9`); V5 a V9 no las tocan. 8 imágenes de RG no las nombra ningún .md (LC-00-pantalla.png, LG-03.png, LG-06.png y .svg, y 4 SVG de `Presentacion-001/Laminas/fuentes`).

## 3. Las reglas que rigen hoy

1. Carta 037 §2, regla 1: en RG nada de la bitácora, hosts, repos privados, secretos ni personas (`CT/OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/037-carta-cohesion.md:21`).
2. «Nada de la construcción se publica sin mi revisión»: `CT/Redaccion-Guias-Y-Ejemplos.md:164` (y L113), con la cita en `CT/OUTPUTs/Plan-De-Desarrollo.md:503` (§6.3). **Revocada:** `0002/actuaciones/041-…publicacion.md:8,14` (la regla nueva en L17-19) y `Cohesion/Decisiones-Presidencia.md:262`.
3. Plan §5.7 (`Plan-De-Desarrollo.md:403-413`): bitácoras y expedientes no van al repo; «Los dos repos son públicos» (L407).
4. Alcance de las láminas («no nombra infraestructura propia, hosts ni servicios privados»): `Laminas/LC-00-Conjunto/LEEME.md:8`, `LG-05…/LEEME.md:30`, `LG-06…/LEEME.md:97`, `LG-MAP…/LEEME.md:73,95`; la lista va por variable (`LG-03…/LEEME.md:82`).
5. `Cohesion/armado/laminas/verificar_todas.py:1-17` pasa el bloque V2 a los 12 `verificar_<lámina>.py`; ninguno abre un PNG (miran definición y SVG).
6. `Bitacoras-Redaccion/Presentaciones/Presentacion-001/Laminas.prohibidos.json` (15 términos y 5 de jerga, «vive en las notas») lo usa `RG/Presentaciones/Presentacion-001/Laminas/Generadores/verificar.py:13,38,70` sobre el texto visible y los nombres de archivo.
7. KB: `Rules/Rule-Expediente.md:218-235` (§3.6: capturas e imágenes a `evidencia/local/`; la imagen versionada lleva su `.txt`) y L249-269 (§3.8, S2: la compuerta corre en público y en privado). `Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md:215-233` y L426-428 (el `.gitignore` de `evidencia*/**/*.png`). Ese `.gitignore` está en Expedientes/0001; falta en la raíz de DOC y en Expedientes/0002.
8. LD: `Guides/Media-File` es sólo el servicio Tus; `Documentacion-Tecnica/Creacion-Guias-Tecnicas/40-Diseno/LLD.md:88` (Mermaid) y `70-Usuarios/User-Manual.md:120-131` (capturas). **No hay regla** de imagen pública o privada.
9. `.Media`: `Infra/Infra.Media/README.md:3` («Material no versionado…»); las 17 `*.Media` del workspace están fuera de git. **No hay** una para Documentacion-Referencia.
10. Devolución 0011 §1.4 (L112-122): imagen según su papel.

## Lista exacta para Pub-DOC

- **Pasan:** `README.md` y `.gitignore` de la raíz, iguales a origin/main. **Imágenes: 0.**
- **No se commitea** la modificación local de `PROMPTs/Indexado/*.md`.
- **Lo decide Pub-DOC:** los 10 borrados de `PROMPTs/Crear-Temario*` (sacan de main los prompts del PO; el historial los conserva).
- **Antes del push:** comprobar la visibilidad y sumar a la raíz `evidencia*/**/*.png|jpg`.

## Lo que no pude comprobar

- El texto de las imágenes rasterizadas (sin OCR): sólo miré mapa-simple.bmp, mapa-1.jpg y la equivalencia; sin datos personales.
- Si las 4 coincidencias «persona» y las 45 menciones de instituciones son datos no públicos: [SIN VERIFICAR].
