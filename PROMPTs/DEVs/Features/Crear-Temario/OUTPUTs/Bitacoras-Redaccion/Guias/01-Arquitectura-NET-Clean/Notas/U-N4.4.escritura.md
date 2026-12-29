Método: mesa de escritura del capítulo (carta 019 §2.3; despacho 1146), voces V-NET, V-WEB, V-UX, V-EDM, V-ACA, V-NOV
Fecha-hora: 2026-12-09 · Quién: escritura de U-N4.4 (cap. 36)

# U-N4.4 · Escritura

**Caracteres (`wc -m`):** apertura con ejemplo base 5.533; T-N4.4.1 24.655 (9.737 en código); .2 17.444 (5.015); .3 13.525 (1.636); .4 22.822 (9.873); .5 25.010 (10.568); .6 10.254; archivo 119.243. TR §3 estimaba 36.000: 3,3×, por el código completo (M4); no se recortó (carta 019 §5).

**Lo que `PL` no resolvió.**
1. Ejemplo base (§4) que usan cinco temas: va entero en la apertura; cada sección dice «EJ-N4.13 (AC, el ejemplo base)» y muestra sólo sus archivos.
2. EJ-N4.20 (de U-N4.3, otra fase) en la cabecera: «AC, A CONSTRUIR».
3. Pruebas bUnit: no se transcriben (guía 2, T-N5.5.2), como en U-N4.6; sí `AdmisionTests`, que es el criterio de admisión del tema.

**Lo que marcó V-NOV y cómo quedó.** «Acto divisible», «modal», «velo», `TaskCompletionSource`, «token», «BEM», «punto de quiebre», «relación de contraste», «host»: definidos en su primer uso, al glosario común. `CascadingValue`, `StateHasChanged`, `RunContinuationsAsynchronously`: explicados tras el código. CSS básico: «se da por sabido», deuda del temario. React sólo en T-N4.4.5, marcado «comparación de esta guía, sin fuente abierta»; sin Spring.

**Decisiones técnicas (se avisan).**
1. Contenido de las fuentes privadas del sistema de diseño: trasladado como «criterio de esta guía, tomado del sistema de diseño del panel», sin nombrarlas ni enlazarlas.
2. **Defecto del ejemplo:** `AltaDeTramo.razor` ofrece «Ripio» y «Tierra», fuera del catálogo v1 (`Pavimentada`, `NoPavimentada`; el diccionario da «Ripio» como inválido). Se transcribe como está, con aviso. **Pendiente de corrida:** cambiar las opciones y volver a correr el paso 5.
3. Captura: `step="0.1"` en el área contra la precisión 7,2 del diccionario; conviene `0.01` (pendiente de corrida, menor).
4. **Segunda hoja en la guía:** `componentes.css` (EJ-N4.13) y `tokens.css` (EJ-N4.19) definen los mismos tokens con valores distintos (`--danger` `#a3262f`/`#d63a4a`, `--radius` 13/20 px), y EJ-N4.19 escribe `z-index` sueltos. T-N4.4.3 lo usa de ejemplo de deuda y lo deja A CONSTRUIR: la presidencia elige cuál queda (corrida de los dos).
5. Foco, trampa de foco y Escape del `Dialog`: no implementados; A CONSTRUIR, a verificar con T-N4.7.4.
6. T-N4.4.6: el orden de la fila no tiene ejemplo (EJ-N4.20 no existe); queda criterio, SIN VERIFICAR, como pide TR §3.
7. Anclas de Lab-E2E en `1f02f40` con `git show`: `Localidades.razor.cs` se movió de L176 (núcleo) a L263, y el `@media` de `Componentes.css`, de L879 a L973.
8. `MS-RCL` sólo muestra la línea del `Router`; la otra sale de la falla 4.
9. La WCAG 1.4.3 y el «large-scale», abiertos el 2026-12-09; la fórmula, de la `SALIDA.md` de EJ-N4.7.

**Para la presidencia.** El ejecutor declaró una falta propia: leyó `docker image ls` en el host (carta 019 §2.2). La revisión de RG la fija el commit.
