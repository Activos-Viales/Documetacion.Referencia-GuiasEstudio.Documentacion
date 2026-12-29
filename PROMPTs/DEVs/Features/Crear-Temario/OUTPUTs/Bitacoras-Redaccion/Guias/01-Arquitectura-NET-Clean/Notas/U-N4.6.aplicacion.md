Método: aplicador del capítulo (carta 019 §2.5; despacho 1146)
Fecha-hora: 2026-12-09 · Quién: aplicación de U-N4.6 (cap. 38)

# U-N4.6 · Aplicación

Antes de aplicar volví a abrir `MS-JS` (vista 10.0) y MDN *JavaScript modules* el 2026-12-09: las citas de los hallazgos 1, 2 y 6 son literales. `RG/` coincide con los hallazgos 4 y 5 (`App.razor:L11`, `Program.cs:L23`, `Home.razor:L10`).

| # | Decisión | Qué cambió |
| --- | --- | --- |
| 1 (P2) | Aplicado | «Qué es», pregunta y respuesta de la parte 2 y comentario del `.js`: las funciones no quedan en `window` y las usa quien importa el módulo. Cita de MDN (sumada a Fuentes) y «no es un control de acceso» (el `.js` da 200, `SALIDA.md` paso 3). La pregunta retoma la de `ART:L877` (lectura G4). |
| 2 (P2) | Aplicado | El motivo del `catch` es el registro, con la cita literal. «La página no se rompe» pasa a «la excepción no sale de `DisposeAsync`», también en la explicación de la prueba y en «Puntos clave». Sin el `catch`, en un circuito real: SIN VERIFICAR. El nombre de la prueba se queda. |
| 3 (P2) | Aplicado | Un estado por tramo, en la cabecera y en la parte 4: «E: la demo en `19fa5b9`, sin corrida; traslado al panel, con `SALIDA.md`». |
| 4 (P3) | Aplicado | Nombra `<ImportMap />` de `App.razor` y `app.MapStaticAssets()`, y define la huella con lo que se ve (`ultimo-tramo.zn5iyrx0gt.js`), sin decir para qué sirve. |
| 5 (P3) | Aplicado | La línea de `Home.razor`, transcripta entera. |
| 6 (P3) | Aplicado | Literales completos: «Dispose/DisposeAsync calls on any IJSObjectReference» y «Don't place a `<script>` tag for the script after the Blazor script because…». |
| 7 (P3) | Aplicado | Una frase sobre `firstRender` y `primeraVez`, y la definición de SignalR. |
| 8 (P3) | Aplicado, ajustado | «Escenarios: E3 (puente a N9, I6), E1 (ILUSTRATIVO), E4, E5 (guía 7)». Sumé E4, que la parte 3 da con aporte; E2 no agrega nada propio. |
| 9 (P3) | Pendiente de corrida | El texto ya marca `RN99990010` ILUSTRATIVO; para la presidencia: `RN99990020` en `UltimoTramoTests.cs:L38`, README corregido y nueva corrida. |
| 10 (P3) | Aplicado en parte | URL de Lab-Documentos y fecha en Fuentes. El hash de la carpeta del ejemplo lo pone la presidencia después del commit. |

**G4 (PROPUESTA).** Preguntas 2 y 3 sin cambios: la respuesta trae el término.

**Para la presidencia.**
- `RG/…/wwwroot/js/ultimo-tramo.js`, L1-L2: el capítulo ya trae el comentario corregido («lo importa la página UltimoTramo.razor.» y «las usa quien importa el módulo, con la referencia que devuelve el import.»). Hay que llevar el mismo texto a `RG/` para que coincida con el código (M4). La salida no cambia: el paso 3 sólo filtra `^export`.
- La errata de EJ-N4.18 (`ART:L1285`, `L1435`, `DET:L194` y `TR` §3, fila 38) va al expediente 0002, como la de EJ-N4.17.
- Pendientes de corrida: el hallazgo 9 y el navegador (SIN VERIFICAR).

**Caracteres finales (`wc -m`).** Apertura 2.185; T-N4.6.1 26.233; archivo 28.418 (antes 26.555).
