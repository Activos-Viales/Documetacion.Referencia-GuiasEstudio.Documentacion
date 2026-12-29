Método: mesa de revisión (carta `EXP2/evidencia/017-carta-piloto.md` §1.3); voces: revisor .NET que no escribió, V-EDL, V-NOV
Fecha: 2026-12-08 · Quién: mesa de revisión (fase 1141)

# Revisión del piloto: T-N1.1.2 y apertura de U-N1.1

`S` = `BR/Guias/01-Arquitectura-NET-Clean/Capitulos/U-N1.1/T-N1.1.2.md`; `AP` = `…/00-Apertura.md`; `SAL` = `PI/EJ-N1.1-SALIDA.md`. Web consultada el 2026-12-08.

## 1. Compuertas

- **G1 (forma):** pasa, salvo H8. Frontmatter: fuera del piloto.
- **G2 (evidencia):** falla por H3. `sdk_validado` tiene que nombrar 10.0.400 y 10.0.403 (H12).
- **G3 (exactitud):** falla por H1, H2 y H5. H9 es parcial.

## 2. Hallazgos

**H1 · P1 · `S:L76`, `S:L130`.** Los códigos de la falla se trasladaron de L03 a otro caso. En L03, CS0234 sale porque `MyProject` existe dentro de `Domain` (`LAB/capturas/L03-using-sin-referencia.txt:L11`). En la consola de `Viales` no hay ningún espacio `Viales`: las instrucciones de nivel superior van al global (`SAL:L142-L146`). Lo esperable es CS0246 sobre `'Viales'`, y no CS0234. Ver CS0234 y CS0246 en https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-messages/assembly-references. SIN VERIFICAR: no se corrió (R4). → No predecir el código. Escribir «falla con un error `CS`», anclar el par de L03 con su caso y repetir el paso 1.10 con la ruta del `.csproj` en el próximo turno. Corregir también la casilla de `S:L130`.

**H2 · P1 · `S:L34`.** Dice «los tipos», y la fuente dice «los tipos **públicos** de aquel» (`ARQ:L131`). Sin `public`, `Tramo` no se ve aun con la referencia (el código del error, SIN VERIFICAR). → «los tipos públicos», y una línea en la parte 4: `Tramo` es `public`.

**H3 · P1 · `S:L72`, `S:L84`.** El código de `Tramo.cs` y de `Program.cs` no está en la sección ni en un repo. «Dónde» remite a la bitácora, fuera de `RG/`, y a un `SALIDA.md` A CONSTRUIR. Falla la casilla 1 de G2 (`PL` §9), y el novato no puede reproducirlo. → Poner los dos archivos en la parte 4 (`SAL:L112-L126`, L142-L146), o construir el `SALIDA.md` en `RG/` antes de publicar.

**H4 · P2 · `S:L74`.** El «12,5» SIN VERIFICAR se resuelve con Microsoft: «By default, an interpolated string uses the current culture defined by the CultureInfo.CurrentCulture property» (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated). → «`12.5` o `12,5`, según la configuración regional», con la cita.

**H5 · P2 · `S:L22`.** «Dos carpetas vecinas son dos proyectos separados» no es exacto. Lo que hace un proyecto es el `.csproj`, y el proyecto abarca «los archivos de código de su carpeta» (`ARQ:L130`). → «Qué no es: una carpeta. Una carpeta vecina con su propio `.csproj` es otro proyecto.»

**H6 · P2 · `AP:L12`.** Atribuye a U-N1.0 «cómo se corre una orden en la terminal». U-N1.0 trae POO, genéricos, LINQ, `async` y records (`ART:L642`), y su material está A CONSTRUIR (`ART:L643`). → Dejar el C# en U-N1.0 y declarar el uso de la terminal como prerrequisito sin dueño en `ART`.

**H7 · P2 · `AP:L2`, `AP:L6`.** El título promete «paquete», pero ningún tema del capítulo lo trata. → Una línea en «Qué es»: el paquete se ve en T-N1.7.3, con su enlace.

**H8 · P2 · `S:L10`, L12, L34, L41, L51, L116.** Remite a T-N1.1.1, T-N1.2.1, T-N1.6.3 y T-N1.7.3 sin enlace. `PL` §5.1 pide que las remisiones enlacen al ancla, y el Profile pide que la guía sea «Interconectado». → `[T-N1.2.1](#t-n1-2-1)`, y así cada una.

**H9 · P3 · `S:L41`.** El MSB4006 se midió entre dos bibliotecas (L04, 10.0.400), no entre una consola y una biblioteca. → «(medido entre dos bibliotecas, L04)».

**H10 · P3 · `S:L61-L80`.** Para guiones y documentación, Microsoft recomienda la forma con el sustantivo primero, `dotnet reference add` (`ARQ:L164`). → Una línea que diga que es un alias.

**H11 · P3 · largo.** La sección tiene 10.753 caracteres, contra 4.000 a 8.000 (`TR-G1:L430`). → Llevar «Dónde» (`S:L84`, unos 900) a una nota de procedencia en el anexo o al `SALIDA.md`.

**H12 · P3 · fuentes.** `ARQ` y `LAB` van sin lista de siglas. → Al Molde.

**Está bien:** la cita de *The using directive* es literal; los pasos 1.2 a 1.9 coinciden con `SAL`; la trampa coincide con `SAL` §1.10 y L05; `ARQ:L166-L168` sostiene la flecha.

## 3. Propuesta de G4: PROPUESTA, se valida con un practicante

G4: «Con el concepto oculto, el novel nombra concepto y vecino» (`ART:L318`). La prueba usa nombres nuevos (`Obras.Datos`, `Obras.Web`), para que no alcance con repetir el texto. Si alcanzara, la pasaría un modelo malo (R2).

1. **(Crítica)** Se muestra el `.csproj` de `Obras.Web` con una línea tapada y el error del build. «¿Qué falta, y por qué no alcanza con otro `using`?» Responde: una referencia de proyecto (`<ProjectReference>`). El vecino: `using` abrevia nombres y no da acceso.
2. «¿Puede `Obras.Datos` usar una clase de `Obras.Web`? ¿Qué pasa si agregás lo necesario?» Responde: no, porque la flecha tiene una dirección; con la vuelta, el build falla por el ciclo.
3. «De carpeta, proyecto y solución, ¿cuál se convierte en un `.dll`?» Responde: el proyecto. La solución no compila nada.
4. «`dotnet remove` terminó con 0, pero el error sigue. ¿Qué hacés?» Responde: leer el mensaje y mirar `dotnet list … reference`.

**Umbral:** la 1 completa (concepto y vecino) y 3 de 4 en total, pensando en voz alta. Si falla, vuelve a escritura con la pregunta que falló.

**Fundamento:**
- La 1 es la definición literal de G4.
- Un porcentaje solo no alcanza: «Setting percentage cutoffs on any form of assessment is an arbitrary decision» (https://www.ascd.org/el/articles/in-search-of-a-useful-definition-of-mastery).
- El 3 de 4 se acerca al 80 % habitual del *mastery learning* [SIN VERIFICAR: la página de EEF dio 403].
- Pensar en voz alta: «Typically, you ask people to "think aloud"», con «three to five people» (https://digital.gov/guides/plain-language/test/usability-testing).
- Con un practicante el umbral es por lector, no estadístico; sin medir (R4).

Un agente no reemplaza a G4.
