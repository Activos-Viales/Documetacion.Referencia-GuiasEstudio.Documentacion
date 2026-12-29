# Corridas pendientes de las costuras (fase 1328)

Lo que pide una corrida y no se hizo en la 1328 (carta 039 §3; carta 037, decisión 1). Sigue SIN VERIFICAR en el material. Cada barrido suma sólo las filas de su pieza.

## Guía 2 (`02-Pruebas`) · barrido 1328, 2026-12-09 21:5x

| # | Qué pide corrida | Dónde (texto) | Estado y motivo |
| --- | --- | --- | --- |
| G2-1 | Volver a correr EJ-N5.12 con EJ-N5.7 en 2 pruebas; decidir en qué se apoya T-N5.8.2 (falso verde) | U-N5.8 L182, L379, L394, L410, L452; `RG/…/EJ-N5.12-Suites-En-CI/README.md` L65 y `SALIDA.md` | hecho, 1398: T-N5.8.2 se apoya en la corrida nueva (§5b); el falso verde, en la de §2, dicha como anterior |
| G2-2 | EJ-N5.9: fallas A, B y C y filtro `Historia=HC-2` con la matriz nueva; informe con `VERSION_DEL_CODIGO` = hash del commit de cierre | U-N5.6 L778, L1177, L1217 | hecho, retrabajo del motor (turno 1495, 10/12): A con HC-2.1 parcial, B y C como antes, el filtro corre 4 de HC-2; informe con `d8f1763` |
| G2-3 | EJ-N5.13 `SALIDA.md` L838: la consulta entera (H-11) | `RG/…/EJ-N5.13-Casos-Bloques/SALIDA.md` | hecho, retrabajo del motor (turno 1500, 10/12): la consulta entera, la misma tabla |
| G2-4 | EJ-N5.8, paso 10b: 2.ª corrida limpia | `RG/…/EJ-N5.8-PostGIS-Cuenta-App/SALIDA.md` | hecho, retrabajo del motor (turno 1503, 10/12): `up` en `Healthy`, 5 de 10 en rojo, base intacta (paso 11) |
| G2-5 | Optativas: U-N5.4 H-2 y H-5 (EJ-N5.13); U-N5.5 H-2 y H-8 (EJ-N5.11); falla provocada de TC-201 (EJ-N5.9) | U-N5.4, U-N5.5, U-N5.6 | queda, 1398: suman casos y la cohesión no agrega |
| G2-6 | Filtro E2E de las suites | U-N5.8 L218 | hecho, 1398 |
| G2-7 | Corrida en GitHub Actions | U-N5.8 L396 | SIN VERIFICAR: con la publicación |
| G2-8 | Mensaje `${…:?falta …}` sin una clave | U-N5.4 L1516 | hecho, 1398 |
| G2-9 | `dotnet test --filter "Category=Testcontainers"` sin contenedor | U-N5.4 L1810 | hecho, 1398: sin acceso a Docker, en rojo (`DockerUnavailableException`); con .NET en el equipo sin contenedor sigue SIN VERIFICAR |
| G2-10 | PostgreSQL 19 con Npgsql 10.0.3 | U-N5.4 L1845 | queda, 1398: fuera de las imágenes fijadas |
| G2-11 | EJ-N5.11: el caso sin la espera; detectar un tramo que no llegó a la base | U-N5.5 L357, L550 | hecho, 1398: sin la espera, 4 de 5 en rojo (`ErrorDeEntrada`, dato perdido); sin `ConfirmarAsync`, rojo en la consulta a la API («0 matching items», rc 1); en la `SALIDA.md` de EJ-N5.11 |
| G2-12 | Orden de `E2G` §7.10 (un caso solo) | U-N5.5 L736 | hecho, 1398: desde `tests/MovilidadUrbana.E2ETests/` en `59399ba`, SDK 10.0.403: 1 de 1 en verde (rc 0); en la `SALIDA.md` de EJ-N5.3 |
| G2-13 | Registros del laboratorio en `59399ba` (EJ-N5.1, EJ-N5.5) | U-N5.2 L245, L414 | hecho, 1398: sin cómputo, con `git show 59399ba`: 49 casos (46 `[TestCase]` y 3 `[Test]`) y 18 `[Test]`, iguales antes de `946d023` |
| G2-14 | Lo que la salida de EJ-N4.10 declara que no ve (foco, lector de pantalla) | U-N5.5 L153 | queda, 1398: sin lector de pantalla |
| G2-15 | EJ-N5.8: `[Explicit]` y el comentario de `ConTestcontainers/BaseDeUnSoloUsoTests.cs` (L12, L16) todavía dicen «sin corrida», y la corrida está en `SALIDA-Testcontainers.md`; cambiar el código y volver a correr con `--filter "Category=Testcontainers"` | U-N5.4, T-N5.4.3 (el «Se lee así» de la variante con Testcontainers) | hecho, 1400: con el socket, rc 0, 1 de 1 en verde (turno 1738, carga 11,97); y el `OneTimeTearDown` sin `NullReferenceException` sin Docker, rc 1 (turno 1737). `SALIDA-Testcontainers.md`, sección nueva (antes: BLOQUEO, 1398, turnos 1529 y 1535) |
| G2-16 | EJ-N5.10: en `defectos.psv`, DEF-003 «pila del producto» → «lista priorizada» y el origen de DEF-004, «revisión cruzada» → «prueba automática»; la misma frase de la pila en `Guion-De-Usabilidad.md` §4; regenerar `Registro-De-Defectos.md` y el informe con `src/EJ-N5.10.Registro` | U-N5.7, T-N5.7.2 (el guion y `defectos.psv`, ya cambiados en el capítulo) | hecho, 1398: `defectos.psv` y el guion cambiados; build 0/0, 14 de 14, registro e informe regenerados (rc 0); el capítulo coincide con `RG/` |

