# Revisión de LG-03 1.0 (carta 014, §3.2)

2026-12-08 · revisor de LG-03. Miré `LG-03-pantalla.png` entero, tres recortes de `LG-03.png` (`recortes/rev-*.png`), LC-00 2.1 y LG-05 1.0 en pantalla. Corrí `verificar_lg03.py`: **verde** en los 12 controles (112 formas, 89 renglones, 31 trazos, 53 de inventario).

**Lo que está bien.** Los 20 elementos del concepto (trazado §6) están, con su texto exacto. La pregunta que abre, en cartel verde, se entiende en menos de 30 segundos, y la columna pregunta → pastilla se lee como la columna B de LC-00: misma paleta, tipografía y pastillas. No hay nada privado: busqué hosts, servicios privados, `IA.Knowledge.Base` y rutas en el SVG, la definición y el `LEEME.md`, sin resultados. Lo que se toma de `ART` 2.1 está anclado: T-N7.7.2 (L1015, Encuentros a 16, 32, 51 y 60 h), U-N7.1 (L981, esenciales), U-N7.6 (L986, Planning, Sprint Backlog y Retrospective opcionales) y L1018 (la historia elegida baja a una spec).

No hay P0 ni P1.

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Dirección |
| --- | --- | --- | --- | --- |
| H1 | P2 | La placa de la Retrospective flota: queda a 80 px del lazo, sin tocarlo, y no se lee como su rótulo (elemento 17 = «lazo… : Retrospective»). | `rev-lazo-sdd-retro.png`; `RETRO.rect` x1 = 3700 (def L1096-1104) contra el lazo en x 3780 (L1729) | Que el lazo pase por la placa: x1 = 3780 con el borde derecho sobre el trazo, o un conector a trazos corto de la placa al lazo. Mantener la condición de no cruzar texto |
| H2 | P2 | La leyenda dice «flecha = la respuesta lleva a la pregunta siguiente» y muestra una flecha horizontal. Las 15 flechas horizontales van de la pregunta a su artefacto. Lo que lleva a la siguiente es el eje vertical entre pastillas | `LEY-3`, def L1276; `rev-leyenda-simbolos.png` | Dos renglones, como LC-00 («La respuesta deja el artefacto que lleva a la pregunta siguiente»): «flecha → = la pregunta deja su artefacto» y «eje ↓ = el artefacto lleva a la pregunta siguiente» |
| H3 | P2 | Banda de disciplinas: (a) Negocio, Producto y Proyectos son placas negras redondeadas, iguales a las pastillas, que la leyenda define como «el artefacto»; (b) Software va en blanco con Sistemas y Procesos, y se lee opcional, pero `ART` U-N7.1 sólo hace opcionales a Sistemas y Procesos (el propio LEEME, D2, lo reconoce); (c) apiladas junto al recorrido parecen un orden, y T-N7.1.1 dice «no son un orden de trabajo» | `DISC-1` a `DISC-6`, def L1143-1195; pantalla, banda superior derecha | Una forma propia de disciplina, distinta de la pastilla (fondo gris, borde fino o pestaña), igual para las seis. Lo esencial se marca con una llave o una barra «esenciales» que abarque las tres primeras, y las otras tres quedan neutras, sin el blanco de lo opcional. Si se quiere, en fila de 3 × 2 para que no parezca una secuencia |
| H4 | P2 | El riel tiene cuatro rombos sin rótulo y sin marca de 0 h. Sólo se puede leer qué rombo es cuál contando, y la mitad de la caja queda vacía. Las horas son condicionales (trazado §9.2), y la lámina no lo dice | `rev-riel.png`; `HITOS`, def L1432-1440 | Debajo de cada rombo, «16 h», «32 h», «51 h», «60 h» (T5), y un tic «0 h» al comienzo. Lo condicional no va a la lámina (tope de 20 elementos): queda en el LEEME, D3 |
| H5 | P2 | Las hermanas no coinciden en el punto de bajada. LG-03 baja a SDD desde el paso 11 (concepto, elemento 20), y LG-05 1.0 dibuja la bajada desde la pastilla 9, «Período (Sprint)» | LG-05-pantalla, flecha vertical desde la pastilla 9; LG-03, `BAJADA` de P11-A (def L1741-1743) | LG-03 no cambia, porque sigue su concepto. El aplicador lo anota en el LEEME (D10) como cruce abierto con LG-05, para su aplicador o para la coordinación de trazados |
| H6 | P3 | Las etapas no se dibujan (D1). El concepto pide «Disciplinas y etapas, en banda lateral», pero no les da texto | LEEME, D1; trazado §6, «Qué se ve primero» | Bien rechazado por la regla 3. Que quede como pregunta explícita para quien pidió en la presentación del borrador, no como decisión cerrada |
| H7 | P3 | El control de lo privado da verde en silencio si no está cargada `LG03_PRIVADOS`. Un modelo malo lo pasa (R2): sin la variable sólo se buscan IP, rutas y URL | Medido: con `LG03_PRIVADOS=Planning` sale **ROJO (1)**; sin la variable sale **verde**. `verificar_lg03.py` L82 | Si la variable está vacía, que salga «privado: SIN LISTA» y no verde (o que el verde lo diga) |
| H8 | P3 | El verificador no mide el texto dentro de los círculos numerados. El desborde de 10 a 15 se vio sólo en el PNG (D8) | LEEME, D8 | Un control que compare el ancho estimado de la cifra con el diámetro del círculo menos el margen. Probarlo con una falla sembrada (un círculo de 56 px) |
| H9 | P3 | Sobra espacio: la leyenda termina a mitad de Z3 (unos 700 px vacíos en la impresión), y el riel usa la mitad de su caja | Pantalla, Z3 bajo «Siglas» | Opcional: subir la leyenda a T3 o bajar Z2 y Z3 para equilibrar. No es un problema de lectura |

## Para el aplicador

- Primero H1 a H4: tocan sólo `LG-03.def.json` y, en H3 y H4, el dibujo de `disc`, `disc2` y `riel` en `lg03.py`.
- H5 y H6 son anotaciones en el `LEEME.md`.
- H7 y H8 van al verificador, con su prueba aislada.
- Después de aplicar, hay que volver a mirar en el PNG el lazo, la banda y el riel. El verificador no ve ninguno de los tres hallazgos visuales.
