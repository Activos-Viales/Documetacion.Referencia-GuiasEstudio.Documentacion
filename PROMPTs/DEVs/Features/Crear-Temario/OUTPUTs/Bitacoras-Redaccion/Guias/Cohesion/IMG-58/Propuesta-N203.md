Método: las dos notas de esta carpeta y el CSV; V1, V2 y V3 corridos de nuevo (lista privada en memoria); git de sólo lectura; API de GitHub
Fecha-hora: 2026-12-12 20:18-20:30 -03
Quién: «pro», consulta 58

# N203 aplicado: qué va a cada lugar y la lista para Pub-DOC

Aplica el plan del PO (devolución 0011 §1.4; folio 041 del expediente 0002). `DOC` = .Documentacion; `RG` = repo de las guías; `CT` = `DOC/PROMPTs/DEVs/Features/Crear-Temario`. **MB = 10⁶ bytes** (el BMP «de 24 MB» mide 25,15).

**Cambió desde la consulta:**
- RG no tiene nada sin subir: el PR #1 entró a main a las 20:01.
- El `.Private` existe, con `private: true` por API (`f0c4264`, 18:20; 2.237 archivos, 367 imágenes). RG y DOC: `false`.
- DOC público sigue en el 28/10 (14 archivos); en disco, 2.155 sin seguimiento.

## 1. Los tipos de imagen

683 archivos, 409,5 MB: 367 en DOC (266,2 MB; 324 son PNG) y 316 en RG (143,3 MB).

| Papel (definición del PO) | Qué hay | N | MB |
|---|---|---:|---:|
| **Parte de un documento** | 12 láminas vigentes × 3 formatos (impresión 76,6; pantalla 48,0; SVG 1,3), iguales byte a byte en DOC y RG | 36 | 125,9 |
| | En RG: `mapa-simple.png`, Presentación 001 (37) y capturas de ejemplos e integración (146) | 184 | 17,2 |
| **Evidencia o referencia** | Teselas del expediente 0001 (6); SVG «antes» del armado (12); recortes que cita una nota de revisión (67); molde de LC-00 (1) | 86 | 13,6 |
| **Preliminar** | Recortes sin cita (202; 48,2); versiones anteriores (36; 32,3); `Preliminar/Images` (3; 16,4; copias de la vigente) | 241 | 96,9 |
| **Insumos del PO** | `mapa-simple.bmp` (su diagrama de Problema a Sprint Backlog; 25,15; RG ya lo publica en PNG idéntico píxel a píxel, 0,37); esquema de equivalencia (terceros; 4,48); 2 capturas de mapas web (terceros; 0,15) | 4 | 29,8 |
| Generadas | Teselas de `EJ-N9.8/dist`, ignoradas por git | 96 | 0,15 |

## 2. Dónde va cada tipo

| Lugar | Qué va | Por qué | Duplicados |
|---|---|---|---|
| **RG (público)** | De cada lámina: definición, generador (`tools/laminas/`), SVG, PNG de pantalla (incrustado) y de impresión (enlazado). La Presentación y las capturas de los ejemplos. **Ya está:** 220 imágenes, 143,1 MB. Recortes y versiones anteriores no van | La lámina va con su documento | La copia de DOC (142,4 MB repetidos) no se publica otra vez |
| **DOC (público)** | 10 textos, 82 KB. **0 imágenes** | Ningún documento que pase el barrido cita una imagen propia. Los 12 `LEEME.md` de lámina dan de 27 a 61 coincidencias de V1 | — |
| **`.Private`** (Activos-Viales, privado) | Toda la mesa: bitácoras, expedientes, notas al PO, devoluciones, láminas con sus versiones, insumos. La evidencia y la referencia, con su expediente; lo de terceros | Decisión del PO: la mesa entera | Tiene todo, también lo de RG |
| **`.Media` sin versionar** | `GROUPs/Activo-Viales/Activo-Viales.Media/Documetacion.Referencia-GuiasEstudio.Media/` (se crea; la del grupo ya existe, fuera de git). Capturas de trabajo nuevas, renders intermedios, recortes sin cita | §1.4: se descarta o se archiva al cerrar el informe | Sin respaldo: lo que valga se cita y pasa a evidencia |

Las 241 preliminares de hoy ya están en el `.Private` y no se mueven ahora. Al cerrar el expediente 0002 se descartan las 3 de `Preliminar/Images` y los recortes sin cita.

**Corrige al inventario:** sus 76 imágenes «para DOC» las cita un LEEME, y ningún LEEME pasa el barrido; 36 ya están en RG.

## 3. El control antes de subir

**La regla «nada se publica sin la revisión del PO» está revocada** (`0002/actuaciones/041-…publicacion.md` L8 y L14). Siguen V1 a V9, el revisor independiente, el PR y la visibilidad antes de cada push.

