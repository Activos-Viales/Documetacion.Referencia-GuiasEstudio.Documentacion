Método: mesa de revisión (carta 019 §2.4; despacho 1149; carta 026 §3) · voces: revisor de pruebas .NET que no escribió, V-EDL, V-NOV
Fecha-hora: 2026-12-09T11:5x-03:00
Quién: revisión de U-N5.1 (fase 1149)

# U-N5.1 · Revisión

**Contrastado** (`U` = `U-N5.1.md`): `SALIDA.md` de EJ-N1.13 y EJ-N1.17 con su código en `tests/`; `PAN` en `LD@19fa5b9` (las 21 líneas citadas, coinciden); `Mapa-Del-Conjunto.md:L94`; `LE@59399ba` (EJ-N5.1); CDE §3.2, §4.3, §4.4 y §6; MR §2 y §3; `PC:L230`, `L237`, `L326`, `PA:L239`; `ART:L908`, `L919-L921`, `L941`; `VIS`; Profile. Las cinco páginas web se abrieron hoy (curl) y las 20 citas literales están, salvo los rótulos de Dodds, que salen de un tuit incrustado. **G1 y G2:** sin P0. No se nombra fuente privada ni host; ninguna salida predicha (todas salen de `SALIDA.md`); los enlaces a otras guías llevan `<!-- etapa 6 -->` y las anclas `cde-*` y `mr-*` existen.

## Hallazgos

1. **P1 · `U:L250-L254` (T-N5.1.2, parte 4).** La orden es `dotnet test … --no-build` sin el `dotnet build` del paso 1 (`SALIDA` EJ-N1.13, L42-L72). No hay `bin/` versionado, y después de T-N5.1.1 sólo quedó compilado Application.Tests, con el handler roto. Así no se reproduce lo que muestra el texto. **Dirección:** anteponer `dotnet build EJ-N1.13-Alta-De-Tramo.slnx`, como U-N1.5:L155-L156. En T-N5.1.1 (`U:L114-L115`), después de reponer el handler, sumar el paso 4 (`dotnet test EJ-N1.13-Alta-De-Tramo.slnx`, 32 en verde) con su tramo de salida.
2. **P2 · `U:L593` (ejercicio de cierre, pista de la 4).** Remite a «la última fila de la tabla de la parte 2», que es «Superficie de la pantalla». La fecha y el autor están en «Infraestructura y base» (`U:L469`). La pista lleva a una respuesta equivocada. **Dirección:** «la fila Infraestructura y base, y la de la API para la identidad».
3. **P2 · `U:L573` (tabla de la actividad).** Dice «Las del destino, la ruta y el código: unitarias con dobles». Eso contradice la tabla de `U:L466` (progresivas → dominio, unitaria pura) y `U:L608`: en EJ-N1.13 el destino tiene su unitaria pura (`TramoTests.cs:L28`). **Dirección:** el destino, unitaria pura del dominio; la ruta y el código, con dobles del caso de uso; el código, además, contra la base.
4. **P2 · `U:L513-L536` (reproducción de EJ-N1.17).** Sólo trae los pasos 5 y 6, que no usan la base. El contraste del tema («con la base, las ocho en verde», `U:L511`) queda sin orden (carta 026, línea 11). **Dirección:** sumar el paso 9 (`SALIDA` EJ-N1.17 L626-L637, `Passed: 8`), con una línea sobre esperar a que la base esté lista (L99: «base lista a los 150 s»).
5. **P2 · V-NOV · `U:L6`, `L71-L75`, `L243`, `L378`, `L419`.** No se explican «el compromiso», «los Bloques 1 y 2» ni «la cuenta de cada vía». C2 a C5 aparecen sin glosa (carta 026, línea 9). **Dirección:** una línea en la apertura con la remisión a [MR §3](#mr-contextos). El compromiso es I2 a I5; los Bloques 1 y 2, I6 e I7 (MR:L95, L157-L163). Las vías son la API y QGIS.
6. **P3 · `U:L509`, `L554` («las mismas siete reglas»).** En EJ-N1.17 tres se comportan distinto (`SALIDA` L618-L621): la que falla porque la regla está en la página, el redondeo sin aviso y el rango que rechaza la base. **Dirección:** decir «las mismas siete situaciones», y usar la del rango como el ejemplo de una regla que vive en la base, que es lo que enseña el tema.
7. **P3 · `U:L583` (pista de la pregunta 3).** Remite a los nombres de las pruebas en T-N5.1.3, pero `U:L392-L393` sólo da las clases. **Dirección:** remitir a `tests/…/TramoTests.cs` y `AltaDeTramoHandlerTests.cs` en `RG/`.
8. **P3 · `U:L28`.** Pide U-N1.4, que la apertura (`U:L12-L15`) no lista; `ART:L908` sólo pide U-N1.2. **Dirección:** sumarla «sólo para T-N5.1.1» o quitarla.
9. **P3 · `U:L83`, `L511` (Dónde).** Falta la revisión del repo de guías y la marca ILUSTRATIVO de los datos del caso. La guía 1 pone las dos (U-N1.5:L85). **Dirección:** el mismo `<!-- etapa 6: sumar la revisión publicada… -->` y una línea ILUSTRATIVO.
10. **P3 · Anclas que faltan · `U:L354`, `L419`.** «El compilador ya rechaza en la guía 1 … con un error `CS`» no remite a ningún tema: está en T-N1.2.1 (U-N1.2:L171, `CS0234`). «Una suite que tarda minutos» no tiene fuente. **Dirección:** enlazar [T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->. Anclar el cono invertido a Fowler, sin la cifra: «ice-cream cone … slow, increasing build times» (*TestPyramid*, abierta hoy).
11. **P3 · Citas recortadas sin «[…]» · `U:L175`, `L587`.** Cortan HC-2 antes de «y dice que el código ya existe» y de «y dice cuál es el formato esperado» (CDE:L103-L104). **Dirección:** poner «[…]» o completarlas.
12. **P3 · V-EDL · `U:L130`, `L34`, `L54`.** «El segundo alta» tiene que ser «la segunda alta», como en L85. «Tres términos de apoyo» presenta cuatro. «Act task» se cita sin glosa. **Dirección:** corregir y glosar *Act* («la acción»).

## G4, lectura crítica (umbral PROPUESTA, PP-2; no aprueba ni rechaza)

- Las preguntas de `ART` de T-N5.1.1, T-N5.1.2 y T-N5.1.4 llevan al concepto sin nombrarlo.
- La segunda de T-N5.1.2 nombra «de punta a punta», pero lo que identifica es el camino de entrada: pasa.
- T-N5.1.3, sin pregunta propia, usa rótulos en negrita en vez de preguntas. Es la forma que propone la escritura, y `PL` §5.2 no la prevé: va a la presidencia.
- Lo que un novato no podría hacer solo es el hallazgo 2: con la pista actual, el ítem 4 del ejercicio lleva a la fila equivocada.

## Para el aplicador

- Los hallazgos 1, 2, 3, 4 y 6 no piden corrida: las salidas ya están en las `SALIDA.md` citadas.
- Estimación propia: suman unos 1.500 a 2.000 caracteres, menos del 10 % (carta 026, línea 12). T-N5.1.3 sigue debajo de 11.000; está justificado en la nota de escritura.
