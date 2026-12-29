# Pendientes de la presidencia en la guía 1

Lo que los aplicadores dejan a la presidencia porque toca `RG/`, otro capítulo o una corrida. Una sección por fase, con el capítulo, lo pedido y su nota de origen (`Notas/<cap>.aplicacion.md`). Lo despacha una fase de costuras al cerrar la ola 3, salvo lo que la presidencia resuelve al hacer el commit.

## 1144 (N1), cerrada a las 07:20 del 9/12

**Corridas pendientes (marcadas «pendiente de corrida» o SIN VERIFICAR en el texto):**
- U-N1.0, H3 y H11: el `Contains` de la línea 28 y el nombre del enum. H4: el material de C# no tiene `SALIDA.md`.
- U-N1.1, H4: un `global.json` que pide un SDK ausente.
- U-N1.4: la sonda de 22003 y del redondeo a `12.346`. Después de la 1233 tiene que dar 422; el texto se alinea con la salida.
- U-N1.5, H1: la copia previa.
- U-N1.6, H3.
- U-N1.9, H2: la espera de la base con `pg_isready`.
- U-N1.10, H12: `Ripio` pasa a `NoPavimentada`.

**En `RG/` (el aplicador no lo edita):**
- `EJ-N1.22-Errores-De-Arranque/SALIDA.md` L32 dice «cuatro compilaciones», pero la salida trae cinco (U-N1.10).
- `EJ-N1.11-Esqueleto/SALIDA.md`: la frase de H1 (U-N1.6).
- `EJ-N1.15-ADR-Capas`: las líneas 15, 40 y 56 del ADR 0001, y «la misma falla» en `SALIDA.md` y `README.md`. El capítulo dice «tal como está en la carpeta», y ya no son iguales (U-N1.7, detalle en sus notas).
- `Tramo.cs` de EJ-N1.12 y el capítulo, a la vez: «un invariante» (U-N1.4, H11).
- EJ-N1.18 (`RG/03-Metodos-Y-Marcos/`): no tiene `SALIDA.md`, y su documento repite preguntas que no están entre las seis (U-N1.9).
- Al hacer el commit: el hash de EJ-N1.14 en el capítulo, en `Ejemplos.sln`, en el `README.md` y en `sdk_validado` (U-N1.3). Las líneas de EJ-N1.14, .15, .17, .21 y .22 en U-N1.0 salen de la copia sin commit: tres comentarios `<!-- presidencia -->` (U-N1.0).

**Entre capítulos:**
- U-N1.0 L40 y L84: EJ-N1.14 no es un paso de la cadena (U-N1.3).
- U-N1.0 L50, el mermaid: remite a T-N1.0.2 por preguntas que ahora están en T-N1.1.3 (U-N1.1).
- U-N1.2: `883da15` tiene ahora cinco menciones; el texto suma anclas de la bitácora (`001`, `DET`, `N`) que en la etapa 6 no pueden quedar; el mermaid nuevo no se probó.
- U-N1.4, H6: el aviso es para U-N1.4 desde U-N1.0.

**Para `PL` 0.5 y `VIS`:**
- La forma de H9 de U-N1.5 y la de una unidad sin temas (U-N1.8).
- Medir el repositorio de la bitácora y sumarlo a `VIS` (U-N1.3).
- U-N1.7, H11: la pregunta es de `ART`; va como errata a la 2.1.3.

## 1145 (N2 y el anexo), cerrada a las 07:28 del 9/12

**Corridas pendientes:**
- U-N2.1, H2: el límite del conversor (SIN VERIFICAR).
- U-N2.2: volver a correr EJ-N2.10 con `RN99990020` entre los km 0 y 12,5 (H1), y EJ-N2.7 sin la referencia directa a Relational (H4, SIN VERIFICAR).
- U-N2.4: la corrida del cambio de nombre (sólo se midió el de la descripción) y la del digest.
- U-N2.5: «`ExecuteUpdate` sin autor: queda el anterior» y, opcional, `migrations script Trazabilidad Inicial`.
- U-N2.6: el digest de `postgis/postgis:18-3.7`, y el guion 3 con `createdb -T template0`.
- U-N2.8, H8: repetir el paso 12 con el filtro sobre el `.csproj`.
- Anexo: `migrations add` de TPC con el log de EF (H1; `EJ-N2.15/SALIDA.md` L63 afirma «sin error ni aviso» sin `LogTo`, U-N2.7), y `ST_SRID` de la línea guardada con SRID 0 (H5).

