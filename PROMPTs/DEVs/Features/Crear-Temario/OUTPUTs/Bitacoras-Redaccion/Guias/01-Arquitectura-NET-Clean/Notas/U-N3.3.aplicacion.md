# U-N3.3 · Aplicación (fase 1214, cap. 29)

2026-12-09. Aplicador (019 §2.5). Citas nuevas releídas hoy en la página (R3).

**Caracteres (`wc -m`):** apertura 5.101; T-N3.3.1 37.908; T-N3.3.2 59.521; T-N3.3.3 32.947; total 135.477.

| H | Qué se hizo |
| --- | --- |
| 1 | Aplicado: T-N3.3.2 suma dónde quedan las claves por omisión (*default-settings*), y E4, el volumen de Docker. **Presidencia:** corregir en `RG/` el comentario de `Program.cs` de la API («Sin directorio, las claves son propias de este proceso…») y volver a copiar el bloque. |
| 2 | Aplicado: `Secure` en la parte 2 (el 7.4 no lo trae), en la fila E4 (cita de `CookieBuilder.SecurePolicy`) y en una fila de criterios y otra del anexo, SIN VERIFICAR con HTTPS. **Pendiente de corrida:** `SecurePolicy = Always` en la API, o que el panel ajuste la cookie. Lo heredan 3.11, 3.14, 3.15 y 4.12 |
| 3 | Aplicado: deja de ser «detalle»; queda como desvío del MUST, con su motivo (panel y pruebas leen el código, no el encabezado). **Presidencia:** decidir si EJ-N3.11 lo suma (pendiente de corrida) |
| 4 | Aplicado: K-I.1 pasa a ser una decisión de la guía con su ADR (U-N1.7) en la parte 2, en E7 y en los puntos clave; salen P-12 y «`ART` §4.6», «§5.1.4» y el `.nuspec`; en L24 va la URL de nuget.org 10.0.16 con su fecha. Igual en el «Qué deja» de la apertura |
| 5 | Aplicado: EJ-N3.7 pasa a «Ext pendiente» (PL 0.4 §5.1), y su descripción empieza por el SIN VERIFICAR. EJ-N3.8 pasa a «E» en T-N3.3.2 y en T-N3.3.3. **Presidencia:** U-N3.7 sigue con «E» para EJ-N3.7, y conviene igualarlo |
| 6 | Aplicado en la parte 2 (cita de MDN, *Set-Cookie*: navegación de nivel superior con método seguro; el `POST` queda afuera) y en el anexo. **Presidencia:** corregir en `RG/` el comentario de `SameSite` («no viaja en pedidos que otro sitio arma…») y volver a copiar el bloque |
| 7 | Aplicado: los 30 minutos de `ValidationInterval`, con cita de la página de Blazor; la asimetría (el panel usa `AddCookie`, sin Identity; se ve en `RG/`) y su efecto, SIN VERIFICAR. También en criterios |
| 8 | Aplicado: `TAUTH:L164`, comprobada en `19fa5b9` |
| 9 | Aplicado: una línea entre los dos extractos de EJ-N3.8 (el paso 2, la compilación, se omite) y la definición del token antifalsificación, con cita de *Prevent XSRF/CSRF*. Rechazada la equivalencia con Spring: optativa, no suma a lo medido |
| 10 | No se edita: `<rev>` y el digest de PostGIS quedan para la presidencia. La medida (7,2×; ahora 7,5×) es un dato para el recálculo y no lleva a recortar (019 §5) |
| G4 | Aplicada la propuesta: el «qué no es» de la 3.ª pregunta de T-N3.3.1 nombra al 401 como forma del desafío, y el de la 1.ª pregunta de T-N3.3.3 nombra a la base de datos |

**Fuentes nuevas en la parte 7 de T-N3.3.2:** *Data Protection key management and lifetime*, `CookieBuilder.SecurePolicy`, *Prevent XSRF/CSRF* y MDN *Set-Cookie*.

**R5:** «MDN Set-Cookie Secure» → `Secure`; «ASP.NET Core antiforgery synchronizer token» → *XSRF/CSRF*.