## Guía 5 · SDD (Spec Kit) — barrido 1328, 2026-12-09

| Capítulo · lugar | Qué falta correr | Por qué no se hizo | Efecto si se corre |
| --- | --- | --- | --- |
| U-N8.2 L233 · U-N8.3 L232 (T-N8.2.1, T-N8.3.2) | SK-4 a SK-6 (plan, checklist, tasks) sobre la spec del pedido suelto (`EJ-N8.6/version-mala/`): ¿aparecen tareas de prueba sólo con la constitución? | Pide un modelo (carta 039: no hay modelos) | Cierra el SIN VERIFICAR; la presidencia ajusta `TR5` §9.1.2 |
| U-N8.2 L393 (T-N8.2.3) | Clarify sin la instrucción de tratar como pregunta los supuestos que contradicen la hoja (opcional) | Pide un modelo | Cierra el SIN VERIFICAR |
| U-N8.0 (4), U-N8.1 L296, U-N8.2 L20, U-N8.3 L22, U-N8.4 L33 | Render de los 8 bloques mermaid | Lo toma la 1165 (despacho) | Cierra el SIN VERIFICAR del render |


## 04-Agentes (barrido 1328, 2026-12-09)

Siguen SIN VERIFICAR en el material. Fuente: `BR/Guias/04-Agentes/Notas/Costura.barrido.md` §4 y las notas de G4-a y G4-b.

| Dónde | Qué pide la corrida | Por qué no se hizo |
| --- | --- | --- |
| U-N11.4 (H4 de la 1220, opcional) | Guardar el registro crudo de las tres corridas con modelo (LangChain, Agents SDK, MAF) si se repiten | Piden modelo; `guias-ia-modelos` no existe (carta 039) |
| U-N11.5 (H8 de la 1152, opcional) | `head -n 4` de los seis roles de BMAD en la `SALIDA.md` de EJ-N11.13 | Pide reinstalar BMAD, con red y `apt-get`. El texto ya se ancla en los `SKILL.md` de `v7.2.1` |
| `RG/…/07-Skill-Del-Caso/README.md` (EJ-N11.8) | El valor de varias líneas (`\|`, `>`) en el verificador | No estaba en la lista (G4-a) |
| U-N11.5 L895 (EJ-N11.8) | `skills-ref validate`, con versión fija | El despacho no trae el paquete; se eligió la segunda falla (H4 de U-N11.3) |
| U-N11.6 L455 y L465 | Que un agente de código siga la skill y resuelva la tarea 2 | Pide una sesión con agente y modelo |
| U-N11.5 L67, L70, L207, L208 y L454 | Lo que escriben los roles de BMAD y Agent OS en una sesión (rutas y contenido) | Pide una sesión con agente y modelo |
| U-N11.2 L315 | Que Claude Code cargue el agente definido tal como está | Pide el agente de código |
| U-N11.4 L81 | Los tres ejemplos con Gemini y con Claude por su API | Pide clave y modelo |
| U-N11.4 L83, L574 y L774 | Capturar el pedido (`"think": false`) y el tráfico del contenedor | Piden repetir las corridas con modelo y capturar |

