Método: mesa de escritura (carta 019 §2.3; despacho 1148; carta 026 §3), fase 1148
Fecha-hora: 2026-12-09 · Quién: escritura de U-N6.4 (V-OPS, V-ACA, V-EDM, V-NOV)

# U-N6.4 · escritura

**Caracteres** (`wc -m`, por bloque): apertura 4.741 · T-N6.4.1 26.154 · T-N6.4.2 16.513 · total 47.408.
- **Alarma (026, línea 13):** T-N6.4.1 pasa el P90 (26.000) por 154. Motivo: M4 y línea 1 piden enteros los dos Dockerfiles y sus dos `Dockerfile.dockerignore` (≈5.300), más la comparación con EJ-N6.9. No llega a 30.000 y tiene 3 definiciones: no se señala.

**Lo que `PL` no resolvió:**
- EJ-N6.10 sirve a las dos secciones: se usó el «ejemplo base» de la apertura (`PL` §4) con los seis campos y el entorno completo una vez (026, línea 6). EJ-N6.9 va entero en T-N6.4.1 y T-N6.4.2 remite (`PL` §5.1).
- Revisión de las capturas: `EJ-N6.10/` está sin commit (repo en `822ea31`). La línea «Dónde» da ruta y fecha; la revisión la pone la presidencia cuando haga el commit.

**G2: BLOQUEO heredado.** EJ-N6.9 (E\*) no tiene `SALIDA.md`: pide `sdk:10.0.404` y `aspnet:10.0.15`, que el despacho no deja traer. El texto sólo cita sus archivos por línea, sin copiarlos, en `LD@19fa5b9`, y dice una vez «su construcción queda SIN VERIFICAR». La casilla de G2 «ningún E\* sin capturar» queda abierta para la presidencia.

**V-NOV marcó:**
- «contexto», «runtime», «BuildKit», «digest» y «`--entrypoint`»: se definen en su primer uso; «digest» remite a T-N6.3.4.
- «500 sin causa»: se explica que el ProblemDetails no dice la causa y que hay que mirar el registro.
- «`curl (56)`»: la espera a «Now listening» va en el paso 6 (sale de la primera corrida).

Al glosario común: Dockerfile, etapa (multi-stage), contexto de construcción, `.dockerignore`, runtime, variable de entorno, archivo de variables.

**Decisiones técnicas (se avisan):**
1. Anclas del Plan (`PA:L239`, `PC:L178`, `L236`) y de `ART` sólo dentro de `<!-- etapa 6 -->` (026, línea 9). El Plan se nombra «Plan de Trabajo de la PPS».
2. Fuentes públicas: `RG/`, Lab-Documentos (público según `VIS`) y tres páginas oficiales abiertas el 9/12 (multi-stage y build context de Docker, el puerto 8080 de Microsoft), con cita literal. `CONT` (temario de entrada) no se cita en la guía.
3. Se quitaron tres afirmaciones de memoria sin página abierta (`EXPOSE` «sólo documenta», `env_file:` de Compose, «no se cifran»). Quedan dichas con lo medido o remitidas a U-N6.5.
4. «La pareja SDK/runtime del mismo SDK» va como criterio de esta guía: no se midió que sea obligatoria.
5. La equivalencia con Spring y React va ILUSTRATIVA (no se corrió).
6. La API de EJ-N3.16 falla en el primer pedido y no al arrancar (medido). Se señala como criterio (validar al arrancar, EJ-N3.14). No se toca EJ-N3.16.
7. Las advertencias del panel (DataProtection y puerto HTTPS) se citan de `SALIDA.md` y no se tratan aquí. Pueden pesar en E4 y quedan para U-N6.5 o la guía 1.
8. La prueba de humo es de la guía 2: una línea en «Qué deja».
