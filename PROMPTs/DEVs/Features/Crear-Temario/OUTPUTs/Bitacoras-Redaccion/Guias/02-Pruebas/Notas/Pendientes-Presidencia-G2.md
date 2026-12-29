# Pendientes de la presidencia · guía 2 (Pruebas)

Lo que las mesas de la guía 2 dejaron para la presidencia, por fase. Cada punto dice quién lo toma: la **1328** (costuras de las guías 2 a 7: lo que pide una corrida o un cambio en `RG/`) o la **1163** (la cohesión: forma, largo y remisiones). Fuente de cada punto: `Notas/U-N5.k.aplicacion.md`.

## 1149 (U-N5.1 a U-N5.7), cerrada a las 12:16 del 9/12

Siete capítulos, 557.734 caracteres medidos con `wc -m`. Ningún hallazgo rechazado. Los ejemplos están en el commit `8c097dc` de `RG/`. Los ejecutores no dejaron nada encendido.

### Decisiones de la presidencia (12:2x)

1. **Una sola forma para nombrar un ejemplo de otra guía** (U-N5.3 P3, U-N5.5 H-8). Hoy la guía 2 usa tres formas: «E, guía 1», «AC de la guía 1, construido…» y «AC con `SALIDA.md`, guía 1». Desde ahora se usa una sola: **`EJ-Nx.y (<su marca en la guía de origen>, guía n)`**, por ejemplo «EJ-N4.10 (AC, guía 1)» o «EJ-N4.4 (E\*, guía 1)». La marca es la que el ejemplo tiene en su guía. No se inventa una marca nueva, y «E\* con salida» no se usa, porque contradice `PL` §5.1. La aplica la **1163** en las guías 2 a 7.
2. **La cabecera de T-N5.5.3 sigue «E1 · C2»,** como el trazado (U-N5.5 H-2). E5 se trata en U-N4.8 y en la guía 7 (U-N13.7), y el texto ya remite allá. Sumar E5 a la cabecera cambiaría el trazado sin que la sección lo cubra.
3. **La fila E1 de U-N5.4 queda** (U-N5.4 P3, punto 7). HC-8 es «E1, E2» (`Caso-De-Estudio.md` L147), así que E1 tiene sustento en el caso. No va a la errata. La fila cita HC-8 como su soporte (**1163**, una línea).
4. **T-N5.2.2 no se parte** (U-N5.2 H5, aviso de la carta 026, línea 13). Tiene cinco definiciones (doble, stub, fake, spy y mock), pero el id es del temario. La 1163 comprueba que se lea en orden y sin paráfrasis.

### Para la 1328 (corridas y `RG/`)

- **EJ-N5.7** (U-N5.2 H2): la tercera prueba pasa siempre, porque `?.` da nulo. Se saca o se reescribe para «sin ruta o código → incompleto», con su falla provocada. Cambian `TramoIncompletoTests.cs`, `README.md` y `SALIDA.md`, y el capítulo vuelve a copiar el archivo.
- **La frontera 400/422** (U-N5.3 P2): una falla que ponga en rojo sólo `Falta_un_dato_400`, por ejemplo la progresiva de destino sin `[Required]`, con su salida. Hoy el límite está declarado en el texto.
- **EJ-N5.8** (U-N5.4, puntos 1 y 10): el código de `LoQueLaCuentaDeLaAppNoPuedeTests` y el paso 7c de `SALIDA.md`; el comentario de `compose.yaml` (L1123 del capítulo), corregido en el archivo y copiado otra vez. ~~`SALIDA.md` muestra `--env-file ../../../../pruebas.env`~~ **No aplica (presidencia, 15:3x):** es el diseño. El README de EJ-N5.8 pide copiar `.env.example` fuera del clon (L35) y correr con esa ruta (L41), y EJ-N5.11 hace lo mismo con `e2e.env`. La observación de las 12:1x estaba mal.
- **EJ-N5.3** (U-N5.5 H-1): como Er, desde `git archive 59399ba`, con `scripts/pruebas.sh chromium` y su falla provocada. El texto lo deja SIN VERIFICAR hasta entonces.
- **EJ-N5.9** (U-N5.6 H1 y H2):
  - la fila TC-201 de la API pasa a «parte: no mira lo consultado», y un caso nuevo en `AltaDeTramoCriteriosTests` compara lo consultado con el alta;
  - `VERSION_DEL_CODIGO` va en `compose.yaml` y `.env.example`, y se corre el compose publicado tal cual. Cambian `matriz.psv`, el `.cs`, el informe y `SALIDA.md`.
- **`Definicion-De-Terminado.md` con el texto literal del Plan** (U-N5.6 H9). Es un cambio en `RG/` sin corrida, y después el capítulo lo copia.
- **EJ-N5.14, paso 5** (U-N5.7 H10): una cadena que nombre `MovilidadUrbana.Web.Infrastructure` en `Application`, con su salida.
- **EJ-N5.10, sin corrida** (U-N5.7): el §5 de `Guion-De-Usabilidad.md` y los comentarios de `sesiones.psv` y `defectos.psv`, con el texto de los tres bloques del capítulo. Hasta entonces no coinciden con `RG/`.

