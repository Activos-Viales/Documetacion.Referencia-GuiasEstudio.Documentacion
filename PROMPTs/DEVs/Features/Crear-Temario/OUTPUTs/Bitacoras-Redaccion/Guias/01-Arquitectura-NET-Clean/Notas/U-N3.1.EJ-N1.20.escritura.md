# U-N3.1 · Escritura de EJ-N1.20 (fase 1215, ola 3, pieza 1)

2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1215; carta 026 §3). Nota aparte para no pisar `U-N3.1.escritura.md` de la 1146.

**Qué se editó en `U-N3.1.md`** (sólo Edit):
- T-N3.1.2, parte 4: el bloque «EJ-N1.20 (AC…)» reemplazado (16.622 caracteres): ficha, ejercicio previo, `Program.cs` comentado entero (copia literal de `RG/`), órdenes de los pasos 1 a 6 y 8, tabla de los pasos 7 a 13, tramo del paso 8, contraste con EJ-N1.22 y trampa.
- Cabecera de T-N3.1.2: la marca de la ola 3 pasa a «AC, construido». `grep -i "ola 3"` sobre `U-N3.1.md` da 0.
- Fuera del bloque, dos cambios de arrastre (avisados): (1) la pregunta guía de `AddScoped<AltaDeTramoHandler>` remitía a EJ-N1.22 como «respuesta medida», pero EJ-N1.22 no arranca en Development y esta API sí (paso 8); la pista ahora apunta a EJ-N1.20 y al párrafo que compara los dos. (2) Fuentes: suma la página de Microsoft Learn de controladores (cita literal abierta hoy: «By default, ASP.NET Core doesn't register controllers as services in the DI container») y la `SALIDA.md` de EJ-N1.20.

**Caracteres (`wc -m`, por sección):** apertura 2.976; T-N3.1.1 12.029; T-N3.1.2 42.178 (antes 25.487); T-N3.1.3 19.705; T-N3.1.4 9.346; T-N3.1.5 25.181; total 111.415.

**Alarma de largo (carta 026, línea 13): T-N3.1.2 pasa de 30.000; se señala a la presidencia.** Motivo: M4 y la línea 1 (el archivo comentado es lo que el ejemplo enseña: 7.081 entero) y la línea 11 (las órdenes de los contenedores, de los pasos 1 a 6 y de la falla del paso 8). No se recortó para llegar a un número. Propuesta para la errata 2.1.3, junto a las otras tres: si el temario se subdivide, EJ-N1.20 podría ir en un tema propio de cierre.

**Remisión de U-N1.10** (L10 y L1359: «se escribe al cerrar U-N3.1, con EJ-N1.20»): sigue siendo cierta; no se tocó.

**Lo que PL no resolvió:** si un ejemplo de otra unidad (EJ-N1.20 es de U-N1.10) que se escribe en este capítulo lleva preguntas guía propias. No se sumaron: el ejercicio previo al archivo («contestá vos…») cumple esa función dentro de la parte 4.

**V-NOV marcó:** (1) el `diff` con `<(…)`: se explica en una línea; (2) por qué el 400 también da 500: se dice con la salida de la prueba; (3) el contraste con EJ-N1.22, que parece contradecir U-N1.10: se explica con la página oficial y con EJ-N1.7 de T-N1.10.7.

**Decisiones técnicas avisadas:**
- La orden para guardar la copia (`cp … /tmp/Program.cs`) no está impresa en `SALIDA.md` (sólo se describe, L30); va en el texto como instrucción, junto a la orden inversa, que sí está.
- «El controlador se crea pedido por pedido» sale del registro del paso 8 (`ControllerFactoryProvider.CreateController` durante el pedido) y de la página oficial; no hay corrida con `AddControllersAsServices()`.

**Para la presidencia / cohesión:** las otras preguntas guía de T-N3.1.2 siguen sin pista (línea 10); es de la fase de costuras (1234), fuera del bloque.

Sin BLOQUEO.
