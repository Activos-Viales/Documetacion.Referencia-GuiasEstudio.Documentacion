# U-N4.5 · Revisión (fase 1214, cap. 37)

2026-12-09. Mesa de revisión (019 §2.4). Voces: V-NET (no escribió), V-EDL, V-NOV. Anclas: `U-N4.5.md:L<n>`.

**Verificado.** 12 bloques de código contra `RG/` (por script): 9 completos idénticos y 3 parciales, subconjuntos exactos. Las salidas citadas están en las `SALIDA.md`: pasos 5, 6, 7 y 10 a 12 de EJ-N4.12, y 3 y 4 de EJ-N4.8. Totales 145/65/210 y 19 nuevas, comprobados. `LE@1f02f40`: `Program.cs:L26` y `Routes.razor:L8`, sin cambios desde `946d023`. `DOC-UX` L103, L212 y L415 en `82b2fe1`. `PA:L207/L239/L255`, `PC:L178/L232` y HC-7 (criterio 3), literales. `VIS`: `LE/` y `LD/` públicos. Abrí hoy las citas de Learn: SSR estático, «Not authorized.», *bypassed* y `AuthorizeView`. No hay ninguna fuente privada nombrada ni ninguna salida predicha de peso: ningún P0.

## Hallazgos

1. **P1 · `SesionDePrueba` «no cambia» · L726.** En EJ-N4.12 cambia: `Cookie(…, params string[] roles)` y el ticket lleva los roles (`diff` contra EJ-N3.11). `VistaPorNivelTests` lo llama con tres argumentos, así que el lector que siga el texto no compila. **Dirección:** mostrar lo que cambia en `SesionDePrueba.cs`, con la forma de L464, y corregir la frase.
2. **P1 · secreto en `RG/` · L892; `RG/…/EJ-N4.12-Consulta-Sin-Permiso/carga.txt` y `consulta.txt`.** Son los archivos de cookies de `curl`: traen el valor de `.Tramos.Sesion` (710 y 731 caracteres) y no los ignora git. Chocan con «Ningún secreto en `RG/`» (despacho). **Dirección (presidencia):** borrarlos antes del commit y que `README.md` y `SALIDA.md` usen `/tmp/consulta.txt`. El texto del capítulo no cambia.
3. **P2 · `NotAuthorized` no se alcanza en este panel · L43, L55, L81, L181, L345, L369.** `App.razor:L20` es `<Routes />`, sin modo, y Learn (*render modes*, 2026-12-02) dice: «Routable pages use the same render mode as the Router component» y «If the app exhibits root-level interactivity… the preceding Blazor features work as expected». En EJ-N4.12 no hay ruteo interactivo: `NotAuthorized` e `IrAlIngreso` actúan sólo con `<Routes @rendermode=…>`. Además, «ruteo interactivo» nunca se define. **Dirección:** definirlo en su primer uso, decir que se activa en `Routes` y cambiar el SIN VERIFICAR de L55 por «en este panel no actúa por construcción», con la cita. La primera carga siempre la atiende el servidor.
4. **P2 · «una cuenta de cada nivel» · L25.** Los pasos 10.1 a 10.3 usan `consulta` y `carga`; el nivel 4 sólo aparece en las pruebas del paso 5. **Dirección:** «con el nivel 1 y el 2».
5. **P2 · «sin cuerpo» sin medir · L52, L312.** Para el caso sin sesión de EJ-N4.12, la prueba no mira el cuerpo y el paso 10.1 no lo pide. Sólo se midió para el nivel 1 (L799). **Dirección:** quitar «sin cuerpo» para el caso sin sesión o remitir al paso 3 de EJ-N4.8, que sí lo muestra (M5).
6. **P2 · código escrito a mano que falta (M4) · L854, L881-L883.** Se imprime lo de `El_menu_de_usuario_muestra_el_nivel` (en `NavegacionTests.cs`, que cambia), pero su código no aparece. `AltaDesdeElPanelTests.cs` va parcial y le faltan la API falsa y `EnviarAlta`, que producen las líneas 201, 422 y «a la API». **Dirección:** sumar la prueba del menú y el archivo completo, o una excepción a M4 decidida por la presidencia y anotada.
7. **P2 · «la misma política» sobredeclarada · L433, L945, L955, L983.** Los nombres y los roles vienen de `Contracts`, pero la política se arma dos veces (`Panel/Program.cs:L34-L35` y `WebAPI/Program.cs:L71-L72`). Si la API suma un requisito, la vista miente igual. **Dirección:** «el mismo nombre y los mismos roles; la regla se escribe en las dos aplicaciones», como límite declarado, o una sola extensión compartida, rotulada criterio de esta guía.
8. **P2 · el alta del bacheo existe · L10, L89, L454.** «Cuando se publique su endpoint»: `BacheosController` con POST ya está en EJ-N4.11 (U-N4.3), en una rama sin identidad. **Dirección:** «el alta del bacheo está en EJ-N4.11, sin niveles; su vista por nivel llega cuando las ramas se unan».
9. **P3 · salida editada como si fuera literal · L316-L329.** El bloque reordena las líneas y quita «Error Message:» y el *Expected* de la cuarta prueba. **Dirección:** rotularlo «extracto, reordenado», o copiarlo tal cual.
10. **P3 · `cp` y `cmp` · L930.** Están en los pasos 11 y 12; el 13 sólo compila. **Dirección:** «(pasos 11 y 12; el 13 compila)».
11. **P3 · V-NOV · L453, L909.** «(MAUI, `X`)»: `X` es la extensión opcional del marco y el novel no lo sabe. `__RequestVerificationToken` y `<token>` no se explican. **Dirección:** «la extensión opcional `X` (Marco §3, C2)» y una frase sobre el token antifalsificación, con remisión a U-N3.3.
12. **P3 · «ofrecer solicitud» · L445.** `DOC-UX:L212` pide «explicar quién autoriza y ofrecer solicitud». `SinPermiso` dice a quién pedir, pero no ofrece pedirlo. **Dirección:** declararlo como límite del ejemplo.

## G4 · lectura crítica (umbral PROPUESTA, PP-2: no aprueba ni rechaza)

Hay seis preguntas identificadoras. Cuatro llevan al concepto oculto sin nombrarlo: la de «sin permiso» (L59), «¿qué impide…?» (L435), la de lo que dice la pantalla (L441) y, con reservas, la de ingreso (L47). La de ingreso es la de `ART:L875` y contiene casi el término («página protegida» ≈ «ruta protegida»), pero no se cambia porque es de `ART`.
- **L65 · «¿adónde vuelve?»** «Al inicio» también la responde. Propuesta: «…sin que un enlace armado por otro la lleve fuera del panel».
- **L429 · «¿cómo refleja la pantalla…?»** Un modelo malo con `if (rol == "Carga")` la pasa. Propuesta: «…sin escribir otra lista de quién puede qué».
- **L59 y L441** identifican el mismo estado desde dos temas: conviene que L441 remita a L59 en lugar de redefinirlo.

**Qué modelo malo pasaría G4:** uno que confunde ocultar con proteger. Lo frena L435 con el paso 12.
