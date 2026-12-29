Fecha: 2026-12-09 · Quién: mesa de escritura de U-N1.8 (cap. 13, fase 1144) · Voces: V-NET, V-EDM, V-ACA, V-NOV (`TR` §1)

# U-N1.8 · notas de escritura

**Caracteres** (`wc -m`, por bloque): apertura 1.752; criterio y glosario 1.117; tabla y párrafo de cruces 5.545; preguntas guía 556; calidad, antipatrones y puntos clave 1.413; fuentes 1.447. Total 11.830 contra 4.000 de `TR` §3: unas 3 veces. Se deja: seis filas de cinco columnas con anclas literales (carta 019 §5, «el largo»).

**Lo que `PL` 0.4 no resolvió.** No hay forma para una unidad «sin temas: tabla de reconocimiento» (`TR` §2), y `TR` §10 tampoco la da. Criterio tomado: apertura de `PL` §4 completa, con la línea «Marca PPS · Escenarios · Ejemplos: ninguno» bajo el título; «Temas: ninguno»; el cuerpo en bloques con rótulo en negrita (como las partes sin id de `PL` §2), sin `###` para no crear anclas de tema que no existen; sin las siete partes; preguntas guía, malo/bueno y puntos clave conservados; fuentes al final en «**Fuentes.**», sin `####`. Pedido a `PL` 0.5: fijar esta forma; vale igual para U-N3.7 (`TR` §2, cap. 33).

**Lo que marcó V-NOV.** (1) «Desplegar», «asincrónico», «consistencia eventual» y «contexto delimitado» aparecían sin definir: van en una frase cada uno antes de la tabla, y al glosario común. (2) «Broker», «saga» y «API Gateway» no entran: no hacen falta para reconocer. (3) Las citas en inglés quedan cortas y con la idea dicha antes en castellano.

**Decisiones técnicas (se avisan).**
- R1: tres búsquedas y tres páginas abiertas (Bogard 2018; Microsoft, *Microservices* y *Event-driven architecture style*). CQRS va por `ARQ` §4.8, que cita a Fowler 2011: no se reabrió. Monolito modular: sin fuente oficial abierta; va con la guía de microservicios de `LD` como criterio, no como medida.
- La guía de microservicios de `LD` se contradice: §6.4 dice un `.csproj` por módulo y §10.4 «separación por carpetas». Sólo se cita §6.4 L373 (el concepto) y §2.1 y §10.1 como criterio de esa guía.
- Las señales de Vertical Slice, CQRS, DDD estratégico y la distinción capa/módulo van como «criterio de esta guía»: ninguna fuente abierta las fija para el caso.
- Arquitectura por capas (`TAQ` §3.1) queda fuera: no está en el objetivo de `ART` §5.1.2 y es el «esquema conocido» de U-N1.9.
- Fuentes de `LD` por GitHub en `19fa5b9` (`VIS`: público; el clon está al día con origin/main).
- Sin ejemplos, sin `SALIDA.md`, sin cómputo: coincide con `U-N1.8.ejecucion.md`. Sin equivalencias con Spring ni React: no hacen falta.

**R5, banco de consultas.** «Jimmy Bogard vertical slice architecture»; «Azure Architecture Center microservices architecture style bounded context when to use»; «Azure Architecture Center event-driven architecture style».
