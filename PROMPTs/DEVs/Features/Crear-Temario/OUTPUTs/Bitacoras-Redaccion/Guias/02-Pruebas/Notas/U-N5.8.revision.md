Método: mesa de revisión (carta 019 §2.4; despacho 1221, unidad 1; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: revisión de U-N5.8 (fase 1221). Voces: revisor QA/.NET que no escribió, V-EDL, V-NOV

# U-N5.8 · Revisión

**Cotejado.** El código del texto contra `RG/…/EJ-N5.12-Suites-En-CI/` da `diff` vacío (`.slnx` y `compose.suites.yaml`), y las salidas pegadas coinciden con `SALIDA.md` §1-§3. Revisé `ci.sh` y `ci.yml` de EJ-N6.15, `U-N6.6`, `U-N5.2`, la plantilla del caso, EJ-N5.13, `VIS` (L10-L11: `LD/` y `LE/`, públicos), el Profile y `TR` §2, §3 y §9. Abrí hoy las fuentes. NUnit *Category*, Learn *Run selected unit tests* (2026-11-06), Learn *Use environment variables…* y `Microsoft.TestPlatform.targets` (L54 y L91) dicen lo que cita el texto. También se cumplen `Beginner-Guide.md`:L1298 y el `ci.yml` de `LE/` (sin las líneas del runner propio), con PA:L239, L466, PC:L326, FPT:L625 e ISDD L434-L442. **Sin P0.** G1 pasa, salvo H-5. G2 pasa, salvo H-1, H-4 y H-7. Largo medido con `wc -m`: la apertura tiene 6.857, T-N5.8.1 23.554 y T-N5.8.2 12.922, todo dentro del rango. G4, como lectura (PROPUESTA, PP-2): la pregunta de T-N5.8.1 (fija, `TR` L62) se puede contestar «con la CI» (U-N6.6), y lo que la ata a las suites es la respuesta. La de categoría y filtro identifica bien.

**H-1 · P1 · L84 (fila E4, C3).** El texto dice que las pruebas de EJ-N5.13 «llevan `Base` y entran solas al mismo paso, si su proyecto se suma». No es así:
- EJ-N5.13 pide su propia base: las cuentas de técnico y de consulta, y la capa y la regla de EJ-N9.5 (su `README.md`, L21-L24 y L46).
- Pide además dos variables más (`BaseDeLaPrueba.cs`:19-21). Sin ellas, `Assert.Ignore` (L31-L34) las deja en `Skipped`. Ése es el «verde por omisión» del antipatrón de L259.
- Con la base de EJ-N5.8 sola, falla la regla de la provincia: un rojo del entorno, no del código.

*Dirección:* decir que EJ-N5.13 lleva `Base` pero pide otra base, y que no entra al paso de EJ-N5.12 sin su Compose. Para la CI hacen falta un paso propio o la base de los Bloques (decide la presidencia). Propuesta: un antipatrón más en la parte 6, «una categoría para dos bases distintas».

**H-2 · P2 · L376, L391, L447; `U-N5.2`:L243.** Con la regla rota, el texto da por bueno que «las otras dos unitarias pasan». Pero T-N5.2.1 dice de `Un_tramo_sin_codigo_no_tiene_ruta`: «Nunca se la vio en rojo… la que pasa siempre». La corrida 2 tiene un falso verde real (`SALIDA.md` §2), y la pregunta guía 1 usa un espejo ILUSTRATIVO. *Dirección:* en el paso 3, decir que esa prueba sigue en verde por otra razón y remitir a T-N5.2.1. Usarla en la pregunta 1 en lugar del ILUSTRATIVO, o junto a él. El Profile pide «casos reales del dominio».

**H-3 · P2 · L309, L319.** El texto dice «en B, la prueba se escribe antes y su primer rojo es natural». `U-N5.2`:L69 dice lo contrario: en B la prueba se escribe con el código, y en C antes que el código (U-N8.3). *Dirección:* alinear con U-N5.2. En B el rojo se provoca. En C, la prueba escrita antes nace en rojo, y la generada sobre código que anda nace en verde.

**H-4 · P2 · L309.** «vista fallar una vez» va entre comillas como cita de T-N5.2.1, pero no está en `U-N5.2.md` (`grep 'fallar una vez'`: vacío). Lo literal es «viéndola en rojo una vez» (L48). *Dirección:* citar lo literal.

**H-5 · P2 · L16 frente a L68 y L393.** L16 pone la protección de la rama en T-N6.6.2, y L68 y L393 en T-N6.6.1. En `U-N6.6.md` está en T-N6.6.1 (L76), y `paths` en T-N6.6.2 (L359). *Dirección:* en L16, T-N6.6.1 = `ci.sh`, su código de salida y la protección; T-N6.6.2 = `ci.yml` y su filtro de rutas.

**H-6 · P2 · L403, L439-L456.** El anexo dice que el registro «es el campo "vista en rojo"», pero trae siete filas. `Plantillas/Plantilla-Caso-De-Prueba.md`:L58 tiene una sola celda y ningún campo para la herramienta, el modelo y la versión, que el criterio exige (L435 y L456). *Dirección:* decir que las siete respuestas se escriben en esa celda. Sumar a la plantilla un campo «Origen» lo decide la presidencia, porque es otro archivo.

**H-7 · P3 · L230 (y L74).** El texto dice «no en la CI», pero la búsqueda cubrió sólo `ci.yml`. Las E2E corren en `e2e.yml` (`uses:`, `ci.yml`:L104, `1f02f40`), y L97 sólo lista (`--list-tests`). Lo verifiqué: `git grep -n -iE 'filter|Category|LLM|Capturas' 1f02f40 -- .github/` da sólo `e2e.yml`:297, un `.filter(` de JavaScript sobre `.trx`, en los seis workflows. *Dirección:* extender la evidencia a `.github/workflows/` con ese resultado. La conclusión se sostiene.

**H-8 · P3 · V-EDL · L328, L373-L376, L401.**
- «En una rama» no trae su orden (carta 026, línea 11), y la corrida se hizo sobre una copia. Basta con `sed` y `git restore`.
- El bloque del rojo quita, sin «…», la línea `1)    at …` y dos renglones en blanco.
- «vuelve a dar la salida en verde» no es una corrida nueva. *Dirección:* «el árbol queda como en la corrida 1 (`SALIDA.md` §1)».

**H-9 · P3 · L8.** «a quien arma la CI, el perfil A» va sin ancla. `U-N6.6`:L8 la tiene. *Dirección:* el mismo comentario, `<!-- etapa 6: PA:L352 -->`.

**H-10 · P3 · L288.** El enlace de microsoft/vstest va a la raíz del repo. *Dirección:* enlazar `src/Microsoft.TestPlatform.Build/Microsoft.TestPlatform.targets` con su commit, porque `main` cambia.

**H-11 · P3 · V-NOV · L76, L140-L148.** «MSBuild» se usa cuatro veces sin glosa. *Dirección:* una línea («lo que compila y prueba los proyectos detrás de `dotnet`») o la remisión a la guía 1.

**H-12 · P3 · L6.** «De qué va» tiene siete frases, y `PL` §4 pide dos o tres. *Dirección:* pasar la glosa de «spec» y la remisión a U-N8.4 a una línea aparte, como pide el despacho (V-NOV).

**Para la presidencia.** La parte de `RG/` de H-8 (`README.md` y `SALIDA.md` §2 dicen «En una rama»). El campo de H-6. Que EJ-N5.13 entre a la CI (H-1). Ningún hallazgo pide una corrida.
