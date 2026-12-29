Fecha: 2026-12-09 · Quién: mesa de revisión de U-N1.1 (cap. 3, fase 1144) · Voces: revisor .NET que no escribió, V-EDL, V-NOV

# U-N1.1 · revisión

**Contraste.** `ARQ` en `19fa5b9` (está en origin/main): L116, L129-L131, L164, L168, L550, L2739 y L2782 dicen lo citado. `L01`, `L03`, `L04` y `L05` en `203ebd7`. Las siete páginas de Microsoft se reabrieron el 2026-12-09 y las citas son literales. `SALIDA.md` de EJ-N1.1 (corrida 2) y de EJ-N1.12 (pasos 2 y 4, 21 pruebas, `CS1729`): coinciden. Los extractos de EJ-N1.12 son los de `883da15`. `PC:L229` es literal y vale (carta 019 §5). La sección del piloto conserva su texto, salvo los ajustes declarados. **Ningún P0.**
**G1:** la apertura, las cabeceras, las siete partes, las siete filas de escenario y el mermaid están bien. Falla la casilla de la sección sin pregunta propia (H2). **G2:** EJ-N1.1 tiene `SALIDA.md`, pero le falta la revisión (H7). Ni hosts ni datos reales; las versiones van con fecha.
**G4** (lectura crítica, umbral PROPUESTA PP-2, sin veredicto): las tres preguntas de T-N1.1.2 discriminan con el término tapado. En T-N1.1.1, la 1 deja de discriminar ante .NET 11 (H1). T-N1.1.3 no tiene preguntas que probar (H2).

## Hallazgos

**H1 · P1 · Falta .NET 11, y el criterio del soporte no decide.** Ancla: `U-N1.1.md:L33-L37`, `L105`, `L113`.
La página citada (2026-12-09) da: «.NET 11 | November 10, 2026 | 11.0.1 | December 8, 2026 | STS | Active | November 14, 2028». Termina el mismo día que .NET 10, así que la pregunta («hasta cuándo recibe parches») no separa las dos versiones, y el novato que abra la página ve primero la 11.
Dirección: nombrar .NET 11 STS con su fila, decir que empata en la fecha y dar lo que desempata: la línea LTS; el Plan («migrar a la siguiente es mantenimiento», `PC:L229`); y que los ejemplos están capturados con 10.0.403. «Qué no es: la última» queda así demostrado con el caso real.

**H2 · P1 · T-N1.1.3 remite a una pregunta que no existe.** Ancla: `L326`, `L328`, `L334`, `L340`; `U-N1.0.md:L31`.
T-N1.0.1 manda «la de cada concepto» a T-N1.0.2, y T-N1.0.2 construye las de sus conceptos, pero no las de interfaz, `record` y constructor privado. El enlace lleva al lector a un inventario. El G4 de la sección queda sin objeto.
Dirección: que la presidencia decida dónde se construyen. Se recomienda hacerlo aquí, con el precedente de T-N1.0.2 («deja que el material la construya»), por ejemplo: «¿Cómo declara una parte del código lo que necesita que otro haga, sin saber quién lo hace?»; «¿Qué tipo hace que dos objetos con los mismos datos cuenten como iguales sin escribir la comparación?»; «¿Cómo se impide crear un objeto con `new` sin pasar por el método que comprueba sus reglas?».

**H3 · P1 · Nadie enseña `async` y `await`.** Ancla: `L383`; `U-N1.0.md:L42`, `L80`, `L111`; `N` y `DET`, T-N1.1.3.
U-N1.0 los manda a T-N1.1.3, y `N` y `DET` los ponen en T-N1.1.3. T-N1.1.3 los devuelve a T-N1.0.1. El código de U-N1.5 los usa.
Dirección: un bloque más en T-N1.1.3 (o la ampliación del párrafo de `Task`) sobre `AltaDeTramoHandler.cs:L22`, `L28` de EJ-N1.13 (`883da15`), con `ARQ:L2739` y una página de Microsoft con su fecha. Sin salidas nuevas.

**H4 · P2 · «Demuestra que la orden respeta el archivo»: con un solo SDK no lo demuestra.** Ancla: `L61`, `L88`; `SALIDA.md`, título del paso 1.2.
Sin `global.json`, la imagen da el mismo `10.0.403` (R2: un entorno sin el archivo pasa la prueba).
Dirección: decir «muestra qué SDK usa; con uno solo instalado, no distingue». Una corrida con un `global.json` que pida un SDK ausente probaría la regla y quitaría el SIN VERIFICAR de L88: **pendiente de corrida**, para la presidencia.

**H5 · P2 · El bloque de órdenes, corrido tal cual, no da el resultado esperado.** Ancla: `L208-L217`, `L219`.
Si el novato lo pega entero, compila la plantilla y lee «Hello, World!»: los dos archivos se escriben después del bloque. Además, el guion de `SALIDA.md` borra `Class1.cs`, y el texto no lo dice.
Dirección: partir el bloque (`dotnet new` ×3 → escribir `Tramo.cs` y `Program.cs` y borrar `Class1.cs` → `sln add`, `reference`, `build`, `run`). Es un ajuste mínimo y no reescribe el piloto.

**H6 · P2 · `PC:L229` es una sigla que el lector no puede resolver.** Ancla: `L37`, `L54`.
La parte 7 lista sólo las fuentes públicas, así que la sigla no se resuelve nunca. U-N1.0 cita la misma fila con otra forma: «(Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma»)».
Dirección: usar esa forma (`PRF`, «Consistente»).

**H7 · P3 · Falta la revisión de EJ-N1.1.** Ancla: `L92`, `L261`.
La carpeta está sin versionar (`git status`: `??`).
Dirección: la presidencia pone el commit después de su commit de `RG/`.

**H8 · P3 · Dos anclas inexactas.** Ancla: `L175`, `L188`.
El `.slnx` no se ve en el paso 1.3 de la corrida 2, sino en la corrida 1. MSB4006: la explicación es de `ARQ` §1.5, y el error sale en la restauración.
Dirección: «corrida 1, paso 1.3», y anclar en `ARQ` §1.5 con «en la restauración».

**H9 · P3 · El salto de `Viales.Dominio` a `Tramos.Domain` no se explica.** Ancla: `L361-L366`, `L459`.
Otro prefijo, otro idioma, y la carpeta `EJ-N1.12.Tramos.Domain` con el espacio `Tramos.Domain`.
Dirección: una línea que lo explique, sin cambiar el código.

**H10 · P3 · `VIS` no tiene el repo de `ART`, que el texto cita** (§5.1.2 y §7). Ancla: `L10`, `L57`, `L194`.
Lo medí el 2026-12-09 con `ls-remote` sobre `Activos-Viales/Documetacion.Referencia-GuiasEstudio.Documentacion`: responde, así que es **público**.
Dirección: que la presidencia sume la fila a `VIS`; no lo edité.

**H11 · P3 · El ejemplo compartido lo describe su dueño, no la primera sección** (`L19`, `L61`; `PL` §5.1). Dirección: que la presidencia lo ratifique para `PL` 0.5.

**H12 · P3 · Anexo de T-N1.1.1, optativo** (`L118-L140`). La página de `global.json` trae `errorMessage` (SDK 10), y dice que `allowPrerelease` vale `true` fuera de Visual Studio. Dirección: una fila, con cita y fecha, si sirve.
