# G7B-1 · Lectura de la fase 1180 (guía 7, parte 2)

Lector 1180, dom 20/12 10:02. `GE/`: repo de guías (construccion/2.4, 027f662, limpio); `UIC@`: `git show v0.5.3:` (48fd43b); `TEM`: temario de trabajo; `G7`: `GE/Guias/07-…/Aplicaciones-Moviles-UICascaron.md`; `TRZ`: trazado de la guía 7. RelevamientoVial no se leyó (D101).

## 1. Estado de las fuentes

**La versión y el catálogo.** v0.5.3 = 48fd43b. El catálogo (`UIC@Demo/src/UICascaron.Core/Contracts/Puente/CatalogoDeCapacidades.cs`) trae cuatro entradas: `device.info` 1.0.0 (L38), `network.status` 1.1.0 (L42), `auth.session` 2.1.0 (L58) y `camera.capture` 1.0.0 (L68-L70, permisos CAMERA y WRITE_EXTERNAL_STORAGE). El contrato es el puente 2.3.0 (`ContratoDelPuente.cs:L18`). Métodos (`TablaDeMetodos.cs`): `camera.capture` (L85), `camera.discard` (L91), `outbox.status` (L66), `outbox.sendNow` (L114), `acciones.ejecutar` (L120), `encuestas.enqueueRespuesta` (L61; desde 2.2 lleva `envio.fotos`) y `documents.put` (L45-L48, sólo `json`). El manifiesto declara cinco permisos (`Demo/src/UICascaron.Shell/Platforms/Android/AndroidManifest.xml:L16-L20`). §2.9 de `02-Cascaron-Puente-Y-Capacidades.md` (L253-L282): contrato, errores -32003/-32002/-32602/-32005, foto sin ubicación, regla de enviada, simulador con `?camara=1`.

**D101 frente a la etiqueta.** Coincide: cuatro capacidades, ninguna más. 0 coincidencias en v0.5.3 para `RECORD_AUDIO`, `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`, `VIBRATE` ni tus («tus» sólo como posesivo). `navigator.geolocation` está prohibido para el contenido (`02-Cascaron-Puente-Y-Capacidades.md:L104`) y lo prueba la compuerta (`04-Estrategia-De-Pruebas.md:L122`; `Demo/scripts/guion.sh:L677` lo provoca). Lo de la 0.6.0 (puente 2.4.0, aditivo) no está en la etiqueta: va como «llega con la 0.6.0, no corrido con esta guía».

**Los conocimientos.** Existen los tres en `UIC@Conocimientos/` (`README.md:L1-L16`):
- `Knowledge-MAUI.md`: 1.0, vigente, 14/12, «compatible con demo y plantilla 0.1.6» (L12). Sirven §1 (L40; en L51, «una capacidad nueva del teléfono es un cambio de tienda»), §2 (L57), §3 (L78), §4 (L113), §5 (L159), §6 (L192), §8 (L237-L240) y §9 (L249-L254): audio, GPS y archivos grandes «no están en el catálogo»; la cámara sí.
- `Knowledge-Blazor-WebAssembly.md`: 1.1, vigente, 15/12, 0.1.6. Sirven §1 (L40), §2 (L56), §3 (L79), §4 (L94-L100; en L98, «el puente es un solo método»), §5 (L114), §6 (L134), §8 (L312-L387, la prueba con el puente simulado) y §11 (L413).
- `Knowledge-App-Hibrida-OTA-Offline-First.md` (`KUIC`): §4 (L135) y §6 (L224). Ya citado 11 veces.

Se citan «en `v0.5.3`», con la nota de que su encabezado dice 0.1.6. Hoy `G7` no cita los dos nuevos.

## 2. Cada tema

Líneas actuales de `TEM`: U-N13.8 L1308, T-N13.4.4 L1329, T-N13.8.x L1342-L1345, metodología L1347. `IDEA` es privada: el caso se cita por `MR` §2 (`Marco-De-Referencia.md:L78`, E5) y por `GE/00-Temario/README.md:L491-L494`. `PERFIL` no se cita (trae el nombre).

