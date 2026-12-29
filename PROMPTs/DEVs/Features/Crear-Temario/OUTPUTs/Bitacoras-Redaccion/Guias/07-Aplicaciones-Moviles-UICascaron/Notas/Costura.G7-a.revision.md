Método: revisor de costura (carta 039 §2.2; despacho 1328) · 2026-12-09 · grupo G7-a (U-N13.1 a U-N13.4) · sin cómputo

# Costura G7-a · revisión

**Veredicto: OBSERVADA** (un punto para la presidencia; lo demás, conforme).

**Remisiones de la lista:** ninguna para G7-a.

**Pendientes, contra la lista y la nota del ejecutor.** Cada uno quedó hecho o con su motivo:
- EJ-N13.1: rótulos de §6 cambiados por las órdenes de `dentro.sh` (L11-L52 cotejadas en el borrador de la 1155); `diff`/`sha1sum` y `RunAOTCompilation` en §7; vuelta de segundo plano en §8. Los extractos de U-N13.1 (L324-L337, L522-L526) y de U-N13.2 (2.1, 2.2, 2.4 punto 4) son iguales línea a línea a la `SALIDA.md`. El bloqueo de 5 min queda SIN VERIFICAR, con motivo.
- EJ-N13.3: §9 coincide con `gitgrep.txt` del borrador; U-N13.3 L95 y L566 la citan. El logcat del 403 sigue SIN VERIFICAR (L354), con motivo.
- U-N13.4 H4: la captura (vista), el `.mjs` y el `.png` son iguales a los del borrador, y la salida de §8 es igual a `h4/corrida.log`. H5 sigue SIN VERIFICAR, con motivo.

**Corregido por mí (forma).**
- U-N13.4, T-N13.4.2 parte 4, punto 3: se había borrado la frase falsa de L160, pero no se escribió la correcta, y `recorrido.mjs` L160 quedaba en Fuentes sin uso. Sumé una frase: el recorrido sólo comprueba que el bloque está (L160, leída en `e63fe48` y `v0.1.3`) y da OK en EJ-N13.3 §7. Además, «contenido de la plantilla» pasa a «contenido de la demo del framework», que es lo que muestra la captura.
- EJ-N13.1 `SALIDA.md` §6: decía «la orden, tal como está escrita». No es exacto: `dentro.sh` agrega `| head`, `| tee` y `|| {…}`. Ahora lo dice.
- EJ-N13.1 `SALIDA.md` §2: «no para instalarlo» chocaba con §8, que lo instala. Ahora: «y, instalado, abre sin contenido (§8)».

**Observación para la presidencia.**
- U-N13.4 H6 (T-N13.4.3, «Para practicar»): la corrida está pegada y coincide con `h6/corrida.log`, pero no tiene `SALIDA.md` en `RG/` («este tema no tiene ejemplo con id»). Eso choca con la carta 026, puntos 4 y 11: el tramo va con su puntero a `SALIDA.md`, y la orden sale de ella. Hay que decidir entre sumarla a `EJ-N13.10/SALIDA.md`, que es de G7-b, como propone el ejecutor, o dejarla así. No la toqué.

**Marcas de otra fase.** No hay «A CONSTRUIR (11xx)», «pendiente de corrida» ni avisos a la presidencia. U-N13.4 L568 es el marcador de T-N13.4.4, que es de la parte 2.

**`RG/` sin bitácora.** El `grep` de host, turno, fase, presidencia, rutas del borrador, R-0012 y `UICascaron.Documentacion` no da nada. `Bitacora.cs` es un archivo de la app.

**Para el barrido y la cohesión.**
- Faltan anclas que la parte 2 todavía no escribió: `#t-n13-4-4` aparece tres veces en U-N13.4 (L18, L143 y L238) y `#u-n13-8` una vez en U-N13.3 (L652). Ninguna lleva `<!-- etapa 6 -->`, que U-N13.2 L305 sí usa.
- Los punteros dicen a veces `RG/Ejemplos/…` y a veces `Ejemplos/…` (U-N13.1 L519; U-N13.2 L84, L208, L637), lo mismo que en las guías 1 y 2.
- Los cambios en `EJ-N13.10/SALIDA.md` son de G7-b.
