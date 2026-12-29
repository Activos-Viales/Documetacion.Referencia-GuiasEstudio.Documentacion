Método: aplicador del capítulo (carta 019 §2.5; despacho 1148), fase 1148 · Fecha: 2026-12-09

# U-N6.4 · Aplicación

Aplicados 11 de 12 hallazgos (H10 y H11 con ajuste); ninguno rechazado del todo. Verificado antes de aplicar: `SALIDA.md` §1, pasos 4, 5 y 8; `correr.sh` (`esperar`); `TSD/compose.yaml:L12` en `LD@19fa5b9`; `Home.razor:L5` del Panel. Abiertas hoy: Microsoft *aspnet-port* («in some environments», literal) y Docker *Docker build cache* («If a layer changes, all other layers that come after it are also affected»).

- **H1 (P1): pendiente de corrida/decisión de la presidencia.** El texto ya dice SIN VERIFICAR para EJ-N6.9; G2 sigue abierta: traer `sdk:10.0.404` y `aspnet:10.0.15` con turno y correrlo, o declararlo lectura de archivos (como EJ-N6.8).
- **H2:** «las cinco capas de arriba» y la línea `WORKDIR /app` en el tramo.
- **H3:** pasos 6, 7 y 8 con la espera de `correr.sh`; el 8 con las órdenes de `SALIDA.md` (`curl -o … -w` y el `grep` de título y h1) y su salida de tres líneas.
- **H4:** «de la primera corrida: sólo `WORKDIR /src` salió del caché». Se quitó la frase de la segunda corrida (sin captura) y lo del `.cs` se apoya en la cita oficial de *Docker build cache* (sumada a Fuentes de T-N6.4.1). **Pendiente de corrida:** capturar una segunda construcción y una con un `.cs` tocado, si la presidencia quiere la prueba viva.
- **H5:** el prerrequisito U-N4.1 dice qué enseña y aclara que se empaqueta el Panel de EJ-N3.16 (sólo `Contracts`, página de plantilla). **Presidencia:** decidir si más adelante se empaqueta un panel de la cadena EJ-N4.x.
- **H6:** «en algunos entornos».
- **H7:** línea en «Dónde» de la apertura con la numeración de `SALIDA.md`; «Paso 0» → «Antes del paso 6», y su pista.
- **H8:** `…` marca el corte.
- **H9:** antipatrón anclado a EJ-N6.9 `compose.yaml:L12`, «el laboratorio avisa», con cita literal.
- **H10 (G4, PROPUESTA):** 3.ª de T-N6.4.1 reformulada hacia el límite («¿qué archivos … puede ver `COPY` … y cómo se deja afuera…?»); no se partió (serían cuatro definiciones). 3.ª de T-N6.4.2 hacia el alcance («¿hasta dónde llega la variable…?»), con su respuesta ajustada.
- **H11 (con ajuste):** pregunta E4 entre pares en T-N6.4.1, sin dar la respuesta en el enunciado (línea 10) y con «se comporta como la tuya» en vez de «es la tuya»: no se midió igualdad byte a byte.
- **H12:** Fuentes de T-N6.4.2 por sigla y sin segunda fecha. La revisión de EJ-N6.10 la pone la presidencia al hacer el commit (`RG@822ea31`, carpeta sin commit).

**Largo (026, líneas 12 y 13):** antes 47.408, después 48.730 (+1.322, +2,8 %). T-N6.4.1 queda en 27.072, sobre el P90 (26.000) y bajo 30.000: motivo M4 (dos Dockerfiles y dos listas enteros) más H3 y H11. Nada quitado fuera de los hallazgos.

## Caracteres finales (`wc -m`)

| Sección | Caracteres |
| --- | --- |
| Apertura U-N6.4 | 4.973 |
| T-N6.4.1 | 27.072 |
| T-N6.4.2 | 16.685 |
| Total | 48.730 |