| Tema | Qué enseña (`TEM`) | Fuentes | Ejemplo | SIN VERIFICAR / A CONSTRUIR |
| --- | --- | --- | --- | --- |
| T-N13.8.1 Un toque | Un toque, hallazgo clasificado con fecha y hora; tramo con botón; deshacer; lista del día; GPS que falla | `UIC@TablaDeMetodos.cs:L120-L123` (`acciones.ejecutar`, encolable); `Demo/src/UICascaron.Shell/Hosting/AccionesDeLaApp.cs:L8-L14`; `G7` T-N13.6.2 y T-N13.6.3; guía 1, U-N4.8 (`-4-Panel.md:L12751`, T-N4.8.3 L12962) | EJ-N13.12; EJ-N13.11 | **A CONSTRUIR:** la ubicación (sin capacidad): el hallazgo sale sin ella y se dice; del «GPS que falla» queda sólo «la capacidad no está» (`optional`) |
| T-N13.8.2 La alerta | Avisa a planeamiento «en cuanto se sube» | El sincronizador del outbox (`G7` T-N13.6.2); el receptor, EJ-N13.14 | EJ-N13.12 | Una marca del dato que atiende el servidor; sin notificación ni sonido (no hay capacidad) |
| T-N13.8.3 La API como servidor | Endpoint de la guía 1, autor de la identidad, clave de T-N13.6.3 | `GE/Ejemplos/07-Movil/EJ-N13.14-Envio-A-La-API/` (`Program.cs:L42-L65`); guía 1 `-3-API.md`: U-N3.1 L57, U-N3.3 L3085, U-N3.4 L5129, U-N3.6 L8034; `UIC@Demo/tools/UICascaron.Receptor/RecepcionDeFotos.cs:L15-L21` | EJ-N13.14 | Cierra `G7:L4325`: ingreso con cuenta (Api), autor del token. **EJ-N13.14 no tiene** `PUT /respuestas/{clave}/fotos/{id}` (`ClienteDelReceptor.cs:L22-L23`): con foto, `Rechazada` (§2.9). P2 |
| T-N13.8.4 Evidencias pesadas | Subida reanudable con tus; cliente en EJ-N4.18 | `ClienteDelReceptor.cs:L22-L23` y L65-L69 (un PUT con el JPEG entero, de a uno); `FotosRecibidas.cs:L24` (10 MB); `TablaDeMetodos.cs:L66` y L114; Lab-Documentos `19fa5b9`, `Guides/Media-File/Tus-Service/Demos/` (`scripts/probar.sh:L65-L67`, el corte a mitad de un trozo) | EJ-N4.18, que se usa | **Parcial:** el outbox reintenta JPEG enteros, sin tus. **A CONSTRUIR:** la cola reanudable en el contenedor y el video. La demo tus muestra el protocolo, no la app |
| T-N13.4.4 Cámara, audio y GPS | Qué capacidad nueva pide la captura | §2.9 (L253-L282); `CatalogoDeCapacidades.cs:L68-L70`; manifiesto L19-L20; `puente-simulado.js:L16-L27`; `Knowledge-MAUI.md:L249-L254` | EJ-N13.13 | **Corrido (0.5.3):** captura, descarte y envío (simulador; permiso en teléfono, D97). **0.6.0, no corrido:** recuperación y varias fotos. **A CONSTRUIR:** video 20 s y voz (sin `RECORD_AUDIO`), ubicación y GPS continuo (sin permisos; `navigator.geolocation` prohibido, L104), vibración y sonido (sin `VIBRATE`), geocercas y teselas sin señal (canal: zip y definición; `documents.put` sólo JSON). **Parcial:** sesión de 7 días (`auth.session` 2.1.0; la demo da 8 h) |

Lo que pide el caso (D101: varias fotos, video panorámico, notas de voz después) se nombra sin citar su origen.

## 3. Los ejemplos

