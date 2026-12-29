Fecha: 2026-12-09 · Quién: aplicador de U-N1.1 (cap. 3, fase 1144)

# U-N1.1 · aplicación

**Caracteres finales (`wc -m`).** Apertura 1.561 · T-N1.1.1 13.898 · T-N1.1.2 13.610 · T-N1.1.3 18.209 · capítulo 47.278 (escritura: 41.646).

**Reabierto (2026-12-09).** Soporte de .NET (fila .NET 11), *global.json overview*, *Asynchronous programming*, Plan L229, `ARQ` §1.5, y en `883da15` el handler, `IConsultaDeRutas.cs` y la `SALIDA.md` de EJ-N1.13.

**Hallazgos.**
- H1 (P1), aplicado. Fila de .NET 11 STS citada; empata en la fecha y desempatan la línea LTS, el Plan («migrar a la siguiente es mantenimiento») y el SDK de las capturas. También criterios y puntos clave; la pregunta no cambió.
- H2 (P1), aplicado aquí, como recomendó la revisión. T-N1.1.3 construye cuatro preguntas (interfaz, `record`, constructor privado y `await`), con el precedente de T-N1.0.2. **Para la presidencia:** el mermaid de `U-N1.0.md:L50` dice que T-N1.0.2 trae «la pregunta de los cuatro de T-N1.1.3». Hay que corregirlo; no edito otro capítulo.
- H3 (P1), aplicado. La parte 2 suma un concepto: `async`, `await` y `Task`, con la cita de Microsoft y `ARQ:L2739`. Qué no es: lo paralelo. La parte 4 suma EJ-N1.13 (cadena; sólo se lee) con el extracto de `Handle`, L22 a L40. Sin salidas nuevas (sólo el build del paso 1). EJ-N1.13 entra en cabecera, resumen y fuentes.
- H4 (P2), aplicado en el texto. Dice «muestra qué SDK usa; con uno solo, no distingue», y el SIN VERIFICAR sigue en pie. **Pendiente de corrida** (presidencia): un `global.json` que pida un SDK ausente; y el título del paso 1.2 de la `SALIDA.md` («respeta global.json»), en `RG/`.
- H5 (P2), aplicado. El bloque se partió en `new` ×3 + `rm Class1.cs`, los dos archivos escritos a mano y `sln add`/`reference`/`build`/`run`. Dice que se borra `Class1.cs` y que `Program.cs` reemplaza al de la plantilla, como el guion.
- H6 (P2), aplicado. `PC:L229` → «Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma»» (L37 y la tabla de escenarios).
- H7 (P3), no se aplica: es de la presidencia. La revisión de EJ-N1.1 se fija con su commit de `RG/`, que reemplaza las dos «revisión A CONSTRUIR».
- H8 (P3), aplicado. «corrida 1, paso 1.3», y MSB4006 anclado en `ARQ` §1.5, «en la restauración, que corre antes de compilar».
- H9 (P3), aplicado. Una línea sobre `Tramos.<Capa>` (capas en inglés, como `MyProject.Domain` del laboratorio), la carpeta con el id y el espacio sin él. Remite a U-N1.6. El código no cambió.
- H10 (P3), no se aplica: es de la presidencia. Hay que sumar a `VIS` la fila del repo de `ART` (público, medido por la revisión).
- H11 (P3), no se aplica: queda para que la presidencia lo ratifique en `PL` 0.5.
- H12 (P3), aplicado. En el anexo, la fila `errorMessage` con su cita, y en la parte 4, que `allowPrerelease` vale `true` fuera de Visual Studio: por eso el archivo lo fija en `false`.

**Piloto:** conserva su texto, salvo H5 y H8. No se corrió nada.
