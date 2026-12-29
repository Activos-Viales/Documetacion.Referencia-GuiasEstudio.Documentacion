Método: aplicador del capítulo (carta 019 §2.5; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T12:xx-03:00
Quién: aplicación de U-N5.3 (fase 1149)

# U-N5.3 · Aplicación

**Largo (`wc -m`).** Antes: apertura 3.164, T-N5.3.1 37.677 (parte 4: 22.705). Después: apertura 3.134, T-N5.3.1 46.006 (parte 4: 29.822); archivo 49.140. Suma +22 % (026, 12): entra `AltaYConsultaTests.cs` entero (6.869; M4 y 026-1, el artefacto del tema), el `.csproj` entero (026-1), y salidas que M5 exige (alta 201/400/422, falla, 403); sale `ContratoDelTramoTests.cs` con su falla (remitidos a T-N3.1.5). **Alarma (026, 13): pasa de 30.000; se señala a la presidencia.**

**Hallazgos.** Código y salidas pegados con un script desde `RG/` (copia literal); la prosa, con Edit.
1. P1 · Aplicado. Paso 1 = EJ-N3.3: `AltaYConsultaTests.cs` entero, salida del paso 6 (201, `Falta_un_dato_400`, 422 de la ruta inexistente), falla del paso 7 con orden y salida. `ApiConBase` pasa a la ruta de EJ-N3.3 (`diff` 0 con EJ-N3.16).
2. P1 · Aplicado. EJ-N5.2 cita lo registrado: `api-tests.log` 13/13 (`3b53d14`) y `api-falsificacion-201.log` 1 de 11 (agregado en `88e5caa`, no en `3b53d14`); `946d023` sólo renombra (word-diff), con el total en su mensaje de commit.
3. P2 · Aplicado en parte. Límite declarado («El límite de esta falla») y citada la falla que sí prueba la frontera 400/422 (EJ-N3.3 paso 12, `b2428a1`: `[Required]` en el código → 400 en lugar de 422). **Pendiente de corrida:** una falla que ponga en rojo sólo `Falta_un_dato_400` (p. ej., la progresiva de destino sin `[Required]`), con su salida.
4. P2 · Aplicado. Contenedor en `EJ-N3.3-Endpoints-Tramo` y `cp … /tmp/Program.cs` antes del `sed` (la `SALIDA.md` sólo muestra el `diff` contra esa copia).
5. P2 · Aplicado. 403 pegado (EJ-N3.11 L259-L264) con su orden en la carpeta de EJ-N3.11; el filtro, entre comillas (la `SALIDA.md` lo muestra sin ellas).
6. P2 · Aplicado. `.csproj` entero (30 líneas, no 28) y explicado; quitado «lo demás es de la plantilla».
7. P2 · Aplicado. Cita textual de `PA:L239` en la marca, en la parte 2 y como argumento de la 3.ª pregunta.
8. P3 · Aplicado. Cita del generador de `Program`, verificada en la página (2026-11-03), en «Fuentes».
9. P3 · Aplicado, con la cita de NUnit verificada; lo que separa de Infrastructure es la base `_api`.
10. P3 · Aplicado: «E, guía 1» (TR §10, PL 5), «definición de terminado, punto 3», «Lab-E2E.WebBlazor, revisión `59399ba`». **Para la presidencia:** la guía 2 usa tres formas («E, guía 1», «AC de la guía 1, construido…», «AC con `SALIDA.md`, guía 1»); falta fijar una.
11. P3 · Aplicado: `[…]` en cada salida recortada; `PAN` con `82b2fe1` (2026-09-28) y fecha.
12. P3 · Aplicado: 3.ª pregunta de la parte 2 reformulada como propone G4 (lectura crítica, umbral PROPUESTA); «De qué va» en 3 frases; «acá» y los «:» seguidos salen con el párrafo reescrito.

**V-NOV.** `problem+json` remite a T-N3.1.3; lo demás, con 4, 6 y 10.

**Sin cómputo:** ningún contenedor ni turno.