## Complemento-Entorno (barrido 1328, 2026-12-09)

Filas que piden una corrida que no se hizo. Todas siguen SIN VERIFICAR en el texto. La nota del barrido es `Complemento-Entorno/Notas/Costura.barrido.md`.

| Capítulo · línea | Qué falta correr | Por qué no se corrió | Dónde va la salida |
| --- | --- | --- | --- |
| U-N6.5 L473 (H4) | Compose con la base `unhealthy`: qué hace con la API | Es de ID-1 y sólo lo toca INT; el despacho no trae la fila (`Costura.ENT-a.ejecutor.md`) | `ID-1/SALIDA.md` |
| U-N6.5 L364 (H5b) | La licencia MIT de docker-postgis, `image.source` y `POSTGIS_VERSION` | El mismo motivo | `ID-1/SALIDA.md`, paso 5b |
| U-N6.5 L364 (H6) | Las filas NuGet transitivas y sus licencias en `THIRD-PARTY-NOTICES.md` | El mismo motivo | Archivo de avisos de ID-1 |
| U-N6.5 (H7) | El mensaje literal del puerto ocupado (hoy sólo la fila 1 es literal) | El mismo motivo | `ID-1/SALIDA.md` |
| U-N6.6 L78, L365 y L438; U-N6.1 (EJ-N6.3) | EJ-N6.15 en GitHub Actions y con Compose 5.1.3 o 2.38.2; el PR real de EJ-N6.3 y la protección de rama | Se capturan con la publicación | 1165 |
| U-N6.2 L609 y L624 | Docker Desktop, Windows y WSL; otro motor, como Podman | No hay ese entorno | 1165 o quien pidió |

Otros SIN VERIFICAR del texto que no tienen fila en las listas. Los decide la presidencia, y no hay modelo involucrado:
- U-N6.1 L107: el archivo reducido. U-N6.1 L417: `.env` en PowerShell.
- U-N6.2 L195: el proveedor con PostgreSQL 19. U-N6.2 L538: `up -d`.
- U-N6.3 L240: la combinación de `.gitattributes`.
- U-N6.5 L383: lo que hace la base al levantarse. U-N6.5 L485: `pg_isready` sin `-h` durante la inicialización. U-N6.5 L586: la causa del 500. U-N6.5 L782: `pg_restore --clean`. U-N6.5 L1149: si `up` recrea los contenedores cuando cambió el código.

## 03-Desarrollo-Tradicional (barrido 1328, 2026-12-09)

