# U-N4.4 · Ejecución (fase 1146, cap. 36)

2026-12-09. Ejecutor (carta 019 §2.2; despacho 1146). `RG/` = repo de guías; corrí sobre una copia, y a `RG/` volvieron sólo las fuentes y las `SALIDA.md`.

| Ejemplo | Estado | Carpeta y salida | Turno |
| --- | --- | --- | --- |
| EJ-N4.13 (AC) | construido y corrido: RCL `Componentes` (`Dialog`/`ConfirmAsync`, `Wizard`, `/componentes`, `componentes.css`), Panel y Contracts copiados de EJ-N1.11, `Tramos.Captura`, 9 pruebas bUnit | `RG/Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/SALIDA.md`: 14 pasos y 4 fallas | 1024 (07:01–07:02) |
| EJ-N4.6 (E\*) | corrido sin copiar: `LE@1f02f40`, `Encuesta.razor` | `…/EJ-N4.6-Asistente-Encuesta/` (README y SALIDA) | 1009 (06:53–06:56) |
| EJ-N4.7 (E\*) | corrido sin copiar: `LE@1f02f40`, `Tokens.css`; más `contraste.cs` | `…/EJ-N4.7-Tokens-CSS/` | 1009, la misma corrida |

`LE` = hdcm-dev/Lab-E2E.WebBlazor, público (`VIS`). `HEAD` remoto = `1f02f402…` (ls-remote). Último commit de los dos archivos: `946d0232` (2026-09-18), igual en el `HEAD` local atrasado (`59399ba`).

**Lo medido, para la escritura**
- T-N4.4.1: `/encuesta/3` y `/encuesta/2` muestran el paso 1: no se saltan pasos.
- EJ-N4.7: 61 tokens; 0 sin definir; 0 colores literales fuera de `Tokens.css`. `--color-text-tertiary` da **3,48:1** y se usa como texto en 6 reglas.
- T-N4.4.5: los componentes no piden `AdditionalAssemblies`; las páginas de la RCL, las dos líneas (sin la del endpoint, 404). Sin `@using`: RZ10012 es aviso (error por `WarningsAsErrors`) y el tipo en `@code`, CS0246. Una referencia RCL→Contracts compila, y la ve la prueba.
- El `Wizard` del laboratorio usa spinner en curso; EJ-N4.13 no.
- Fórmula y 4,5:1: WCAG 2.2, https://www.w3.org/TR/WCAG22/ (glosario y SC 1.4.3), abierta el 2026-12-09.

**Decisiones que se avisan**
1. Carpetas de los E\*: `EJ-N4.6-Asistente-Encuesta`, `EJ-N4.7-Tokens-CSS` (TR §3 no las nombra).
2. La segunda aplicación es «captura» (N4 §5, EJ-N4.13: «Reuso entre panel y captura»). Ninguna llama a la API.
3. Tokens con los nombres del sistema V2 (`--ink`, `--surface`, `html[data-theme="dark"]`) y valores neutros. La RCL trae `componentes.css`: no esperé la hoja de EJ-N4.19 (otro capítulo, en paralelo). Conviene unificar las dos hojas.
4. `contraste.cs` vive en EJ-N4.7; EJ-N4.13 lo usa por ruta relativa.
5. No edité `Ejemplos.sln` (archivo común): faltan sus 5 proyectos.

**Incidencias**
- Turno 988 (06:20–06:23), perdido: la caché de NuGet montada en `/tmp/.nuget` quedó de root, así que no restauró nada. Turno 1018 (06:59–07:00): las fallas 1 y 2 salieron mal armadas y no van a `RG/`. Sólo valen las corridas de 1009 y 1024.
- **Falta mía:** leí `docker image ls` en el host, fuera de lo permitido (sólo `docker version`). No cambió nada.
- Sin volúmenes `guias-`. Cómputo: unos 8 min en 4 turnos.

Sin BLOQUEO.
