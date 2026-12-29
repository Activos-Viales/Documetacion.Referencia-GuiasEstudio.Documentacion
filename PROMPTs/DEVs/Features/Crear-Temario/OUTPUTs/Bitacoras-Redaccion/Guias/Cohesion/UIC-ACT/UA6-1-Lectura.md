# UA6-1 · Lectura de UICascaron 0.1.6 y su impacto en la guía 7

Sáb 12/12/2026, 11:30 a 11:37. Sólo lectura; nada corrido. `UIC` = el clon de UICascaron; `G7` = las fuentes de la guía 7 en la bitácora; `RG` = el repositorio de las guías.

**Resultado:** la 0.1.6 salió. Clase **A**, hipótesis hasta la 1660. **Sin emulador:** la 1661 se da de baja. R-0020, arreglado por lectura.

## 1. ¿Salió? Sí

- Etiqueta: `git -C UIC ls-remote --tags origin 'v0.1.6*'` → `28f34f7 refs/tags/v0.1.6^{}`, que es `origin/main`. Mensaje: «Paquetes 0.1.6: R-0020 (permiso de ejecución de los guiones de la app)».
- Flujo: `GET …/workflows/paquetes.yml/runs?per_page=5` (HTTP 200) → `48982987925 push v0.1.6 28f34f7a1f completed success`. Sus pasos (`…/runs/48982987925/jobs`): «Empaquetar», «La plantilla se instancia…» (`verificar-plantilla.sh`) y «Publicar en GitHub Packages», en `success`.

Lo avisado por UICascaron, **confirmado** en la fuente salvo lo que §3 deja a la 1660:
- la acción chmod y los guiones con bash: §3;
- subida de una app (`VersionUICascaron`, herramientas, copiar los dos guiones o un `chmod +x`): README de la plantilla L34 y R-0020 L50;
- desde la 0.1.3, `VersionAspNetCore` 10.0.16: README de la plantilla, L35 (nuevo);
- el `::` es de las guías: `git grep -E 'Templates(::|@)' v0.1.6` → 0;
- R-0020 cerrado: `b69af12`, PR #16 de UICascaron.Documentacion.

## 2. El diff

`git -C UIC diff v0.1.5 v0.1.6 --stat`: 6 archivos, +86 −23.

| Zona | Archivos | Qué cambia |
| --- | --- | --- |
| Plantilla | `template.json` (+24), `raiz/README.md` (+1) | El símbolo `sistema` y la acción posterior; la nota de `VersionAspNetCore` |
| Guiones | `contenedor.sh` (+2 −1), `guion.sh` (19/19), `verificar-plantilla.sh` (+39 −2) | `bash imagen.sh`; `C=(bash …/contenedor.sh)`; `guion.sh` ya no hace `chmod`; prueba de R-0020 |
| Paquetes | `paquetes.props` | 0.1.6 |
| `Demo/src`, `Demo/tools`, `Demo/tests`, `puente.json`, `Demo/contenedor`, documentación | 0 | — |

- **Contrato de EJ-N13.14 y props:** `Demo/DISENO-RED-Y-AUTENTICACION.md`, `Demo/tools/UICascaron.Receptor/` y `Demo/Directory.Build.props` dan diff vacío.
- **Las tres bases** siguen siendo ancestros de `v0.1.6`. De los seis archivos, G7 cita sólo `contenedor.sh` (U-N13.5 L309 y L433; U-N13.7 L115 y L234) y `guion.sh` (U-N13.5 L664 y L755), siempre en `v0.1.3` o `e63fe48`: esas citas no se mueven. Los renglones citados son iguales en `v0.1.5` y `v0.1.6` (md5). Ningún renglón con `c7b7ff4` o `b5a215a` nombra un archivo del diff.
- **Reporte R-0020** (`UICascaron.Documentacion/Reportes/R-0020-guiones-sin-permiso-de-ejecucion.md`): suma «Observado con la 0.1.5» (L34-L42, el rc 126 de la 1405) y «Arreglo (0.1.6)» (L44-L50). L6: «cerrado en los paquetes 0.1.6».

## 3. R-0020, por lectura: arreglado

- **La acción está declarada.** `template.json` en `v0.1.6`: L113 `"condition": "(sistema != \"Windows_NT\")"`, L120 `"actionId": "cb9a6cf3-4f5c-4860-b9d2-03a574959774"`, L122 `"+x": "scripts/*.sh"`, L124 `"continueOnError": true`. `sistema` (L22) es un símbolo `bind` de `env:OS`, vacío por omisión.
- **Los guiones se llaman con bash.** `contenedor.sh` L37: `IMAGEN="${FC_IMAGEN:-$(bash "$DEMO/scripts/imagen.sh")}"`. `guion.sh` L80: `C=(bash "$DEMO/scripts/contenedor.sh")`, salvo con `FC_CONTENEDOR`.
- **¿Le pide algo al lector? No, según dos fuentes de dotnet** (leídas en `main`, no en el SDK 10.0.400):
  - <https://raw.githubusercontent.com/dotnet/templating/main/docs/Post-Action-Registry.md>, «Change file permissions»: «Unix / OS X only (runs the Unix `chmod` command)», el mismo Action ID y un ejemplo `"+x": "*.sh"`. No nombra `--allow-scripts`;
  - <https://raw.githubusercontent.com/dotnet/sdk/main/src/Cli/Microsoft.TemplateEngine.Cli/PostActionDispatcher.cs>: la pregunta y `--allow-scripts` están sólo en la rama `else if (actionProcessor is ProcessStartPostActionProcessor)` (correr un script); las demás van por `else // other post action`. `ChmodPostActionProcessor.cs` corre `/bin/sh -c "chmod …"`: el comodín se expande.
