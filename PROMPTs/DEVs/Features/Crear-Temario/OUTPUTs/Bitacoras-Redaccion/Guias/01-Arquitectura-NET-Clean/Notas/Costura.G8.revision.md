Método: revisor de costura (carta 027 §2.2), fase 1234, G8 (U-N3.3, U-N3.4) · 2026-12-09 10:2x

# Costura G8 · revisión

**Veredicto: CONFORME.** Hay dos puntos que decide la presidencia (abajo). Sin contenedores `guias-g8*` (los encendidos son de G9, G10 y G11).

**Remisiones.** Sin ediciones. Las remisiones por id de U-N3.3 y U-N3.4 apuntan a algo que existe. «Por omisión» en U-N3.3 (1214, U-N3.4 P2) **no se aplicó**, por el motivo de G6. U-N3.3 lo usa como nombre de la `FallbackPolicy` en L14, L39, L100 y L559, y en L1017, que es código de EJ-N3.9 (`SeguridadDeCadaOperacion.cs`, que U-N3.4 L1206 cita en su diff). L39 remite a T-N3.2.2, que sigue diciendo «por omisión», y U-N3.4 L766 dice que U-N3.2 y U-N3.3 la llaman así. Si se cambia sólo U-N3.3, quedan falsas las dos remisiones. El cambio va a la cohesión, de una vez: U-N3.2 (13), U-N3.3 (las 5), U-N3.4 L766 y L1206, y en `RG/` EJ-N3.6 (código, README y `SALIDA.md`) y EJ-N3.9 (comentario y copias), con corrida.

| Pendiente | Estado |
| --- | --- |
| Reenvío desde el circuito (1214) | Hecho. `SALIDA.md` §8 trae la sonda y la salida de Chromium, y U-N3.3 L1370-L1383 la cita igual. En los seis paneles, ningún componente interactivo usa el cliente de la API. El único `@rendermode` es `Navegacion` (sin `HttpClient`). `AltaDeTramo` de EJ-N4.12 no lleva `@rendermode`. `ReenvioDeLaSesion` sólo está en los seis |
| `Secure` (H2) | Hecho. Está en `SALIDA.md` §9; `EndpointsDeSesion.cs` es igual en los seis (md5) |
| `WWW-Authenticate` (H3) | Medido. Si EJ-N3.11 lo suma, lo decide la presidencia (U-N3.3, aplicación H3) |
| Comentarios de `Program.cs` (H1, H6) | Hecho en los seis; copiados a U-N3.3 y U-N3.4 |
| Etiqueta de la prueba (U-N3.4) | `"(por defecto)"` en el código; U-N3.4 L883 lo explica |
| EJ-N1.22 en `.sln` y `README.md` | Hecho |

**Para la presidencia.**
1. **Ratificar la lectura del reenvío.** La 1214 dice «si no anda, se corrige la forma». Desde el circuito no anda (401 sin WebSocket; con WebSocket, la cookie vieja), pero la subcadena no llama a la API desde ahí. Por eso la forma quedó y se acotó su alcance en el comentario, en el texto y en el antipatrón. Si una guía posterior lo hace, hace falta otra forma.
2. **Carpetas.** En EJ-N3.15 cambiaron la migración `Trazabilidad` (`tramos_qgis` fuera de `Bacheos`, 10:02) y el README (10:07). No lo hizo G8. La migración es lo que el despacho le asigna a G9. Por la hora, la corrida de la subcadena (197 con base) es posterior; sólo el turno 1175 lo confirma.

**Marcas.** No quedan «pendiente de corrida», «ola 3» ni comentarios a la presidencia. Los comentarios HTML son `<!-- etapa 6 -->` (22 y 28) más uno en código (U-N3.3 L1606).

**Código** (script, contra `RG/` de las 10:2x): U-N3.3 tiene 13 bloques completos, todos iguales. U-N3.4 tiene 9 completos iguales y 6 diff con 9 archivos (lado viejo y lado nuevo en `RG/`). No coinciden sólo las plantillas del anexo y la orden de `migrations add`.

**Bitácora en `RG/`** (`grep` en los seis): nada.
