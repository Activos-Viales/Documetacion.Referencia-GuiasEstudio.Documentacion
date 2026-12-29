# U-N4.8 (cap. 41) · Revisión (fase 1215, pieza 4)

2026-12-09. Mesa de revisión (carta 019 §2.4; despacho 1215; carta 026 §3). Voces: revisor .NET/MAUI que no escribió, V-EDL, V-NOV.

**Contraste hecho.** `git show` en `1f02f40` (LE) y `19fa5b9` (LD): todas las líneas citadas coinciden, salvo H4. `git grep -E 'ObservableObject|BindingContext'` sobre `Demo/` en `19fa5b9`: 0 líneas, así que el resultado esperado de EJ-N4.16 es cierto. Abrí `MS-HOST`, `MS-MVVM` y `MS-OBS`: las ocho citas son literales. También `PC:L231`, `PM:L95-L97`, los ids de ART y las anclas del marco. `VIS`: LE y LD públicos. No hay fuentes privadas, hosts ni salidas predichas. **Ningún P0.** Largo: T-N4.8.2 17.228 (dentro de 11.000-26.000).

**G1:** pasa. Los alias siguen §11.2, hay siete filas y el mermaid está bien formado. **G2:** abierta por H3. **G4 (lectura crítica, PROPUESTA, PP-2):** las tres preguntas de la parte 2 discriminan y encadenan. La 1 casi se responde con el título («MVVM»), pero no contiene el término.

## Hallazgos

**H1 · P1 · L117 y L129: la lista no avisa con `PropertyChanged`.** `Visible` es una `ObservableCollection` de sólo lectura (`LocalidadesViewModel.cs` L20). `ApplyFilter` la vacía y la vuelve a llenar (L90-L91). La pista de la pregunta 1 manda al segundo concepto (`PropertyChanged`), y el novato va a responder mal. El par «bueno» de L129 refuerza el error. *Dirección:* sumar una o dos frases al segundo concepto: una colección avisa cada alta o baja con el evento `CollectionChanged` (`ObservableCollection<T>`), que es otro evento. Cita: «`ObservableCollection<T>` mutations (Add, Remove, Clear, etc.) … raises `CollectionChanged`» (`MS-BIND`, https://learn.microsoft.com/en-us/dotnet/maui/fundamentals/data-binding/?view=net-maui-10.0, consultada el 2026-12-09). Ajustar L129 y la pista.

**H2 · P2 · L12, «cuál de los otros dos modelos sí».** La fila «Run apps offline once downloaded» de `MS-HOST` marca *Supported* a los dos: WebAssembly y Hybrid. Además, ninguna parte del capítulo presenta la tabla que «Qué deja» promete. *Dirección:* «… por qué el panel no corre sin conexión y qué modelos sí (WebAssembly autónomo y Hybrid)», y sumar al «Qué es» la fila citada, en una frase.

**H3 · P2 · L88-L113: G2 queda abierta.** EJ-N4.15 y EJ-N4.16 son E\* sin `SALIDA.md` (PL §9, G2). El despacho ordena citarlos. Las órdenes de L104-L109 no salen de una `SALIDA.md` (regla 11), y EJ-N4.16 no trae ninguna orden. *Dirección:* **pendiente de corrida** para la presidencia. Hace falta una `SALIDA.md` de lectura para cada uno en `RG/Ejemplos/01-Clean/`, sólo con `git`: `clone`, `checkout`, `ls` y `grep -n` de las líneas de las tablas, y para EJ-N4.16 el `git grep` de arriba. No necesita el workload de MAUI. Después, el aplicador pega las órdenes de EJ-N4.16.

**H4 · P3 · L64 y L99, `AddCommand` en «L85».** En `1f02f40`, `Command="{Binding AddCommand}"` está en L84; L85 es `SemanticProperties.Description`. *Dirección:* L85 → L84 en los dos lugares.

**H5 · P3 · L64, la regla de nombre de `[RelayCommand]`, SIN VERIFICAR.** Ya se puede verificar: «The generator will use the method name and append "Command" at the end … for asynchronous methods, the "Async" suffix is also stripped» (`MS-RC`, https://learn.microsoft.com/en-us/dotnet/communitytoolkit/mvvm/generators/relaycommand, actualizada el 2024-01-10, consultada el 2026-12-09). *Dirección:* cambiar el SIN VERIFICAR por la regla y su cita, y sumar `MS-RC` a «Fuentes».

**H6 · P3 · L94, «para que el compilador revise los enlaces», sin ancla.** Es cierto: «At XAML compile time, any invalid binding expressions will be reported as build errors» (`MS-CB`, https://learn.microsoft.com/en-us/dotnet/maui/fundamentals/data-binding/compiled-bindings?view=net-maui-10.0, consultada el 2026-12-09). *Dirección:* poner el ancla y sumarla a «Fuentes».

**H7 · P3 · L121, pregunta 5, la pista desviada.** «¿Dónde queda lo capturado…?» es casi la pregunta de T-N13.6.2 (ART L1275), no la de T-N13.6.1 (L1274). Además no evalúa MVVM. *Dirección:* cambiarla por una pregunta del tema: «En EJ-N4.15, ¿de dónde salen los datos de la lista? *Pista:* fila E5 de la parte 3 y la fila «Datos» de la ficha del anexo».

**H8 · P3 · L111, L113, L133 y L161: la historia del ejemplo en el texto** (carta 026 §3.8). Son los commits `10ce735`, `946d023`, `e9dea2a` y `820541c`, «esta guía no las repitió», el antipatrón de las capturas y la casilla «lo que no se corrió se dice». *Dirección:* pasarlos a la nota. En el texto queda una cláusula: «las capturas de `evidencia/` son de una revisión anterior y no muestran este código». El M5 de L88 queda una sola vez.

**H9 · P3 · siglas (reglas 5 y 9).** `MS-MVVM` (L50) y `MS-OBS` (L58) aparecen sólo como sigla, y el nombre completo recién en «Fuentes». `MS-HOST` no se presenta en L6. C5 (L83) no se explica. *Dirección:* nombre completo y sigla la primera vez. C5 va «(estado de carga del dato; [contextos](#mr-contextos)<!-- etapa 6 -->)».

**H10 · P3 · L58, V-NOV: «método parcial» y «genera».** El lector de C# básico no conoce `partial` ni los generadores. *Dirección:* sumar una frase: con `partial`, una parte de la clase la escribe la biblioteca al compilar y otra la escribe uno. Esto se apoya en `MS-OBS` («annotated fields need to be in a partial class»). El término va al glosario.

**H11 · P3 · L173, la cabecera de T-N4.8.3.** PL §5.1 («De otra guía») pide id, estado y remisión. *Dirección:* «Ejemplos: EJ-N13.12 (AC, guía 7: ver [T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->)».

**H12 · P3 · L133, los antipatrones sin rótulo.** Son recomendación sin fuente (PL §7, «Opinión separada del hecho»). *Dirección:* «Antipatrones (criterio de esta guía).»

**Regla 12.** Aplicado todo, suma ~800 caracteres y H8 quita ~450: menos del 10 %.

## Para la presidencia

- La errata de EJ-N4.17 (cuenta de 97 A CONSTRUIR) todavía no figura en EXP2 (`grep`: sólo en el despacho).
- El clon local de LE está 18 commits atrás de `origin/main` (nota de ejecución).
