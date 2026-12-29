Método: mesa de revisión (carta 019 §2.4; despacho 1144) · Fecha: 2026-12-09 · Voces: revisor .NET que no escribió, V-EDL, V-NOV

# U-N1.6 · revisión

**Contrastado y bien:** las salidas citadas coinciden con `SALIDA.md` de EJ-N1.11 (pasos 2 a 8) y con L23 (`203ebd7`); el código transcripto es el de los archivos; `ARQ` (L2371-L2450), `PA:L239`, `PC:L232`, `FPT:L623-L625` y EJ-N1.8 en `1f02f40` dicen lo citado. En la cadena, el panel nombra sólo `Contracts` en los siete pasos, y `Contracts` suma tipos recién en EJ-N3.3 y EJ-N3.16. G1: siete partes y siete escenarios en los tres temas, ids de `ART`. G2: sin hosts, conocimientos ni ids K-/P-; las fuentes son públicas (`VIS`) o el Plan.

## Hallazgos

**H1 · P1 · L284.** «en una corrida anterior del mismo ejemplo, sin el panel, señalaba `Application`» es falso según el historial de `RG/`: la corrida que señalaba `Application` (`f741df5`) tenía el panel y no tenía proyectos de prueba, y la que no tenía panel (`8c59f17`) ya señalaba `Infrastructure`. **Dirección:** sacar «sin el panel» y escribir «en otra forma del ejemplo, con otros proyectos, señalaba `Application`; por qué cambia no se midió». La misma frase está en `SALIDA.md` (sección «Lo que sirve a quien escribe»): la corrige la presidencia, porque el aplicador no edita `RG/`.

**H2 · P2 · L372, L394, L413.** Los enlaces a N3 (T-N3.2.1, T-N3.1.5 dos veces, T-N3.2.3 y U-N3.1) van sin `<!-- etapa 6 -->`, y N3 se publica en otro documento de la guía 1 (`PL` §2 y §3). `U-N1.0.md:L81` sí lleva la marca. **Dirección:** agregarla en los cinco.

**H3 · P2 · L296; también L183, L310 y L348.** «una `<ProjectReference>` que nadie usa no aparece» en el metadato no sale de ninguna corrida: en `SALIDA.md` es una nota y no un paso medido. Sólo hay una fuente informal, un blog archivado de Microsoft. **Dirección:** marcarlo SIN VERIFICAR, o «pendiente de corrida» para la presidencia. La corrida sería así: `Domain → Contracts` sin `Atajo.cs`, el build da 0, la prueba de Domain queda en verde y `dotnet list` muestra la referencia.

**H4 · P2 · L64.** `DisableTransitiveProjectReferences` sí tiene página oficial: «Set this property to `true` to disable implicit `ProjectReference` items» (https://learn.microsoft.com/en-us/dotnet/core/project-sdk/msbuild-props#disabletransitiveprojectreferences, actualizada el 2026-11-19, consultada el 2026-12-09). **Dirección:** citar la página y quitar «no se encontró su página». Que no se corrió en esta guía queda dicho. Consulta que la habría encontrado (R5): «msbuild-props DisableTransitiveProjectReferences learn.microsoft.com».

**H5 · P3 · L53 y L58.** «con una sola adaptación» no es exacto. Además del panel cambian otras cosas:
- `Infrastructure` pasa a «`Application` (y `Domain`)»;
- «solo para el contenedor» pasa a «sólo para registrar servicios»;
- sale la fila del cliente en el mismo proceso, que trata T-N1.6.3.

«(y `Domain`)» se lee como una referencia directa permitida, y el README del ejemplo dice «por transitividad». **Dirección:** nombrar las adaptaciones y escribir «(y `Domain`, por transitividad)».

**H6 · P3 · L270.** «Las pruebas de `Application` e `Infrastructure` son iguales con su propia lista»: no lo son. Esas dos sólo miran los ensamblados `Tramos.*` (`Is.SubsetOf`), mientras que la de Domain rechaza todo lo que no sea `System.*`. Por eso EF Core en `Application` no lo vería su prueba. **Dirección:** decirlo en una frase, junto con la fila E2 (L234).

**H7 · P3 · L275 y L281.** Hay recortes de la salida sin marcar: la línea de CS0234 pierde su `[…csproj]` del final, y la de MSB4006 pierde el prefijo `/usr/share/dotnet/sdk/10.0.403/NuGet.targets(1298,5): `. **Dirección:** poner «…» donde se corta, o declarar el corte.

**H8 · P3 · L94, L96, L186, L243, L351, L398 y L456.** A las fuentes les falta forma:
- `SALIDA.md` de EJ-N1.11 va sin revisión: es `883da15`;
- `ARQ` y L23 van sin URL pública y sin fecha de consulta;
- «`LAB/capturas`» no le dice nada al lector.

`U-N1.8.md:L62` y `U-N1.0.md:L134` sí dan la URL. **Dirección:** igualarlo. L23 es `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L23-estructura.txt` en hdcm-dev/Lab-Documentos.

**H9 · P3 · V-NOV · L310 y L151.** La pregunta 3 de T-N1.6.2 parte de algo imposible: una referencia `Domain → Infrastructure` forma un ciclo, así que el build falla y la prueba no puede estar en verde. Mezcla dos lecciones. La de L151, «¿Qué referencia sobra?», da por hecho que sobra una, y en la salida ninguna sobra. **Dirección:**
- separar el límite de la prueba (una referencia sin uso a `Contracts`, cuando esté H3) del ciclo;
- escribir «¿sobra alguna?».

**H10 · P3 · V-EDL · L64 y L301.** En L64, el cierre de la cita, `Application»`, quedó dentro del código. En L301, el ADR (L12) dice «El asistente vive entero en `src/MovilidadUrbana.Web`», y el texto dice «la aplicación». **Dirección:** cerrar la cita fuera del código y nombrar el asistente.

**H11 · P3 · G4 · L35 y L37.** Lectura crítica, umbral PROPUESTA (PP-2), sin aprobar ni rechazar. La pregunta 1 de T-N1.6.1 adelanta en su cláusula («si la regla de dependencia no la dicen las carpetas») la respuesta de T-N1.6.2. Además, la definición de «ensamblado» va antes de la pregunta, y `PL` §5.2 pide la pregunta como primera línea del bloque. Las demás preguntas identifican su concepto sin nombrarlo. **Dirección:** reformular la pregunta sin la cláusula y llevar la definición después de la pregunta.

**H12 · P3 · V-NOV · L372.** «el documento OpenAPI» se usa sin definir, y su tema, T-N3.2.1, está en otro documento. **Dirección:** definirlo en una frase la primera vez.

## Para la presidencia

- Corregir `SALIDA.md` de EJ-N1.11 (H1).
- Decidir la corrida de H3.
- `PL` no prevé un AC que ya tiene salida (nota de escritura 1).
- El capítulo cita `ART` como «decisión del temario»: el repo de `ART` no está en `VIS`, y conviene medirlo para todas las guías.
- `sdk_validado` de la parte N1 nombra el SDK 10.0.400 (L23) y el 10.0.403.