- **Texto (automático):** V1, V2 y V3 sobre **el árbol que se va a subir** (el índice exportado), no sobre el disco. Lista vacía = rojo.
- **SVG:** es texto y los controles lo leen (43, con 0 coincidencias).
- **PNG de lámina:** ningún verificador lee píxeles (`V4_enlaces.py` L9 sólo mira que exista). Su texto sale de la definición y se controla ahí, con `verificar_<lámina>.py`.
- **Capturas y evidencias (se miran):** hoja de contacto, por alguien distinto de quien capturó. Constancia de hoy: `Inventario-Imagenes.md` §5 (251 más 4 insumos; ninguna persona real, host, IP no local, sesión ni token). En adelante, cada captura entra con un renglón en su nota: quién la miró, fecha y sha256.
- **Terceros:** en lo público, sólo ruta y sha256.
- **Regla escrita de imágenes:** no había ninguna de público o privado. Lo más cercano: `Rules/Rule-Expediente.md` L218-235 de la base de conocimientos (capturas a `evidencia/local/`). Desde hoy rige §1.4 (L112-122).

## 4. El peso

`Guias/` de RG: 71 archivos, 127,1 MB. PNG: 22, **117,4 MB** (92 %); impresión 71,2 y pantalla 46,2. El archivo mayor pesa 15,4 MB; RG entero, 171,2 MB.

GitHub: «GitHub blocks files larger than 100 MiB» y «ideally less than 1 GB» (https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github). **Ningún límite está cerca.**

| Opción | Lector | Repo |
|---|---|---|
| A. Impresión como adjunto de una versión | Un clic más | −71 MB. «We don't limit the total size of the binary files in the release» (misma página). La historia no se achica |
| B. PNG a 256 colores | Hay que mirar los bordes del texto | Medido en 4 láminas: queda del 31 % al 40 % del peso, con PSNR de 52 a 56 dB. LG-01 de impresión no la abrió ImageMagick. Se mide cada una |
| C. Git LFS | Necesita git-lfs | Plan gratuito: 10 GiB al mes; «Forking and pulling a repository counts against the parent repository's bandwidth usage» (https://docs.github.com/en/billing/concepts/product-billing/git-lfs) |

**Decisión:** hoy no se toca. En la ronda de UICascaron, que regenera las láminas, va A, y B en las de pantalla si pasan la medida y la mirada. C se descarta. El BMP queda sólo en el `.Private`.

## 5. La migración

