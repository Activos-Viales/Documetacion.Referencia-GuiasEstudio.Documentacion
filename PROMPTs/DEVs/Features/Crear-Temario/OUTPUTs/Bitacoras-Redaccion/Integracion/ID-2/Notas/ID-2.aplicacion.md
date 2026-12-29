# ID-2 · Aplicación (1158, punto 6)

2026-12-09, sin cómputo: Edit, `grep`, `wc -m`, `test -e`. Ningún contenedor ni sonda. Sin commit.

## Hallazgos

1. **Etiquetas `id2c-i3`/`id2c-i5`:** presidencia (mover y borrar). No toqué git.
2. **Aplicado.** B, L3: «reúne sobre E1 los artefactos de la guía 3», sin «y la revisión»; el código es anterior (enlace a la comparación) y falta el PR (ancla a «todavía no muestra»).
3. **Aplicado en parte (texto).** Fila «Orden» de `Comparacion.md`, PdC-6 `SALIDA.md` §4 y README «Lo que no es»: la copia tapa las rutas, incluida la del repo de trabajo; los registros crudos, que no se publican, dieron 0; sin control positivo. **Presidencia:** la regla del marcador en `SALIDA-I3` §1 y en las 46 copias, y el control positivo de `leyo-a-b.sh` (**pendiente de corrida**).
4. **Aplicado (texto).** README de C: «Estado» y fila `id2c-i3` («Converged; no terminada según su constitución (D1 abierto, sin revisión)»; analyze «sin ronda de decisiones»). `SALIDA-I3` §3: fila analyze y viñeta «Estado», con las condiciones 4 y 6 verificadas en `constitution.md` y SK-7 L130. Cerrar D1 y revisar: **pendiente de corrida**.
5. **Aplicado.** `SALIDA-I3` §5: sin `$`; las órdenes, en prosa; el bloque dice «Resumen (no es la salida textual)», corrida del 9/12 entre 21:49 y 22:29 (turno de `ID-2C.002`, en la nota, no en `RG/`).
6. **Aplicado.** «En EJ-N8.9, de donde se copió `id2c-i2`, eran 118». README de C: la deducción es más débil por los 300 s de i3. `dotnet test` sobre `git archive id2c-i2`: **pendiente de corrida**.
7. **Aplicado.** «Orden»: sólo EJ-N4.20 (09:11) fue primero; historias y tareas (15:23) e integración (16:03 a 16:22, etiqueta 16:33) se solaparon con C (15:37 a 19:55).
8. **Aplicado.** L5: «salvo las de PdC-6, que se corrió para esta comparación».
9. **Rechazado acá:** copia declarada de EJ-N8.5; si va, en la 1163.
10. **Aplicado con cambio.** «turno 1490 cerrado» → «# al terminar · 22:49:13». No lo imprime ningún guion (`grep turno pruebas/`: 0); §5 lo declara como línea agregada, para no hacerla pasar por salida.
11. **Aplicado.** Siglas de la comparación: «Mutante» (neutra, sin el M12) y «∥»; en B, «ÉP-1» (agrupa HC-1 a HC-6, según EJ-N7.6).

## G4 (PROPUESTA; decidí aplicar)

- C: la viñeta de analyze ya no dice «converge no lo vuelve a mirar»; la pregunta queda abierta.
- Comparación: pista 2, «EJ-N8.9, sección 10», sin M12; pista 3, «los archivos de cada paso, de specify a plan», sin `contracts/`.
- B y PdC-6: sin cambio.

## Caracteres finales (`wc -m`)

`Comparacion.md` 18.310 · B `README.md` 11.401 · C `README.md` 11.677 · `SALIDA-I3.md` 11.513 · PdC-6 `README.md` 6.731 · PdC-6 `SALIDA.md` 66.414.

Controles: tablas con sus columnas; enlace a EJ-N7.6 (`test -e`); sin hosts, turnos ni siglas de la bitácora en lo editado.

## Para la presidencia

Hallazgos 1 y 3 (regla y control positivo), y las corridas de 4 y 6.