| Dónde | Qué pide | Por qué no se hizo | Dueño | Si se corre |
| --- | --- | --- | --- | --- |
| G3-Pruebas L113 y tabla 8.1 (HC-2.3 a HC-2.5) | Ver fallar TC-203, TC-205, TC-206 y TC-207 y asentarlo en la `SALIDA.md` de EJ-N5.9 | El ejemplo es de la guía 2 (carta 039 §1). `Pendientes-Presidencia-G2.md` no lo recoge, y la `SALIDA.md` sólo trae `Passed` | G2-c (EJ-N5.9) | 8.1 pasa a «sí» en las tres filas y cambia el párrafo de 8.4 · hecho, 1398: falla D (D1 a D4) en la `SALIDA.md` de EJ-N5.9, las cuatro en rojo (rc 1); 8.1 en «sí» y 8.4 cambiado |
| U-N7.3 L442; U-N7.5 L170 | Las órdenes de EJ-N7.7 y EJ-N7.8 con `grep`, `sed` y `awk` de macOS (BSD) | No hay host macOS | sin dueño | Se quita el SIN VERIFICAR o se da la variante |
| U-N7.3 L291 | La verificación de EJ-N7.7 en Windows (Git Bash o WSL) | No se corrió en Windows | sin dueño | Igual |
| U-N7.7 L20; 00-Como-Leer L82 | El dibujo de los dos `gantt` de EJ-N7.10 en un visor | Es una captura, no una corrida | 1165 (decisión 3) | Se quita el SIN VERIFICAR |
| T-N7.3.1 y U-N7.6 (mermaid) | El render | El texto no lo marca, pero la decisión 3 lo deja SIN VERIFICAR | 1165 | — |
| `RG/Ejemplos/03-Tradicional/EJ-N7.5-Idea-Y-Descubrimiento/README.md` L23 (cohesión 1163, G3 #19) | «Cómo se usa», paso 1: leer las secciones 2 y 3 y la 1 al final, como T-N7.2.1 y ahora T-N7.3.2 | Cambia `RG/Ejemplos/`, que la cohesión no toca (carta 037 §1) | 1328 o presidencia | El `README.md` y los dos capítulos dicen el mismo orden |

## Guía 6 (`06-Capa-IA`) · barrido 1328, 2026-12-09 21:3x

Fuente: `BR/Guias/06-Capa-IA/Notas/Costura.barrido.md` §4 y las notas de G6-a a G6-e.

| # | Qué pide corrida | Dónde (texto) | Estado y motivo |
| --- | --- | --- | --- |
| G6-1 | EJ-N12.20, paso 2 tal como está escrito: la API con `-p 127.0.0.1:8080:8080` y los cuatro `curl` desde el host; después se quita «así no se corrió» | U-N12.1 L147 | hecho, retrabajo del motor (turno 1505, 10/12): las cuatro respuestas iguales, desde el host |
| G6-2 | EJ-N12.20, paso 3 con `--network guias-ia-publica` e `IA__Endpoint=http://gateway`; se reemplazan la orden y el registro | U-N12.1 L1300 | BLOQUEO, turno 1480. Pide levantar `servidor-local` (`ollama`, `nginx`), que no está en las imágenes de la carta 039: se decide |
| G6-3 | EJ-N12.22: una situación del guion con las dos herramientas juntas (o1 sin tramo en foco, la consulta y o2 con aprobación), con la API del README | U-N12.5 L1924 (T-N12.5.3, «Con modelo») | hecho, retrabajo del motor (turno 1508, 10/12): o1 rechaza las dos; o2 pide aprobar la escritura y la guarda |
| G6-4 | EJ-N12.26 (H1): el foco después de «Detener», de una sugerencia y de «no disponible», en Chromium a 1280, 768 y 390, más la observación del `@ref` | U-N12.9, T-N12.9.4 (las tres filas de la tabla de foco, el bloque 2 de la parte 2, la pregunta 4 y el punto clave) | hecho, retrabajo del motor (turnos 1498 y 1501, 10/12): arreglo aplicado en `RG/` y en el capítulo; foco al campo y al título en los 3 anchos; el `@ref` no se anula (variante: `body`) |
| G6-5 | EJ-N12.26, `corrida/sdk.sh` tal como quedó, con las dos `copiar` nuevas: reemplaza la sección A o deja la aclaración del «Dónde» | U-N12.9 (citas «líneas 36 a 41» y «44 a 48»); `RG/…/EJ-N12.26…/SALIDA.md`, «Dónde» | No hecha: se cambió sin volver a correr (D compila con esas líneas). Conviene en el turno de G6-4 |
| G6-6 | EJ-N12.25: el paso 1 con verbosidad normal, para nombrar las pruebas en el ADR 0004; además, un cambio en el control 5 de `verificar.sh` | U-N12.7 (T-N12.7.2); `RG/…/EJ-N12.24…/SALIDA.md`, «Lo que no se verificó» | No hecha: cambia código que copia el capítulo. Es de la cohesión |
| G6-7 | EJ-N12.25: la variante sin gateway, en el puerto del motor (H4 de la 1219) | U-N12.3 L1210 | SIN VERIFICAR: pide modelo (decisión 2 de la 1154) |
| G6-8 | EJ-N12.22: `ConModeloTests` y la rama `ollama` | U-N12.5 L1063 y L1922 | SIN VERIFICAR: pide modelo |
| G6-9 | EJ-N12.23: la orden del lector con modelo (H2, opcional) y la forma montada; README frente a U-N12.6 L759 | U-N12.6 L759, L773 y L1207 | SIN VERIFICAR: pide modelo. Hay que alinear las dos formas |
| G6-10 | EJ-N12.25: adaptadores de Gemini y de Claude | Frontmatter (`confidence`, `sdk_validado`) y U-N12.3 | SIN VERIFICAR por diseño (P-4, rama a): necesitan la clave de cada pasante |

## Guía 7 (`07-Aplicaciones-Moviles-UICascaron`, parte 1) · barrido 1328, 2026-12-09 21:4x

Fuente: `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Notas/Costura.barrido.md` y las notas de G7-a y G7-b. No incluye lo que no se cierra con una corrida: las políticas de las tiendas (U-N13.1 L467 a L587) y la lectura de `MauiApplication` (U-N13.2 L44).

| # | Qué pide corrida | Dónde (texto) | Estado y motivo |
| --- | --- | --- | --- |
| G7-1 | Paso 1 con token de GitHub Packages (`read:packages`): `dotnet new install` sin `add source`, y alinear EJ-N13.1 §3 con EJ-N13.6 y EJ-N13.7 | U-N13.1 L189, L270, L285; U-N13.4 L336; U-N13.5 L92, L277; `EJ-N13.1/SALIDA.md` L46; EJ-N13.6 §4; EJ-N13.7 §4 y §7.4 | SIN VERIFICAR: pide un token (no se lee ninguna clave) y la respuesta de UICascaron |
| G7-2 | Camino del lector con `scripts/contenedor.sh` / `guion.sh`: primera construcción de la imagen, `dotnet new` (H5) y `ci-local.sh` desde la máquina | U-N13.1 L367; U-N13.4 L324; U-N13.5 L315; U-N13.7 L23, L100 | hecho, 1398 (la compuerta desde la máquina corrió y quedó en rojo por NU1903: el verde, sólo con `NuGetAudit=false`, en G7-9); hecho, 1405 (0.1.5: EJ-N13.1 §10 y `ci-local.sh` desde la máquina en verde sin `NuGetAudit=false`, EJ-N13.10 §9) |
| G7-3 | Emulador con cuenta: bloqueo a los 5 min | U-N13.2 L653 | SIN VERIFICAR: la app de la plantilla sin cuenta no bloquea; pide app con cuenta (kvm 3/7) |
| G7-4 | Emulador: pantalla propia sin registrar, WebView viejo y estado terminal | U-N13.2 L151, L458 | SIN VERIFICAR: no se provocaron |
| G7-5 | Logcat del 403 y tráfico a 0.0.0.1 | U-N13.3 L354, L360 | SIN VERIFICAR: pide un pedido a otro origen (ejemplo nuevo; la 1328 no agrega) |
| G7-6 | Aviso del empaquetador con capacidad faltante en `requires` | U-N13.4 L336 | SIN VERIFICAR |
| G7-7 | Índice rechazado en el teléfono | U-N13.5 L512 | SIN VERIFICAR (registrado sólo por el framework) |
| G7-8 | App sin cuenta contra el receptor de EJ-N13.14 (401 en bucle) | U-N13.6 L754 | SIN VERIFICAR: ninguna corrida juntó app y receptor |
| G7-9 | Compuerta: clon con base `main`, rojo de la instantánea del contrato (`T04` L119), compilación sin `CI` | U-N13.7 L68, L198, L330 | hecho, 1398; hecho, 1405 (0.1.5: verde sin `NuGetAudit=false` y rojo del contrato, EJ-N13.10 §9) |
| G7-10 | EJ-N13.7 con la 0.1.4 (R-0012), sin el rodeo | T-N13.5.3; EJ-N13.7 §7 | hecho, 1405: con la 0.1.5 (D36), sin el rodeo y con `guion.sh servir`; la 1.2.0 no avisa «Listo» y vuelve a 1.1.0 como fallida (EJ-N13.7 §8; `Cohesion/V015.g7e.md`) |

## Mapas y GIS (`Complemento-Mapas-Y-GIS`) · barrido 1328, 2026-12-09 21:4x

| # | Qué pide corrida | Dónde (texto) | Estado y motivo |
| --- | --- | --- | --- |
| MAP-1 | EJ-N9.5: `tests/reglas-del-codigo.sql` (versión con `SET SESSION AUTHORIZATION`) después de los pasos 1 y 2 de `correr.sh`: los dos `CHECK` de T-N9.3.4 (`23514` para el caso del Plan, el incompleto aceptado, los datos y el alta intactos). Prioritario, 2 CPU, 4 GB, unos 2 min; si confirma, paso «3b» en `SALIDA.md` | U-N9.3 L1636 y L1932 | hecho, retrabajo del motor (turno 1494, 10/12): `23514` en los dos casos, incompleto y alta aceptados; paso 3b |
| MAP-2 | EJ-N9.6, F1, paso 3, lado Node: las copias, `npm test` y `cmp`, con `--network none` y `node` por digest, después del lado .NET | U-N9.4 L1084 | hecho, retrabajo del motor (turnos 1496 y 1497, 10/12): 6 de 7, `cmp` sin diferencias; apartado 5 |
| MAP-3 | Un técnico que cambia de rol dentro de la sesión sigue firmando con su cuenta (`session_user`) | U-N9.3 L518 | hecho, 1398 |
| MAP-4 | Las cuentas de las vías no pueden dar `ALTER TABLE` | U-N9.3 L1735 | hecho, 1398 |
| MAP-5 | El fondo propio con el orden TMS: qué se ve | U-N9.5 L223 | hecho, 1398: falla F3 de EJ-N9.8 (`orden-tms.sh`), turnos 1549 y 1553, rc 0; 12 de 12 teselas con 404, fondo gris (captura 5); U-N9.5 L146 |
| MAP-6 | Las teselas de OSM con red: el `Referer` y el caché del navegador | U-N9.4 L653 y L2330 | SIN VERIFICAR: pide salir a `tile.openstreetmap.org`, y la compuerta del fondo OSM (1150, decisión 1) corta toda salida. Decide la presidencia |
| MAP-7 | QGIS de escritorio con pantalla: nombres de menús y del diálogo de conexión, y qué hace «Pegar» con la altura | U-N9.2 L750 y L945; U-N9.3 L71, L317 y L1402; `00-Frontmatter.md`, `sdk_validado` | SIN VERIFICAR: pide un entorno gráfico. Lo corrido es PyQGIS sin pantalla |
| MAP-8 | EJ-N5.8: el `GRANT SELECT, INSERT, UPDATE ON "Tramos" TO tramos_aplicacion, tramos_qgis` de `db/esquema.sql` (L88) le da a la cuenta de la aplicación escritura sobre la tabla entera, también la geometría, y choca con T-N2.2.2 (la de la aplicación no escribe la geometría) y con el `42501` de EJ-N9.10 (U-N9.2, T-N9.2.5). Pide cambiar el permiso de EJ-N5.8 (por columna) y volver a correr EJ-N5.8 y las búsquedas de EJ-N9.1 | U-N9.1 L210 y L218; U-N9.3 L413 (cohesión 1163, Mapas 1.1 y X1: el texto dice ahora «por tabla» y remite a T-N2.2.2 y T-N9.3.2) | hecho, 1398: el permiso por columna está en EJ-N9.4 |

## Lo que deja la 1390 para la 1397 (presidencia, 10/12 02:1x)

La 1397 es un retrabajo de pruebas, con ventana de 05:45 a 07:30, después de la cohesión. Toma estas filas:

| Fila | Qué | Dónde | Estado |
| --- | --- | --- | --- |
| G6-6 | EJ-N12.26: `La_redaccion_que_inventa_un_numero…` depende del reloj. `Does.Not.Contain("340")` encontró «340» en la hora de la tarjeta. La prueba tiene que mirar sólo el texto de la redacción. Después se corre `sdk.sh` entero | `RG/…/EJ-N12.26-Consola-Panel/` (la prueba y `SALIDA.md`); U-N12.9 si copia la prueba | hecho, 1397: turno 1514, rc 0; la aserción mira `cut.Find("article").TextContent`, no el marcado; pasos 3 y 8, 18/18 |
| G6-5 | Con la corrida de `sdk.sh` de G6-6 se reemplaza la sección A de `SALIDA.md` (las citas «líneas 36 a 41» y «44 a 48» de U-N12.9) | La de arriba | hecho, 1397: sección A reemplazada con la corrida del turno 1514; las citas «36 a 41» y «44 a 48» quedan bien |
| G2-5 | EJ-N5.13 contra PdC-5 (`guias-pdc5`) pasa 13 de 19: las 6 de `LaCuentaDeConsultaTests` chocan con `RN99980110`, que ya está en el conjunto de ejemplo de ID-1 (EJ-N4.20). Se corrige en EJ-N5.13 y se corre sola y contra PdC-5 | `RG/…/EJ-N5.13-Casos-Bloques/`; el capítulo de la guía 2 si copia la prueba | hecho, 1397: `RN99980510`; sola 19 de 19 y contra PdC-5 19 de 19 (rc final 0) |

G6-2 sigue en BLOQUEO (`ollama` y `nginx` no están en las imágenes de la carta 039) y no entra en la 1397.

## Complemento-Entorno · cohesión 1163 (aplicador, 2026-12-10)

Filas APLICA de `COH/Critica.md` §3 (Entorno) que piden corrida. El texto queda como está y sigue SIN VERIFICAR en lo que toca.

| # | Qué pide corrida | Dónde (texto) | Estado y motivo |
| --- | --- | --- | --- |
| ENT-C1 | EJ-N6.6 con los datos del caso: `RN99990040` y `Pavimentada` en lugar de `'RN-0001-A', 'asfalto'` (VOC) | U-N6.2 T-N6.2.2, el párrafo de la tabla `tramo` y el guion de EJ-N6.6 | hecho, 1398: turnos 1555, 1557, 1559 y 1561, rc 0 (primer intento, 1523 a 1547, sin llegar por el disco; `paso.sh` espera 10 min); `SALIDA.md` §8 |
| ENT-C2 | EJ-N6.15: sacar `paths` de `pull_request` o sumar un trabajo de resumen sin filtro, y volver a correr verde y rojo | U-N6.6 T-N6.6.2, parte 2 y anexo (`ci.yml`) | hecho, 1398: `ci.yml` sin `paths` en `pull_request`; el comportamiento en GitHub, SIN VERIFICAR hasta la publicación (`ci.sh` no lee `ci.yml`) |

## Guía 8 (`08-SDD-En-Equipo`) · cohesión 1163 (aplicador, 2026-12-10)

Filas APLICA de `COH/Critica.md` §3 (G8) que piden corrida. El texto queda como está.

| # | Qué pide corrida | Dónde (texto) | Estado y motivo |
| --- | --- | --- | --- |
| G8-C1 | EJ-N14.6 (a): sumar a la fila de E1 de `reparto.md` la segunda persona que pide el Plan para un cambio de esquema (NE del lector: U-N14.5 L138; U-N14.6 «Con dos personas, la revisión es cruzada» y la fila E1 de la tabla de pasos) y volver a correr `comprobar.py` | U-N14.5, T-N14.5.1, «El archivo, entero» (copia de `reparto.md`) y su salida; U-N14.6 T-N14.6.3 | hecho, 1398: «Revisa: Bruno y Carla»; `comprobar.py` mira cada nombre; turno 1541, rc 0 (0 faltas, 3 avisos; mala 9; falla provocada 1); `SALIDA.md` §6 |

## Guía 1 (`01-Arquitectura-NET-Clean`) · cohesión 1163 (aplicador, 2026-12-10)

Filas APLICA de `COH/Critica.md` §3 (G1, fila «VOC/REP y t1-t12») que piden corrida. Siguen SIN VERIFICAR en el material; las líneas son las del capítulo después de la aplicación.

| # | Qué pide corrida | Dónde (texto) | Estado y motivo |
| --- | --- | --- | --- |
| G1-C1 | Unificar el campo del 422: `errors` (EJ-N4.10) frente a `Extensions["dato"]` (EJ-N4.11, EJ-N4.20); el dueño es T-N4.2.3 | U-N4.2 L856 (ya nombra las dos formas); U-N4.3 L1680 | queda, 1398: D21 |
| G1-C2 | Medir `@rendermode InteractiveServer` con la identidad: el reenvío de la cookie desde un evento | U-N4.2 L487; U-N3.3 L668 | hecho, 1400: medido en EJ-N3.9 §8 (U-N4.2 remite a esa medición). Antes, 1398: EJ-N4.10 no tiene identidad (ni Identity en la API ni cookie ni `ReenvioDeLaSesion` en el panel); medirlo pide cambiar su código. El evento interactivo con la identidad ya está medido en EJ-N3.9, `SALIDA.md` §8 (WebSocket: 200 con la cookie de la apertura; sin WebSocket: `HttpContext` null, 401) |
| G1-C3 | Cambiar el `ReconnectModal` de la plantilla en el cascarón por el aviso de EJ-N4.4, y correrlo | U-N4.9 L230 (declarado SIN VERIFICAR); U-N4.1, criterios de T-N4.1.1 | hecho, 1398: turnos 1540 (SDK, rc 0) y 1551 (navegador, rc 0, 30 OK); aviso en `Components/Layout/`, colores por tokens; bloque 9 de `SALIDA.md` |
| G1-C4 | El botón del cajón que se ve: el defecto de `panel.css` | U-N4.9 L1134 | hecho, 1398: `.topbar__menu { display: none; }` después de `.icon-btn` (L53); turno 1551: `botonDelCajon` none a 1280 y 992 px, flex a 991; capturas n4.19-8 y -9 |
| G1-C5 | Scalar abierto en un navegador | U-N3.2 L1644 | hecho, 1398: turno 1560 (reintento; el 1554 mandó el POST y no el GET), rc 0: sin token 401, con token 200 y `Authorization: Bearer <token>`; U-N3.2 L1411 y L1644 sin SIN VERIFICAR |
| G1-C6 | Las órdenes `cp` que deshacen las fallas (paso 7.7 incluido) | U-N3.3 L544 y la sección 7.7 | hecho, 1398: `SALIDA.md` §10 (`cp` / `sed` / `cp` del paso 6, rc 1 y 0; 7.7 deshecho con `kill` y arranque en `/tmp/claves`, 200); U-N3.3 cita las órdenes |
| G1-C7 | Las órdenes de los pasos 8 y 10 y cómo se deshace cada una de las cinco fallas | U-N4.3 L56 y las fallas de T-N4.3.1 a T-N4.3.5 | hecho, 1398: `SALIDA.md` pasos 16 a 19, las tres fallas de EJ-N4.20 y la del paso 15 provocadas y deshechas con `cp`; la categoría `Api` da 3 de 5 (el alta falla en la tanda y pasa sola). Las dos fallas de EJ-N4.11 (T-N4.3.1 y T-N4.3.3) quedan: su `SALIDA.md` no es de esta lista |
| G1-C8 | Alinear «Progresiva de inicio/fin» (`ProgresivaInicio`, `ProgresivaFin`) con «Progresiva de origen/destino» del marco | U-N4.4 L310-L313, L361 | hecho, 1398: `ProgresivaOrigenKm` y `ProgresivaDestinoKm`, «Progresiva de origen/destino (km)»; compila, 9 en verde, rótulos leídos en Chromium (`SALIDA.md` pasos 18 a 21); U-N4.4 igual a `RG/` |
| G1-C9 | El menú «⋮» de EJ-N4.20 con el teclado: Enter lo abre y Escape lo cierra (patrón *menu button* del W3C) | U-N4.4 L1952 (T-N4.4.6) | hecho, 1398: Chromium 151 (`SALIDA.md` de EJ-N4.20, paso 20): Enter lo abre, el foco se queda en «⋮», Escape no lo cierra; U-N4.4 lo dice |
| G1-C10 | El «6,61:1» del contraste, que no está en ninguna salida | U-N4.4 L956 | hecho, 1398: rc 0, «--ink-soft #B5C4BF sobre --primario-tint #1F3A48: 6.61:1» (tema oscuro; ya estaba en el paso 9 con punto decimal); `SALIDA.md` de EJ-N4.13, paso 20 |

## Temas nuevos de la 2.1.3 (T-N2.9.4 y T-N11.3.4) · corridas de la cohesión, 2026-12-10

| Fila | Qué | Dónde | Estado |
| --- | --- | --- | --- |
| T-N2.9.4 | EJ-N2.18, niveles de aislamiento: lectura no repetible con READ COMMITTED, no con REPEATABLE READ; 40001 con SERIALIZABLE; `BeginTransactionAsync(IsolationLevel)` | `RG/Ejemplos/01-Clean/EJ-N2.18-Niveles-De-Aislamiento/` | hecho, 1398 (corrida y `SALIDA.md`; sección `### T-N2.9.4` escrita en `U-N2.9.md`, con la línea de temas y la apertura) |
| T-N11.3.4 | EJ-N11.17, el prompt estructurado: el texto que llega al agente con sus argumentos, con uno de menos y con la invocación del modelo bloqueada | `RG/Ejemplos/04-Agentes/09-Prompt-Estructurado/` | hecho, 1398 (turno 1522: rc 0; falla provocada rc 1; invocación del modelo rc 2; `SALIDA.md`; sección `### T-N11.3.4` en `U-N11.3.md`, con la línea de temas y la apertura). Fila sumada por la revisión de costura |