| Id | Estado | Dónde | Qué corre (órdenes previstas del lector) |
| --- | --- | --- | --- |
| EJ-N13.11 | Ext, **existe** (plantilla v0.5.3) | sin carpeta: se cita la etiqueta | `dotnet new install UICascaron.Templates@0.5.3`; `dotnet new uicascaron-app -n guia-movil`; publicar en el contenedor. La corrida usa feed local (`Demo/scripts/paquetes.sh`, sin token, como EJ-N13.1 SALIDA L74-L84); GitHub Packages, SIN VERIFICAR |
| EJ-N13.12 | AC | `GE/Ejemplos/07-Movil/EJ-N13.12-Un-Toque/` (`README.md`, `src/`, `tests/`, `SALIDA.md`) | Pantalla Razor sobre EJ-N13.11: `hallazgos.alta` encolable, deshacer, lista del día, alerta. Navegador con `puente-simulado.js`, sin red y con red, recorrido Playwright como EJ-N13.3; luego `curl` del cuerpo registrado contra EJ-N13.14: 201, 200 «repetido», autor del token |
| EJ-N13.13 | AC, **parcial** | `GE/Ejemplos/07-Movil/EJ-N13.13-Ubicacion-Y-Foto/`, el nombre que fija `TRZ` | Foto con `?camara=1` y los cinco `?camaraFalla=`, `camera.capture` en `optional`. Ubicación A CONSTRUIR, sin simular |
| EJ-N13.14 | E, existe (10 de 10 con la 0.5.0, D97) | la carpeta publicada | `docker run … dotnet test` (README L42-L45) y el receptor contra EJ-N13.12; con P2 «sí», la ruta de fotos |
| EJ-N13.15 | **A CONSTRUIR** | ninguna | Nada; «el ejemplo integrador de UICascaron», sin enlace |
| EJ-N4.18 | E (`TEM:L1535`) | Lab-Documentos `19fa5b9`, `Guides/Media-File/Tus-Service/Demos/` | `scripts/probar.sh` en `dotnet/sdk:10.0.404` (L1-L3): corta un PATCH a mitad. Contraste con el outbox |

El salto contenido → contenedor real → API (`SincronizadorDelOutbox`) no corre en navegador ni contenedor: SIN VERIFICAR; `G7:L2072` y L5463 se reescriben (§5).

## 4. Las variantes B y C de U-N13.8