**En `RG/`:**
- `AltasConDao.cs` L11 de EJ-N2.17: «las usings»; además, fijar la revisión de EJ-N2.17 (U-N2.9).
- El `SALIDA.md` del anexo, H10.
- El commit de EJ-N2.9, y por qué la cadena no lleva el catálogo (U-N2.4).
- Las constantes de `CodigoDeTramo` y la precisión de `Tramo` en la cadena (U-N2.1, nota).

**Entre capítulos, cohesión y temario:**
- T-N2.1.1 no enseña `ComplexProperty`, aunque `ART` la hace su dueña (U-N2.7): cohesión.
- El nombre del archivo del anexo (H11): cohesión.
- El ancla `u-n2-5` (U-N2.9). El repo de `ART` y `PLAN` va a `VIS`.
- Deuda del temario: ninguna unidad enseña los niveles de aislamiento (U-N2.9).

## 1146 (ola 1 de N3 y N4), cerrada a las 07:27 del 9/12

**Decisiones:**
- U-N3.2, H1: ¿cookie o Bearer en el contrato? **Resuelta a las 07:2x en el despacho de la 1214:** cookie, por K-I.1; el Bearer queda como variante provisional de T-N3.2.4, «sin fuente hasta K-N1.a».
- U-N3.1, H1: construir o retirar EJ-N3.1 (la cabecera sigue A CONSTRUIR). U-N3.2, H2: construir o retirar EJ-N3.4 (`DET:L160`). `TR` §3 los da como E: hay que ver por qué el escritor no encontró la fuente.

**Corridas pendientes:**
- U-N3.1: el código con `[Required]`; la ruta `rn9999` sin normalizar; el alta sana por `curl`; y, opcional, un tramo sin código contra la compuerta.
- U-N3.2: el documento generado sin `ProducesResponseType` (H4); un pedido con `null` (H6b); `required` en la firma (H3); el token vencido con `ClockSkew` por omisión (H12, opcional).
- U-N4.1: quitar «lo que escribiste sigue acá» del `<span>` de EJ-N4.4 y correrlo con navegador.
- U-N4.9, en EJ-N4.19: que el menú no abra por foco y se cierre al salir el foco; que la prueba de colores cubra los `*.razor.css` y los colores con nombre; y una prueba del foco visible. H5 y H12 quedaron en parte.
- U-N4.4: el contraste de `--primario` en el tema oscuro y la variante de EJ-N4.6 para el navegador.
- U-N4.6, H9: correr de nuevo con `RN99990020`.

**En `RG/`:**
- `EJ-N4.4/SALIDA.md` y la nota de ejecución niegan su propia captura del paso 5 (U-N4.1).
- `SALIDA.md` de EJ-N3.5 o EJ-N3.6, pasos 4 y 5 (U-N3.2, H4 y H5).
- `ultimo-tramo.js` L1-L2 de EJ-N4.18: llevar el comentario corregido (U-N4.6).
- El hash del commit en U-N4.6 (H10) y en EJ-N3.2 (U-N3.1, H10).

**Entre capítulos y erratas:**
- U-N4.4 L1843 confunde dar de baja con borrar un tramo con bacheos: revisarla con U-N2.5.
- Las erratas a `ART` T-N4.9.1 y a `ENM-E` E1 (U-N4.9), y la de EJ-N4.18 (U-N4.6), van al expediente 0002. Las dos propuestas de G4 de U-N4.1 van al temario.
- El repo de `ART` va a `VIS` (U-N4.1).
- U-N3.2, H12: la medida de 4,1× es un dato para la presidencia.

## 1147 (ola 2 de N4), cerrada a las 08:54 del 9/12

**Decisiones:**
- U-N4.2, H1 (P1): la forma del 422 con campo en el panel.
- U-N4.3: la fila de baja en la versión 0.3 del caso; HC-6 no tiene lugar en ningún U-N4.x (va a la errata 2.1.3).

**Corridas pendientes:**
- U-N4.2: H5, H9 y H12.
- U-N4.3: EJ-N4.5, el digest de PostGIS, `NotifyValidationStateChanged` y la región viva fuera del `@if`.
- U-N4.10: el viaje en un navegador, con el panel y con el anfitrión HTML (incluye `__internalId`), y un tramo con `codigo: null` en el fixture (H1).
- U-N4.7: H1 (`tabindex` acotado), H10 (las dos aserciones del 400) y H12 (el digest de PostGIS).

