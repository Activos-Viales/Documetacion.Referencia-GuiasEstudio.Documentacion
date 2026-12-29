# U-N4.9 · escritura (fase 1146, cap. 28)

**Largo (`wc -m`, total / sin bloques de código):** apertura 6.737 / 6.181; T-N4.9.1 38.490 / 19.251; T-N4.9.2 24.016 / 13.698; T-N4.9.3 31.977 / 11.635. Capítulo: 101.220. El código va completo (M4): 14 archivos de EJ-N4.19, insertados tal cual desde `RG/` con un script, sin transcribir.

**Lo que `PL` no resolvió:**
- M4 con un ejemplo base de 15 archivos a mano. Van completos los que cada sección enseña. `Home`, `ListaDeZonas/Rutas/Bacheos`, `DatosDeEjemplo`, `Formato`, `Fuentes.cs` y el `.csproj` de pruebas quedan en `RG/`, nombrados («misma forma»). `panel.css` va entero una vez (T-N4.9.3); T-N4.9.2 copia sólo las reglas del cajón.
- Revisión de `RG/`: la carpeta no tiene commit. Dice «pendiente», como U-N4.6.

**V-NOV:** se perdía en layout, token, BEM, prerenderizado, ruta, punto de corte, miga, hoja, CDN, Bootstrap y ABM. Los definí en su primer uso (los ocho primeros, para el glosario). «Circuito» y bUnit remiten a T-N4.1.1 y T-N5.5.2. HTML y CSS básicos quedan «se da por sabido» (deuda del temario). Sin equivalencias con Spring ni React: no hacían falta.

**Decisiones técnicas que se avisan:**
1. **Tensión con el W3C (abierta).** *Fly-out Menus* («Keyboard Users»): «Submenus should not open when using the tab key». `ART` y EJ-N4.19 abren por foco. El texto conserva lo del temario («nunca sólo por hover»), cita al W3C y rotula como criterio de esta guía abrir por activación. Propongo a la presidencia sacar la apertura por foco de EJ-N4.19 y su prueba: **pendiente de corrida**.
2. El 992 px va como «criterio del material» y queda SIN VERIFICAR en el navegador. La regla está en `panel.css`, pero la fuente es privada y no se nombra.
3. `aria-current` sale de lo medido (SALIDA, paso 5). La página de Microsoft no lo menciona, y así lo dice el texto.
4. Que «Inicio» con prefijo marque todo es una explicación de SALIDA sin corrida: SIN VERIFICAR. Lo mismo vale para CS0426, que sale del README y no de la salida.
5. `prefers-color-scheme`: MDN aparece sólo en una búsqueda, sin página abierta. Cita SIN VERIFICAR (R3).
6. Marca partida en T-N4.9.1: esencial (barra) · sin fuente en el Plan (tema oscuro).
7. EJ-N4.19 va como ejemplo base de la apertura (PL §4). Las secciones lo nombran «ver la apertura».

**Fuentes web (R1, R3):** dos búsquedas y tres páginas abiertas. Microsoft Learn: *Blazor navigation* y *render modes*, vista 10.0, actualizadas el 2026-12-02. W3C WAI: *Fly-out Menus*, actualizada el 13/4/2026. Las citas son literales de esas páginas. R5: «Blazor NavLink NavLinkMatch Prefix default», «W3C WAI fly-out menus keyboard».

**G1 y G2 (propia):** siete partes en los tres temas; siete filas por escenario (juntadas por M8); preguntas sin el término; mermaid en la apertura y en .2 y .3. Ninguna fuente privada nombrada (grep: KB, hosts, fases, turnos = 0). Toda salida citada sale de `SALIDA.md`; lo que pide un navegador va SIN VERIFICAR.
