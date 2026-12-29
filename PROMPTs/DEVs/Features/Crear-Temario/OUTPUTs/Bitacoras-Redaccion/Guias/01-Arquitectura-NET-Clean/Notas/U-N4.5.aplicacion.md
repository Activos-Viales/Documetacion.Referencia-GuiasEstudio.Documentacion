# U-N4.5 · Aplicación (fase 1214, cap. 37)

2026-12-09. Aplicador (019 §2.5). Sólo `U-N4.5.md`, con Edit; sin corridas.

**Caracteres finales (`wc -m`).** Apertura 6.388; T-N4.5.1 30.281; T-N4.5.2 47.206; total 83.875 (antes, 70.657). La suba es M4: dos archivos completos y la prueba del menú (019 §5).

## Hallazgos

1. **Aplicado.** `SesionDePrueba.cs` va completo (idéntico a `RG/`), con lo que cambia frente a EJ-N3.11; se corrigió la frase.
2. **Para la presidencia.** `carga.txt` y `consulta.txt` siguen en `RG/…/EJ-N4.12-Consulta-Sin-Permiso/`, sin seguimiento ni regla de ignorar: hay que borrarlos antes del commit. Si `README.md` y `SALIDA.md` pasan a `/tmp/consulta.txt`, los tres bloques de `curl` del capítulo (pasos 10.2, 11 y 12) se ajustan igual.
3. **Aplicado.** El «ruteo interactivo» se define en su primer uso: se activa con `<Routes @rendermode=…>`, y la primera carga la atiende el servidor. El SIN VERIFICAR pasa a «en este panel no actúa, por construcción» (`App.razor:L20`, `<Routes />`). Cité *Blazor render modes*, abierta hoy (act. 2026-12-02), con las dos frases literales. Ajustados L43, el mermaid, `Routes.razor` (texto; el comentario del código no, es de `RG/`), L345 y puntos clave.
4. **Aplicado.** «con el nivel 1 y el 2 (el nivel 4 se prueba en el paso 5)».
5. **Aplicado.** Sin «sin cuerpo» en el caso sin sesión; remití al «Content-Length: 0» de EJ-N4.8; en L312, el cuerpo vacío queda sólo para el nivel 1.
6. **Aplicado.** Sumé la prueba `El_menu_de_usuario_muestra_el_nivel` (lo que cambia en `NavegacionTests.cs`) y `AltaDesdeElPanelTests.cs` completo, idéntico a `RG/`.
7. **Aplicado, como límite declarado.** «El mismo nombre y los mismos roles; la regla se escribe en las dos aplicaciones», en apertura, resumen, respuesta, definición, criterios, puntos clave y lista. La extensión compartida queda como criterio de la guía, sin construir.
8. **Aplicado.** El alta del bacheo está en EJ-N4.11, sin niveles; la vista llega cuando se unan las ramas (apertura y las dos filas E2).
9. **Aplicado.** El bloque del paso 6 es ahora un extracto en el orden de la corrida, con «Error Message:», el *Expected* de la cuarta prueba y la línea sin sesión. Subsecuencia literal de `SALIDA.md` (por script).
10. **Aplicado.** «(pasos 11 y 12); el paso 13 compila».
11. **Aplicado.** `X` = «la captura MAUI de la extensión opcional `X`; Marco §3, C2». El token antifalsificación se explica antes de `AltaDesdeElPanelTests` y en el paso 11, con remisión a U-N3.3.
12. **Aplicado.** El estado cumple «explicar quién autoriza» pero no «ofrecer solicitud»: queda como límite del ejemplo.

## G4

- L65: apliqué la propuesta («…sin que un enlace armado por otro la lleve fuera del panel?»).
- L429: rechazada. Es la pregunta de `ART:L876` y no se cambia, como L47.
- L441: ahora remite a la segunda pregunta de T-N4.5.1.

**Pendiente de corrida:** nada. Siguen SIN VERIFICAR el digest de PostGIS y `NotAuthorized` con ruteo interactivo en un navegador. Sin BLOQUEO.