**En `RG/`:**
- U-N4.7, H9: el comentario de `Requisitos.cs` cambió sólo en la guía; hay que llevarlo a `RG/`.
- U-N4.10, H12: para la presidencia (detalle en sus notas).

**Largo (alarma de la carta 026, línea 13):** U-N4.3 mide 172.727; T-N4.7.4, 52.153. Los dos van a la cohesión y a la errata 2.1.3 como propuesta de subdividir.

## 1214 (identidad y U-N4.5), cerrada a las 09:10 del 9/12

**Decisiones (presidencia, 9/12 09:1x):**
- **El reenvío de la cookie a la API.** El aplicador de U-N3.7 avisa que el `DelegatingHandler` no ve los servicios del circuito de Blazor (`TEM-CONSUMO` L125), y eso pesa sobre la forma que eligió U-N3.3 (despacho de la 1214). **El ejecutor del grupo de N3 lo verifica con una corrida:** una página interactiva que, ya en el circuito, llama a la API con la cookie. Si no anda, se corrige la forma en EJ-N3.9 y en la subcadena (EJ-N3.11, EJ-N3.14, EJ-N3.15 y EJ-N4.12), y el texto de U-N3.3 se alinea.
- **EJ-N3.1, EJ-N3.4, EJ-N3.7 y EJ-N3.10** salen de `LD/Guides/RestAPI/`, que no está publicado en Lab-Documentos (sin seguimiento en el clon). Quedan como «Ext pendiente». Si no se publica antes de la cohesión, salen de la guía: el texto ya no depende de ellos (U-N3.1, U-N3.2, U-N3.4 y U-N3.7 lo dicen). Publicarlo es de quien pidió: P-7.

**Corridas pendientes:**
- U-N3.3: `Secure` (H2) y `WWW-Authenticate` (H3).
- U-N3.4: la etiqueta de la prueba en `RG/`.
- U-N3.5, H1: repetir los pasos 3 y 5 después del 7.1, con el mismo `HOME`; la recaptura con comillas (H7).
- U-N3.6: sacar `tramos_qgis` de `Bacheos` en la migración (H1), y la suite entera con la falla 1, leyendo la base después del 500 (H3).
- U-N4.5: `NotAuthorized` en un navegador (SIN VERIFICAR).

**En `RG/`:**
- U-N3.3, H1 y H6: los comentarios de `Program.cs` de EJ-N3.9; después, volver a copiar el bloque al capítulo.
- U-N3.4: sumar EJ-N1.22 a `Ejemplos.sln` y a `README.md`.
- Los archivos de cookies de curl de EJ-N4.12 (`carga.txt` y `consulta.txt`) ya se borraron antes del commit `73a6603`.

**Entre capítulos:**
- «por omisión» en U-N3.2 y U-N3.3 (U-N3.4).
- La marca de T-N3.5.3 (H3) y la pregunta para `ART:L826` (H6, errata 2.1.3).
- EJ-N3.7 como «Ext pendiente» también en U-N3.7.
- `<rev>` y el digest de PostGIS en todos los capítulos (U-N3.3, U-N3.5).

**Largo:** U-N3.3 mide 135.477, U-N3.4 136.982 y T-N3.6.1 51.075, por encima de 30.000 (alarma de la carta 026, línea 13).

## 1215 (ola 3), cerrada a las 09:54 del 9/12

Todas las marcas «ola 3» quedaron reemplazadas. Lo que dejan las piezas (detalle en sus notas de aplicación):
- **EJ-N1.20** (`Notas/U-N3.1.EJ-N1.20.aplicacion.md`): los comentarios en `RG/` (H1 y H6), con el paso 2 corrido otra vez; la orden del paso 7 en `SALIDA.md`; y, si se decide, la orden de la espera. T-N3.1.2 mide 45.477 (alarma).
- **EJ-N2.I** (`Notas/U-N2.6.EJ-N2.I.aplicacion.md`): H1, H6 (depende del aviso de «Dónde»), H7 y H12; la corrida del README tal cual (H5, opcional). T-N2.6.2 mide 30.904 (alarma).
- **La prueba de autor** (`Notas/Prueba-De-Autor.aplicacion.md`): H2, los README de `RG/`; H3, H4, H10 y H11. U-N3.6 quedó igual: EJ-N3.15 ya prueba el autor de la sesión.
- **U-N4.8** (`Notas/U-N4.8.aplicacion.md`): H3, generar las `SALIDA.md` de lectura de EJ-N4.15 y EJ-N4.16; la errata de EJ-N4.17 (ya en la 2.1.3); el clon de `LE/` está atrasado (hacer fetch antes de citar).
- **H-1** (`Notas/H-1.aplicacion.md`): H1, la marca está en U-N4.5 L456; H7, la guía del flujo QGIS ↔ sistema, a la errata.
- **La costura de U-N4.4 con EJ-N4.20:** sin pendientes; sólo el teclado de EJ-N4.20 (Escape) queda SIN VERIFICAR.