- **Prueba de UICascaron,** en verde en la corrida 48982987925 con el SDK 10.0.400: `verificar-plantilla.sh` L35 corre `dotnet new uicascaron-app … < /dev/null` sin `--allow-scripts`, L43-L44 fallan si queda un `.sh` sin `x`, y después corre los guiones con `bash` y sin la `x`.

**SIN VERIFICAR (1660):**
- el camino del lector: la CI usa `-o <carpeta>` y el dotnet del runner; el lector, `-n GuiaMovil` sin `-o` (`preferNameDirectory`, L16), en el contenedor y con `/app` montado;
- que la condición dé verdadera cuando `OS` no existe: el ejemplo oficial usa `OS` directo, no un `bind`; sólo lo respalda la CI;
- qué renglones nuevos escribe `dotnet new` al procesar la acción.

## 4. La clase: A. Emulador: no

- **A.** Cierra el reporte que la guía nombra como rodeo y SIN VERIFICAR (`G7/U-N13.1.md` L301). Ninguna orden enseñada cambia, salvo quitar el rodeo. El puente, el receptor, la declaración y las tres bases no se tocan (§2).
- **Pasa a B o C** si en la 1660 `dotnet new` pide una confirmación o un argumento, o si los guiones nacen sin `x`: entonces el `chmod` se muestra corrido y se reporta a UICascaron.
- **Sin emulador.** Nada de lo que va dentro de la app cambia: `Demo/src`, el receptor, `puente.json` y la declaración dan diff vacío. EJ-N13.7 y EJ-N13.9 quedan con su versión, y el texto puede citar ese diff vacío.
- No cambian láminas, presentación, temario ni EJ-N13.14.

## 5. El despacho

**1660 (estimado 55, sin cambio).** Feed local desde `v0.1.6`; se espera la misma imagen. La instalación desde GitHub Packages queda **no probada**: no hay credencial `read:packages`.
1. **EJ-N13.1,** sección nueva de `SALIDA.md`: las órdenes de `G7/U-N13.1.md` L270-L281 con el clon en `v0.1.6` y `UICascaron.Templates@0.1.6`; la salida entera de `dotnet new uicascaron-app -n GuiaMovil --prefijo com.ejemplo`, sin `--allow-scripts` y con `< /dev/null`; `ls -l scripts/`; y, sin `chmod` y antes de `guion.sh`, `scripts/contenedor.sh dotnet --version` (prueba la acción) y `bash scripts/contenedor.sh dotnet --version` (rc 126 en la 0.1.5). Después, lo de G7-2.
2. **EJ-N13.10,** sección nueva: `git checkout v0.1.6`, `scripts/ci-local.sh --hasta 4` en verde y el rojo provocado.
3. **EJ-N13.6,** sección nueva: las órdenes de su `SALIDA.md` §3 con `@0.1.6` y sin el `chmod`. Llama a `scripts/guion.sh` sin `bash`: prueba la `x`. No nombra emulador ni `adb`; el `dotnet new` va en el contenedor.

**1662 (estimado 100, sin cambio).**

| Archivo:L | Cambio | D38 |
| --- | --- | --- |
| `G7/U-N13.1.md` L26, L32, L193 | «Versiones»: `v0.1.6` (`28f34f7`), `git checkout v0.1.6`; la marca de EJ-N13.1 | — |
| `G7/U-N13.1.md` L268-L281 | Órdenes con `@0.1.6`; sale el comentario del permiso (L279) | (a), (b) |
| `G7/U-N13.1.md` L298-L303 | El tercer rodeo: la 0.1.6 lo quita, con la corrida; sale el SIN VERIFICAR de L301 | (a) |
| `G7/U-N13.4.md` L324-L333 | «con la 0.1.6»; L332 `v0.1.6`; L333 `@0.1.6` | (b) |
| `G7/U-N13.5.md` L143 | La frase del `chmod`: con la 0.1.6 nacen con `x` | (a) |
| `G7/U-N13.5.md` L269-L281 | EJ-N13.6 con la corrida nueva: `@0.1.6`, sin el `chmod` de L281 | (a), (b) |
| `G7/U-N13.7.md` L84-L99 | La compuerta con la 0.1.6 y su sección nueva | — |
| `G7/U-N13.7.md` L119-L126 | Lista de subida: el número; L124, «de la 0.1.5 o anterior»; renglón nuevo, desde la 0.1.3 `VersionAspNetCore` 10.0.16 | (c) |
| `G7/U-N13.2.md` L23; `.3` L24, L581; `.4` L20; `.5` L23, L92; `.6` L21, L884; `.7` L23, L539 | El lector instala la 0.1.6; lo no repetido queda con su versión | — |
| `RG/Ejemplos/07-Movil/`: README de EJ-N13.1 (L10, L12), EJ-N13.10 (L12, L19) y EJ-N13.6 | Apuntan a la sección nueva | — |
| `RG/CHANGELOG.md` | Entrada nueva arriba de L6; L17 queda como historia | — |

`RG/README.md` no cita versión de UICascaron ni `::`; su L78 la ajusta la publicación.

**Estimados:** 1660: 55 · 1661: 90 → **0 (baja)** · 1662: 100 · 1663: 120 · 1665: 70. Si la 1660 lo pasa a B, la 1662 sube a 110-160 y el emulador se decide de nuevo.
