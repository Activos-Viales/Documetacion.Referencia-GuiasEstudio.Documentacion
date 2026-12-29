# PRE-22 · Ronda (2026-12-18 15:39-15:46)

Al empezar: rama construccion/2.2 · HEAD 2a2d099 · status: 5 M ajenos. Fuente: `U7` = Bitacoras/Guias/07-…; `EJ` = RG Ejemplos/07-Movil. Respaldo en scratchpad/pre22-respaldo/ronda/.

## RUA-5 texto
- **P0 compuerta, aplicado** (Compuerta.md VERDE, SALIDA §11): `U7/U-N13.7.md:L84-L94` con `FC_BASE_REF=v0.2.0` en las dos órdenes, la frase (origin/main avanza; hoy 0.3.0) y anclas §11.3, §11.1, §11.2 (§10.2 como la corrida previa). Además `EJ/EJ-N13.10-Compuerta/README.md:L19` mandaba a §10.3: ahora §11.3.
- **P1-2 aviso P12, aplicado:** `U7/U-N13.1.md:L308` frase quitada; `EJ/EJ-N13.1-Compilar/SALIDA.md:L943` dice que es el mismo de §10 y §9.
- **P1-3, aplicado:** `EJ/EJ-N13.1-Compilar/README.md:L6` y `EJ/EJ-N13.14-Envio-A-La-API/README.md:L37`. `EJ-N13.14/SALIDA.md:L491` no: es el registro de la tercera corrida, con su fecha.
- **P1-4 LG-07, aplicado según D82** en `U7/U-N13.1.md:L26` (Versiones, el primer párrafo después de la lámina), con enlace a #lamina, T-N13.4.2 y T-N13.6.5. No en el LEEME de la lámina: `armar.py` `leeme_que_es` descarta toda oración con `\b\d\.\d\b`, y la frase con 0.2.0/0.3.0 no llegaría a la guía. Temario y LG-07 sin tocar (D78).
- **P2-5, aplicado:** `U7/U-N13.6.md:L1071` y L1140 citan `IngresoApiDelReceptor.cs` en v0.2.0, L61 (leído con git show: «El mismo 401 para usuario o clave mal») y dicen que la corrida no lo probó.
- **P2-6, aplicado:** `U7/U-N13.1.md:L26`, `U7/U-N13.6.md:L21` y L357, `CHANGELOG.md:L14`: EJ-N13.14 «volvió a correr, sin cambio de versiones». El CHANGELOG suma una frase sobre FC_BASE_REF.
- **P2-7, aplicado:** `U7/U-N13.1.md:L299` y `U7/U-N13.5.md:L321`: aviso de `::` en desuso (EJ-N13.1 SALIDA §11.6). El bloque de órdenes queda igual que su SALIDA.
- **P3-8, aplicado de paso** (L26, «El commit y la etiqueta se abren así»). P3-9 a P3-12, sin aplicar.

## RUA-5 corridas
P2-1 y P2-2: resueltos en D82; no hay nada en el texto. P3: sin aplicar.

## Control
Líneas agregadas (17) con v1patrones/v2lista del armado: V1 [] y V2 {}.

## Para la presidencia
- Re-armar la guía 7 (Guias/ todavía tiene el texto viejo: L95, L377, L4746, L4815, L4958-L4964) y correr correr_todo.py.
- PRE-22/Ejemplos.md «Para el texto»: guía 1, `Anexo-Mapeos-EF-Core.md:L59`, pasos 22 y 28 → 22 y 29. No es de RUA-5, así que no lo apliqué.
- Sin limpieza pendiente: Compuerta.md dice turno 2332 terminado y volúmenes borrados.