## La mesa del largo (1235) y la carta 026, para la 1234

- El ajuste mecánico (carta 026 §2.1): fuentes por sigla después de la primera del capítulo, entorno en forma corta, la fórmula de C1. Con script y `diff` por capítulo, sin podar lo que la refutación sostuvo.
- Las pistas de las preguntas guía (§2.2): unas 416 preguntas en la parte 5; 46 de las 59 leídas no tienen ninguna.
- Las órdenes que faltan (§2.3), empezando por U-N2.5, pasos 3, 7 y 8.
- U-N4.9 (§2.4): la corrida en navegador con captura, que cierra sus 22 SIN VERIFICAR de navegador; el menú que el texto da por incorrecto (L71, L702).
- Las siglas internas (§2.5): E1-E7, C1-C5, `PC:`, `ART`.
- U-N2.5 L294: el bloque va «sin los `using`», un hueco de M4 (`Largo.refutacion.md` §1).

**Para la etapa 6:** la limpieza quita sólo el `<!-- etapa 6 -->` literal y los comentarios fuera de código. Las marcas `<!--Blazor:{"type":"server"` de U-N4.1 (L119, L264-L266, L520, L558) están en código, se ven bien y no se tocan: un regex ingenuo de comentarios se lleva unos 24.000 caracteres del capítulo.
- **Playwright (INFRA, 9/12 08:0x):** sólo la imagen que ya está en i9dev, `mcr.microsoft.com/playwright:v1.62.1-noble`, con `correr-con-turno.sh` y 2 CPU. Otra etiqueta o un pull es una pregunta al PO, y la pieza se frena hasta que conteste.

## 1236 (lo que le falta a la guía 1), cerrada a las 11:47 del 9/12

Las pistas y las órdenes ya están. Lo que dejaron los revisores (`Notas/Falta.G<n>.revision.md`) va a la cohesión (1163) o a la 1328:
- **Para toda la guía:** las marcas E, E\*, Er, AC y Ext no se explican en ningún lado. Va una línea en la apertura de la guía, que remite a `ART` §0 (cohesión). La forma del ancla del Plan se elige una sola: comentario `<!-- etapa 6 -->`, como dice la carta 026, línea 9 (G4).
- **U-N1.7:** cinco anclas `PC:L…` a la vista dentro del bloque `~~~` del ADR 0002 (L403-L415), que pasan a comentario (G3).
- **U-N1.0:** una observación de redacción (G1). **T-N1.6.2:** un paréntesis que contradice el paso 9 (G3). **EJ-N1.22:** no se crea `/tmp/Program.cs.original`; y hay tres anclas rotas que ya estaban (G2).
- **U-N2.3:** seis preguntas guía traen la respuesta en la pregunta misma (G4). En **T-N4.3.1**, ¿se reponen las respuestas entre paréntesis de las preguntas 1 y 2? (G10). Decisión de la presidencia (11:47): la carta 026, línea 10, prohíbe dar la respuesta en la pista, y también en la pregunta. **Se quitan las seis de U-N2.3 y no se reponen las de T-N4.3.1.**
- **Órdenes que no están en `SALIDA.md`** (se corren y se capturan, no se inventan): U-N4.3, pasos 8 y 10 y cómo se deshace cada falla (G10); EJ-N4.12, la copia a `/tmp/*.orig`, cómo se obtiene `<token>` y cómo se paran los procesos (G11); U-N4.10, el paso 4 (`dist/`) y el 5 (el `rm` de la biblioteca) (G12); U-N3.3, el paso 7.7 (G8).
- **U-N3.5:** decir que primero se levantan los contenedores, y que repetir la primera línea del README cambia `CLAVE_BASE` (G9). **U-N3.1:** la base se llama `ej-n3-3-pg` en el texto y `tramos-pg` en la `SALIDA.md`; se alinea con `tramos-pg`.
- **C5** se define distinto en «Para quién» y en el marco (G10): manda el marco.
- **EJ-N4.6:** `-p 5091:5091` en la orden adaptada (G11). **Se aprueba** como criterio del material.
