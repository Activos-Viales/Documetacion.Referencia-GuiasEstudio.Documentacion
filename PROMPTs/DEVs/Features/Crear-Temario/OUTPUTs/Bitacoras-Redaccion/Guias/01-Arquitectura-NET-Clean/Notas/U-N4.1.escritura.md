Método: mesa de escritura del capítulo (carta 019 §2.3; despacho 1146), voces V-NET, V-WEB, V-UX, V-EDM, V-ACA, V-NOV
Fecha-hora: 2026-12-09 · Quién: escritura de U-N4.1 (cap. 27)

# U-N4.1 · Escritura

**Caracteres (`wc -m`):** apertura 3.061; T-N4.1.1 37.839 (~11.700 en código y salidas); T-N4.1.2 12.572; archivo 53.472. TR §3 estimaba 12.000: 4,5×. Lo explican M4 (página, almacén y los tres archivos del aviso, completos), tres ejemplos con sus fallas y cuatro conceptos en la parte 2. No se recortó (carta 019 §5).

**Lo que `PL` no resolvió.**
1. Tres E\* que el ejecutor construyó sobre la cadena, con su origen público aparte: como en U-N4.6, campo «De dónde sale la forma» (Lab-E2E.WebBlazor `1f02f40`; líneas verificadas con `grep`) y «Datos».
2. La cabecera con tres ejemplos y estado por tramo: separados con «;», porque «·» separa los campos.
3. EJ-N4.1 cruza los dos temas: «Ejemplo base» en la apertura (§4) y «ver T-N4.1.1» en T-N4.1.2 (§5.1).
4. bUnit es de la guía 2: las pruebas no se transcriben; se da la salida y se remite a T-N5.5.2.

**Lo que marcó V-NOV y cómo quedó.**
- «Componente», «prerenderizado», «SignalR», `blazor.web.js`, «layout», «bUnit»: definidos en el primer uso; van al glosario común con «circuito», «modo de render» y «marca».
- «¿Por qué no anda el botón si no hay error?»: falla 1 con la cuenta de marcas y la cita de `MS-RM` del render estático.
- «¿Qué es `@key`?» y «`[EditorRequired]`»: una frase cada uno, SIN VERIFICAR (no se consultó la página).
- HTML básico: «se da por sabido», deuda del temario.
- Equivalencia: React, con dos citas de react.dev (props y handlers con `on`).

**Decisiones técnicas (se avisan).**
1. El contrato de reconexión (id, evento, estados, `Blazor.reconnect`, `rejected`) se ancla en `MS-SR` vista 10.0, abierta hoy. La corrida no lo halló en `blazor.web.js`; el texto lo dice. `Blazor.resumeCircuit()` sólo se ancla en la plantilla del SDK 10.0.403.
2. «Scoped = uno por circuito» (comentario de `Program.cs`, pedido por U-N1.3 L504): SIN VERIFICAR, sin corrida ni página abierta. Conviene sumar la página de inyección en Blazor en la revisión.
3. Los datos de EJ-N4.1 (`RN99990010`; 0020 de 12,5 a 30,25) no son el conjunto de `Caso-De-Estudio.md` §3.1: van ILUSTRATIVO. Corregirlos (`RN99990020` 0–12,5, `RN99990030` 12,5–20) pide cambiar la prueba de «Quitar» y correr de nuevo: pendiente de corrida, como el de U-N4.6.
4. Sin `K-I.1` ni otros ids de bitácora en el texto; el loopback se describe.
5. El aviso de EJ-N4.4 no usa V2; se remite a U-N4.9.
6. Investigación (R1): páginas abiertas: `MS-RM` y `MS-SR` (Learn, `updated_at` 2026-12-02, vista 10.0) y react.dev *Responding to Events*. R5: «Blazor reconnection UI components-reconnect-state-changed».

**Pendiente de corrida (presidencia):** con navegador, el clic con el circuito abierto (EJ-N4.1), la navegación (EJ-N4.2) y el aviso al detener y volver a arrancar el servidor (EJ-N4.4); los datos de EJ-N4.1 contra §3.1.