### Para la 1163 (cohesión)

- **U-N5.1:** los rótulos en negrita de T-N5.1.3, puestos en lugar de preguntas, pasan a preguntas guía con su pista (`PL` §5.2; carta 026, línea 10). Además, U-N5.1 llama «prueba» al método (U-N5.6 H4).
- **Las secciones de más de 30.000 caracteres** (carta 026, línea 13; la misma regla que en la guía 1): T-N5.3.1 (45.984), T-N5.4.1 (32.400), T-N5.4.2 (33.532), T-N5.4.3 (34.617), T-N5.6.1 (40.336), T-N5.6.4 (30.610) y **T-N5.7.2 (58.351)**. No se parten, porque los ids son del temario. La 1163 busca paráfrasis y archivos copiados enteros que puedan remitir a `RG/` por ruta. T-N5.7.2 va primero.
- **La marca única** (decisión 1) en las guías 2 a 7, y la fila E1 con HC-8 (decisión 3).

## 1221 (U-N5.8, EJ-N5.13 en U-N5.4, EJ-N5.11 en U-N5.5 y el frontmatter), cerrada a las 15:34 del 9/12 · commit `b71537c`

Son 14 agentes: 583,7 contra 395, 1,48×, con un [DESVÍO] informado y el tope ampliado a 650 (falla 116, de la presidencia). La variante con Testcontainers de EJ-N5.8 corrió con rc 0, y Ryuk se fue solo. El verificador da CONFORME en los puntos 2 a 4. El 1 sale OBSERVADO porque T-N5.4.1, de 32.400, no estaba señalada; queda en la lista de la cohesión. El 5 también sale OBSERVADO: en U-N5.4 cambiaron L605 y L1318, fuera del hueco, pero están declaradas en el H-4.

### Decisiones de la presidencia (15:3x)

1. **L605 y L1318 de U-N5.4 quedan.** Están declaradas en el H-4 y corrigen dos afirmaciones falsas (la parte 1 y la pista de la parte 5).
2. **La pregunta nueva del H-4 de U-N5.4 entra.** El texto está listo en `U-N5.4.aplicacion-1221.md` y lo pega la 1163 en la parte 5.
3. **El H-4 de U-N5.5 se aplica en la 1163:** pasa parte de T-N5.5.1 a T-N5.5.4, y T-N5.5.1 baja a unos 36.700. El H-5 también: la tabla de la apertura suma EJ-N5.11.
4. **La plantilla del caso de prueba suma el campo «Origen»** (a mano, generada con IA o desde la spec), al lado de «Vista en rojo». Es el dato que pide la regla de T-N5.8.2. Lo escribe la 1163.
5. **EJ-N5.13 no entra a la CI de este material.** Pide otra base y dos variables, y la fila E4 de U-N5.8 lo dice. No se cambia el código de `ci.sh`.

### Para la 1328 (corridas y `RG/`)

- **EJ-N5.12:** «En una rama» todavía figura en `README.md` y en `SALIDA.md` §2.
- **Sincronizaciones sin corrida:**
  - el comentario de `compose.yaml` de EJ-N5.13 (H-6 de U-N5.4);
  - lo que pide el H-11 en `RG/`;
  - `README.md` y `.env.example` de EJ-N5.11 (H-7 de U-N5.5).
- **La cabecera de T-N5.1.1** todavía dice que EJ-N5.7 está «A CONSTRUIR», y ya tiene su `SALIDA.md`.
- **Corridas optativas, si hay tiempo:**
  - en U-N5.4: la app cambia `Superficie` tras la corrección (H-2), y un tramo con código y sin ruta (H-5);
  - en U-N5.5: un rojo que llegue a la última aserción (H-2), el H-8, y la verificación del cliente 1.62.0 (H-10).

### Para la 1163 (cohesión)

- **Secciones de más de 30.000** (se suman a las de la 1149): T-N5.4.2 (56.263; +11,8 %, porque entra el ayudante entero), T-N5.4.3 (37.627), T-N5.5.1 (41.914; +34 %, por `compose.yaml` y `sistema.sh` enteros; con la decisión 3 baja a unos 36.700) y T-N5.4.1 (32.400).
- **Las decisiones 2, 3 y 4.**

## 1328 (costuras), cerrada a las 21:39 del 9/12

- **`Informe-De-Aceptacion.md` de EJ-N5.9, L8:** el rótulo de versión que pasó el ejecutor nombraba la fase. La presidencia lo cambió a mano por «a9d26fc, con cambios locales sin commit»: es el valor de `VERSION_DEL_CODIGO`, no un dato calculado. **Pendiente de corrida:** generar otra vez el informe con `VERSION_DEL_CODIGO` igual al hash del commit de las costuras, cuando el motor de contenedores de i9dev vuelva (está trabado desde las 20:56).
- Las corridas en BLOQUEO (turnos 1472 y 1481) y lo demás están en `Notas/Costura.barrido.md` y en `Cohesion/Corridas-Pendientes.md`.
