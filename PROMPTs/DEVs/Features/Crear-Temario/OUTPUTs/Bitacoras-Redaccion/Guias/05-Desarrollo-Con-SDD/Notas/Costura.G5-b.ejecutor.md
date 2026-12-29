Método: ejecutor de corridas (carta 039 §2.1; despacho 1328, grupo G5-b)
Fecha-hora: 2026-12-09T21:xx-03:00 · Capítulo: U-N8.4

# Costura G5-b · ejecutor

Lista: `Pendientes-Presidencia-G5.md`, «Para la 1328» (fila U-N8.4, la cadena y la decisión 1), y `U-N8.4.aplicacion.md` («Pendiente de corrida: ninguno»). **Sin contenedores ni turnos:** nada pedía cómputo. `docker ps --filter name=guias-` muestra sólo `guias-g6d-1328-n1225`, que es de G6-d y no se tocó.

| Pendiente | Estado | Qué se hizo |
| --- | --- | --- |
| EJ-N8.17 `SALIDA.md` §2: órdenes de copia (hallazgo 9) | hecho | Va el bloque de U-N8.4 L578-L585, igual byte a byte, y lo que se cambia a mano. Lo comprobé: réplica de `RG/` en el scratchpad (sin contenedores), `rc=0`, y `diff -r` contra `a/` difiere sólo en 4 líneas de `E2EBase.cs` (2 cambian, 2 se quitan: el `diff` del capítulo) y en `AltaDeUnTramoValidoTests.cs`. La `SALIDA` dice que se registraron después de la corrida. Réplica borrada. |
| EJ-N8.17 `SALIDA.md` §3.5: el `git stash` (hallazgo 5) | hecho | Una línea después del informe, sin turnos: la línea del `.slnx` faltó cerca de 1 min y el informe del agente no lo menciona (fuente: `Cadena-3.ejecucion.md` L30). |
| `README.md` L30-L31 y cabecera de `compose.e2e.yaml` L6-L7: `--logger` (hallazgo 4) | hecho | Sumado `--logger "console;verbosity=normal"`. Las órdenes del README son ahora iguales a las de U-N8.4 L484-L485. Sólo cambió un comentario del YAML. |
| EJ-N8.9 `SALIDA.md` §11, punto 2 (hallazgo 1) | hecho | «Converge no los ve» pasa a: comparar documentos es de analyze; converge no vuelve tarea un texto viejo ni lo corrige, aunque puede mencionarlo, como en la vuelta 3 (§8.4). Igual que U-N8.4 L74. |
| EJ-N8.8 `SALIDA.md:417` (hallazgo 2) | hecho | La expectativa queda como expectativa, y se suma que no pasó: ninguna vuelta de converge devolvió CO1 a CO4 como tarea. Comprobado en `tasks.md` de EJ-N8.9 (fase 7: sólo T081) y en `openapi.yaml` (el 403 sólo está en `POST /tramos`, L55; los tres `GET` no lo declaran). |
| La cadena: el README de EJ-N8.17 dice que la causa del 139 está SIN VERIFICAR | hecho | README L9. `SALIDA` §3.6 y §4 ya lo decían. |
| La cadena: la `SALIDA` declara que el contenedor de Spec Kit corrió como root | no hecho (no es de G5-b) | Es EJ-N8.5 (U-N8.1, G5-a). Para G5-a o la presidencia: en las `SALIDA.md` de `05-SDD`, `grep -i 'root\|apt\|chown'` no da la declaración. EJ-N8.5 L3 sólo nombra «git 2.47.3». No lo toqué. |
| Decisión 1: el capítulo dice la regla de 400 y 422 | no aplica a U-N8.4 | La regla es de clarify (U-N8.2, G5-a: L441 y L461). En U-N8.4, la única mención (L910, la consulta por código: 404, «no 400 ni 422») no la contradice. |

**Conflictos de carpeta.** EJ-N8.8 y EJ-N8.9 son ejemplos de U-N8.3 (G5-a), pero la fila de U-N8.4 los asigna a este grupo. Edité sólo la línea 417 de EJ-N8.8 y el punto 2 de §11 de EJ-N8.9, con Edit, y no toqué §2 ni §4, que son de G5-a.

**El capítulo no cambió:** ninguna corrección en `RG/` toca código que U-N8.4 copia. El README y la `SALIDA` §2 quedaron iguales al capítulo. En lo agregado a `RG/` no hay bitácora (`grep` de presidencia, 1328, turno y hosts: 0).

**SIN VERIFICAR, sin cambios:** la causa del 139, el render del mermaid (1165) y lo demás que ya estaba marcado. Ninguna corrida con modelo.
