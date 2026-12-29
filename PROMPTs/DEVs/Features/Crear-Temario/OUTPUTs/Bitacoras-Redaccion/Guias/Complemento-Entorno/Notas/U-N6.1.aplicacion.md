Método: aplicador del capítulo (carta 019 §2.5), fase 1143 · Fecha: 2026-12-09

# U-N6.1 · Aplicación

11 hallazgos aplicados y H9 en parte; ninguno rechazado. Anclas verificadas antes: `SALIDA.md:L27`, `L122-L131`, `L144-L157`, `L202-L223`; `demostrar.sh:L27`, `L40`, `L72`; `RG/Directory.Packages.props:L11`, `L21`; `PA:L288`, `L342`, `L418-L421`; `ART:L1318`, `L1470-L1472`; `TR:L180`; `GHF:L76-L80`; `GFE:L628-L629`; `GEN:L3096` (`LD@19fa5b9`).

- **H1 (P1):** «trece» y «13» en L528 y L533. **Pendiente de corrida:** el parche y `SALIDA.md` (§2, L27, y el `blame` de §4) dicen 12. La guía no cita la línea 10 del `blame`.
- **H2:** «los dos (uno el referente)» y «todas las del 1.er incremento», con la definición de referente (`PA:L288`): en el resumen de T-N6.1.2, los puntos clave, la plantilla del PR, su tabla y la lista.
- **H3:** «sin valores» → «sin secretos, con la clave vacía» en la definición, los criterios, los puntos clave, el anexo y la lista.
- **H4:** `dotnet build src/Viales.Consola -nologo -v q` antes de los `run` (`demostrar.sh:L40`), con una frase sobre `--no-build`.
- **H5:** la línea `$` de `git log` va con comillas, como en el guion. **Pendiente (presidencia):** las trazas de `SALIDA.md` (L70, L178, L190, L209) pierden las comillas.
- **H6:** T-N6.1.1, parte 4, nombra los diez archivos y explica `README.md`, `global.json` (remite a T-N6.3.2) y `Directory.Packages.props`, con un archivo reducido que muestra las dos líneas: no se corrió, va SIN VERIFICAR. T-N1.7.3 se nombra como «la guía 1», sin enlace, igual que en U-N6.3.
- **H7:** `79d501f` queda como base de la corrida; la revisión que contiene el ejemplo, «pendiente» (commit de cierre).
- **H8:** se quitan las dos promesas a U-N6.2. La fila de la imagen entra «cuando entra al repositorio del caso»; la presidencia decide si es en T-N6.2.2 o en U-N6.5.
- **H9 (parcial):** el anexo pregunta por la condición (fila «Licencia») y la URL («Dónde se verificó»). No se suman columnas: el archivo capturado tiene cinco y dejaría de coincidir. **Pendiente de corrida** si se quieren «Condición» y «URL».
- **H10:** (a) T-N6.1.4 abre con la identificadora de `ART:L1318`, respondida con los tres archivos; (b) la ruta y `@19fa5b9` van también en `Guia-Practica-GitHubFlow.md:L76-L80`, porque hay dos archivos con ese nombre.
- **H11:** «Resultado capturado» (L88, L536), «el paso 4 del ejemplo, la integración» y «no queda nada preparado para el próximo commit». **Pendiente (presidencia):** `SALIDA.md:L26`.
- **H12:** I0, CI, pipeline, fast-forward, Bloques 1 y 2, runtime y EF Core quedan definidos en su primer uso, para el glosario (etapa 6).

**Caracteres finales (`wc -m`):** apertura 1.598 · T-N6.1.1 11.732 · T-N6.1.2 11.472 · T-N6.1.3 10.204 · T-N6.1.4 11.480 · total 46.486 (antes 42.908; trazado 25.500). 28 `####` (4 × 7); `grep` de `PV/` y hosts: 0.
