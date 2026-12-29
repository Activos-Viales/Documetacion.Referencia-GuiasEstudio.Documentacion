# U-N3.1 · Aplicación de EJ-N1.20 (fase 1215, ola 3, pieza 1)

2026-12-09. Aplicador (carta 019 §2.5; despacho 1215; carta 026 §3). Sólo Edit, sobre el bloque de EJ-N1.20 (T-N3.1.2, parte 4) y su línea en «Fuentes». Las dos citas nuevas las abrí hoy y coinciden literal (*Create web APIs*, actualizada 2026-12-02; *Routing*, actualizada 2026-12-03).

## Hallazgos

1. **Aplicado** en la tabla y la prosa: «toda acción de `TramosController`… un verbo que no existe sigue en 405». El comentario del código queda igual a `RG/` y lo precisa un párrafo tras el archivo. **Pendiente (presidencia):** corregir el comentario y el README en `RG/` y volver a correr el paso 2.
2. **Aplicado:** los cuatro `curl` del paso 6, copiados de `SALIDA.md` sin el `grep` de la fecha; la prosa dice qué da cada uno.
3. **Aplicado:** la columna se llama «Cambio» y el texto dice «salvo el 7, que quita la variable». **Pendiente de corrida:** `SALIDA.md`, paso 7, no trae la orden que quitó la variable; recién con ella se escribe en el texto.
4. **Aplicado** como comentario en los dos bloques y una frase en la prosa. Ninguna orden nueva. **Pendiente (si la presidencia quiere):** la orden de la espera en `SALIDA.md`.
5. **Aplicado:** `Application started` y `Hosting environment: Development` en el tramo, tomados del registro del paso 8.
6. **Aplicado:** el párrafo «Dos precisiones», con la cita de `[ApiController]` y la remisión a la parte 2. El comentario de `RG/` va como en el 1.
7. **Aplicado:** la cita de *Routing in ASP.NET Core* explica el paso 13; la fuente se suma a «Fuentes».
8. **Aplicado:** un párrafo con los tres ruidos, tomados de `SALIDA.md` («Lo que sirve a quien escribe» y el paso 1). Dice que no hay que actualizar `dotnet-ef` (10.0.12 fijo).
9. **Aplicado** (G4, PROPUESTA): el ejercicio pide *escribir* el `Program.cs`, como ART y U-N1.10, y comprobarlo con el `diff` del bloque y con la tabla. No se predice salida.
10. **Aplicado:** el párrafo queda en la cita del 7 y el contraste con `UseAuthentication()`; sale la repetición del paso 9.
11. **Aplicado:** «Ninguna falla… las otras cuatro… El paso 13 no es una falla»; «pedido por pedido» remite a la cita de la parte 2.
12. **No se aplica, fuera del bloque.** (a) La remisión `#u-n3-1` → `#t-n3-1-2` de U-N1.10 va a la fase de costuras (1234). (b) No hay nada que cambiar. (c) El README de `RG/` es de la presidencia.

## Caracteres (`wc -m`; de ancla a ancla)

Apertura 2.954; T-N3.1.1 12.029; **T-N3.1.2 45.477** (antes 42.178: +3.299, el 7,8 %); T-N3.1.3 19.705; T-N3.1.4 9.346; T-N3.1.5 25.203; total 114.714. Bloque de EJ-N1.20: 16.621 → 19.715. La revisión estimaba +1.200. La diferencia: los `curl` y los dos párrafos nuevos (M5 y línea 11). No se quitó nada, salvo la repetición del 10.

**Alarma (carta 026, línea 13):** T-N3.1.2 sigue por encima de 30.000 y se vuelve a señalar a la presidencia. Motivo: M4 y línea 11. Va a la errata 2.1.3 como tema propio de cierre. `grep -i "ola 3"` da 0.

Sin BLOQUEO.