- **B** (guía 3): la historia con criterios, en [T-N7.3.3](../Guias/03-Desarrollo-Tradicional/Desarrollo-Tradicional.md#t-n7-3-3) (L1400) y [T-N7.3.4](…#t-n7-3-4) (L1589); el backlog y el incremento, en [U-N7.5](…#u-n7-5) (L2246), [T-N7.5.1](…#t-n7-5-1) (L2278) y [T-N7.5.3](…#t-n7-5-3) (L2629). El plan de pruebas es de la guía 2 (`Plantilla-Plan-De-Pruebas.md`). Los criterios ILUSTRATIVOS están en `TEM:L1347`.
- **C** (guía 5): la spec en [U-N8.2](../Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md#u-n8-2) (L1294; T-N8.2.2 en L1486); el plan y las tareas en [U-N8.3](…#u-n8-3) (L1837; T-N8.3.1 en L1872 y T-N8.3.2 en L2039); verificar en [U-N8.4](…#u-n8-4) (L2560), con converge en [T-N8.4.4](…#t-n8-4-4) (L2604; 2.1.3).
- **C-MAP:** [U-N9.5](../Guias/Complemento-Mapas-Y-GIS/Complemento-Mapas-Y-GIS.md#u-n9-5) (L5854), con T-N9.5.1 (L5883) y T-N9.5.2 (L6109). En U-N13.8 dice que el toque no usa mapa y que las teselas sin señal están A CONSTRUIR.

## 5. Las remisiones que pasan a enlace

34 líneas; no son de la parte 2: `Arquitectura-NET-Clean-1-Clean-Y-Arranque.md:L336`, `00-Temario/README.md:L478` y L494.
- **`G7`:** L1011 y L2475 (→ `#t-n13-4-4`; en L2475, «cuando el contenedor la ofrezca» sigue A CONSTRUIR); L2350 (la lista de temas de U-N13.4); L2570; L3688, L3971, L4047, L4325, L4462 (→ `#u-n13-8`). **Se reescriben** L2072 y L5463 (prometen «en el teléfono»): «U-N13.8; en el teléfono, SIN VERIFICAR». Más índice, `traces` y `related`.
- **La guía 1:** `-3-API.md` L138, L263, L1471 (→ U-N13.8) y L8120 (→ T-N13.8.3); `-4-Panel.md` L3750, L6204, L12964 y L12966 (→ T-N13.8.1), L9533 (→ T-N13.8.4) y L12756 (→ U-N13.8).
- **C-MAP:** L5860 y L6398 (→ U-N13.8) y L6064 (→ T-N13.8.1).
- **El mapa conceptual:** `Estoy-Aca-Que-Aplico.md` L82, L127, L173 y L176; `Rutas-De-Lectura.md:L275`. LC-00 sólo si nombra U-N13.8 sin enlace (no se revisó).
- **README:** L71 («U-N13.1 a U-N13.7»), L78 (la versión) y L149-L150, «Lo pendiente», que sale.
- **CHANGELOG:** una entrada nueva, la 0.4.0 si se mantiene D101 (L37 queda como historia).
- **LG-07** (2.2, L3) cubre U-N13.8 (L626); L337 y L649 («pregunta U-1/U-2») pasan a: foto existe, resto A CONSTRUIR, cola parcial. Sale 2.3.
- **Temario publicado:** se enlazan los ids de L459, L478 y L491-L494; las celdas no se tocan (P1).

## 6. El despacho

| Grupo | Qué corre o escribe | Puertos | Salida |
| --- | --- | --- | --- |
| Corridas: integración | EJ-N13.11; EJ-N13.12 (simulador); EJ-N13.14 (pruebas y receptor; con P2, fotos) | 18760 receptor; 18761 contenido; 18762-18779 reserva | SALIDA de EJ-N13.12; sección en EJ-N13.14 |
| Corridas: capacidades | EJ-N13.13; T-N13.8.4 (`probar.sh` de la demo tus) | 18780 contenido; 18781 tus (no `8090`); 18782-18799 reserva | SALIDA de EJ-N13.13; nota T-N13.8.4 |
| Aplicador A | U-N13.8 entero, en `07-…/U-N13.8.md` (bitácoras) | — | 24.000 + 1.500 (`TRZ` §3) |
| Aplicador B | T-N13.4.4; citas de conocimientos (U-N13.1 a U-N13.7) y siglas (`G7:L93`); §5; README, CHANGELOG, LG-07 | — | En `G7` y `GE/` |

Dónde van las citas de los conocimientos: T-N13.1.2 (`G7:L260`) → MAUI §1; T-N13.2.1 (L732) → MAUI §2; T-N13.2.2 (L920) → MAUI L51 y L240; T-N13.2.3 (L1073) → MAUI §4; T-N13.3.1 (L1443) → Blazor §1; T-N13.3.2 y T-N13.3.3 (L1586 y L1748) → MAUI §3; T-N13.3.4 (L1954) → Blazor §2 y §6; T-N13.3.5 (L2132) → Blazor §4 y §5; T-N13.4.1 (L2355) → Blazor L98; T-N13.7.1 (L4906) → MAUI §6; T-N13.7.3 (L5365) → Blazor §8.

La sigla de `TEM:L1349` está en V2: los aplicadores dicen «los conocimientos de UICascaron».

## 7. Para UICascaron

- Los dos conocimientos nuevos dicen «plantilla 0.1.6» en v0.5.3, y `Knowledge-MAUI.md:L253`, «puente 2.2.0» (el contrato es 2.3.0): que digan con qué versión se verificaron.
- Si la plantilla trae `Testing/puente-simulado.js`: SIN VERIFICAR hasta la corrida.

## 8. Preguntas para la presidencia

- **P1 (no frena).** ¿Se tocan las celdas L478 y L494 del temario publicado («pregunta U-1/U-2», ya respondidas)? Supuesto: no; temario en 2.2, la respuesta va en la guía.
- **P2 (frena sólo la ruta de fotos de la corrida de integración).** ¿EJ-N13.14 suma `PUT /respuestas/{clave}/fotos/{id}` (contrato de `RecepcionDeFotos.cs`: 415, 413, 422)? Supuesto: sí, con sección nueva en su SALIDA. Si no, U-N13.8 integra sin foto.
- **P3 (no frena).** `EJ-N13.13-Ubicacion-Y-Foto` (`TRZ`) se conserva con la ubicación A CONSTRUIR; el README lo explica.

No hay BLOQUEO: las corridas no necesitan teléfono, emulador ni claves.