1. **Hecho:** Priv-1. **Pero el `.Private` está atrás del disco:** faltan 8 archivos (0,3 MB) y 27 difieren (41 MB: LG-08 regenerada, notas de cohesión). **Paso 0 de Pub-DOC:** `sincronizar.sh` y 0 diferencias.
2. **Hecho:** las guías (PR #1). Un mensaje nombra una fase (`e822ddf`) y queda así: reescribirlo sería forzar main.
3. **Pub-DOC,** en una rama desde origin/main:
   - `git add --pathspec-from-file=publico-documentacion.txt`; **nunca `-A` ni `.`**;
   - `git add -u -- PROMPTs/Crear-Temario PROMPTs/Crear-Temario-Guias-Ejemplos` (los 10 borrados);
   - `PROMPTs/Indexado/*.md` no se toca: la versión local da 5 de V2; la de main, 0;
   - esperado en el índice: 8 altas y 10 bajas; `.gitignore` y `README.md`, sin cambio;
   - exportar el índice a una carpeta temporal y correr ahí V1, V2 y V3 (`--raiz`);
   - API: `private` de los tres repos; después, PR con conformación automática.
4. **Historia de DOC:** dos prompts viejos de main nombran repos privados (5 coincidencias; `Publico-Privado.md` §2). Salen del árbol y la historia los conserva: son nombres, no secretos.
5. **Lo que necesita la cuenta del PO:** crear, nada. La organización tiene permiso base «read» y 4 miembros, todos dueños: **un miembro nuevo leería el `.Private`.**

## 6. Decisiones

De la presidencia:
- **D1.** Imágenes a DOC público: 0.
- **D2.** Los 5 temarios del PO que pasan los tres controles se publican: son del tipo de lo ya público.
- **D3.** `Temario-Manejo-Mapas.md` no va: enlaza dos capturas de terceros (L29 y L53) y la mesa no edita archivos del PO.
- **D4.** Se suben los 10 borrados: 3 de esos archivos no pasan el barrido y 3 sólo cambiaron de carpeta.
- **D5.** Lo preliminar ya subido al `.Private` no se mueve; lo nuevo va a la `.Media`.
- **D6.** Peso: A y B en la ronda; LFS no.
- **D7.** Pub-DOC verifica el índice exportado, no el disco.

Para el PO:
- **P1.** Antes de sumar pasantes, bajar el permiso base a «ninguno» o sumarlos como colaboradores de los repos públicos.
- **P2.** Aviso: si no quiere públicos sus 5 temarios, se quitan antes del lun 14 a las 10:00.

## 7. La lista para Pub-DOC

`publico-documentacion.txt` (esta carpeta): **10 archivos, 81.773 bytes (0,08 MB), 0 imágenes.** Son `.gitignore` y `README.md` (iguales a main), 3 de `CT/INPUTs/TMP/` (los de main, en su carpeta nueva) y 5 temarios de `CT/INPUTs/`.

**Prueba:** la lista y los 2 de Indexado de main, en una carpeta aparte: V1, V2 y V3 verdes sobre 12 archivos. Con un archivo que no pasa, V2 rojo (4); con la lista vacía, rojo.

DOC público queda con 12 archivos. El resto del disco (unos 2.160, cerca de 299 MB) queda sólo en el `.Private`. De los 105 textos limpios no van 95: 60 de bitácora, 33 de láminas (12 SVG ya en RG), 1 de expediente y `Temario-Manejo-Mapas.md`.

**Sin abrir:** `DOC/Mis-Devoluciones/` (71.435 y 10.430 B) y `CT/Establecer-Planificacion-Y-Temario.md` (8.653 B): sin versionar en DOC, presentes en el `.Private`. `CT/INPUTs/Mis-Devoluciones/` no existe.

**Lo que dudé:**
1. D2: «pasa sólo lo que supere el barrido» es condición, no orden. Procedencia de los temarios: [SIN VERIFICAR].
2. D4: la alternativa es bajar sólo los 3 que fallan.
3. El encargo decía que la revisión del PO «se mantiene»; apliqué el folio 041.
4. Si `git pull` acepta en el disco los 8 archivos nuevos, hoy sin seguimiento: [SIN VERIFICAR].

## 8. Texto para Mi-Claudia

**Consulta 58 (N203): el plan del PO, aplicado. Aviso.**

1. **Qué son.** En la carpeta de la mesa hay 367 imágenes (266 MB; 324 PNG):
   - **láminas vigentes:** 36 archivos, 126 MB (12 láminas en impresión, pantalla y SVG). Ya están publicadas, idénticas, en el repo de las guías;
   - **evidencia o referencia:** 86, 14 MB (teselas del expediente 0001, el «antes» de las láminas, recortes que cita una nota de revisión);
   - **capturas de trabajo:** 241, 97 MB (202 recortes sin cita, 36 versiones anteriores, 3 copias);
   - **insumos del PO:** 4, 30 MB. `mapa-simple.bmp` (25 MB) es su diagrama del descenso de Problema a Sprint Backlog; las guías ya lo publican en PNG, idéntico, con 0,37 MB. Los otros 3 son de terceros.
2. **Dónde va cada tipo.**
   - **Repo de las guías (público):** las láminas con su fuente y las capturas de los ejemplos. Ya está: 220 imágenes, 143 MB, publicadas hoy a las 20:01.
   - **.Documentacion (público):** 10 textos (82 KB) y **ninguna imagen**. Ningún documento publicable cita una imagen propia.
   - **.Private** (ya creado; privado, comprobado): toda la mesa, 2.237 archivos, unos 300 MB, con la evidencia y lo de terceros.
   - **.Media sin versionar** (dentro de `Activo-Viales.Media`): las capturas de trabajo nuevas. Las de hoy ya quedaron en el .Private y se descartan al cerrar el expediente.
3. **Qué no es público.** Bitácoras, expedientes, notas al PO, devoluciones, el plan y los borradores: tienen unas 3.000 menciones de equipos, rutas, sesiones y repos privados, y 4 de personas. No hay teléfonos, documentos de identidad ni listas de pasantes. En lo ya público hay 5 menciones de nombres de repos privados en dos prompts viejos: salen con esta publicación (la historia las conserva; no son secretos).
4. **Regla de imágenes.** No había ninguna escrita sobre público o privado. Desde hoy rige el §1.4 de la devolución 0011. El control: el texto, automático; las capturas, miradas (251 hoy, sin personas, equipos ni claves a la vista).
5. **Lo que sigue.** El lun 14 de 10:00 a 12:30 se publica el .Documentacion con esa lista, después de poner al día el .Private (hoy le faltan 8 archivos y 27 cambiaron). El peso no apremia: el archivo mayor tiene 15 MB y GitHub bloquea desde 100. En la próxima ronda de láminas, las de impresión (71 MB) pasan a adjunto de una versión.

**Dos puntos para el PO:**
- En la lista van 5 temarios suyos que nunca se publicaron (contenedores, SDD, stack .NET, autenticación, arquitectura). Si no los quiere públicos, que avise antes del lun 14 a las 10:00.
- La organización da lectura a todo miembro, y hoy son 4, todos dueños. Antes de sumar pasantes conviene bajar ese permiso a «ninguno», o sumarlos sólo a los repos públicos; si no, verían el .Private.
