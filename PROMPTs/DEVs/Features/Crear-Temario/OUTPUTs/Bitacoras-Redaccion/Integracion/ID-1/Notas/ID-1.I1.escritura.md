# ID-1 · I1, escritor del caso (V-COO, V-NOV; 1156, 9/12)

**Qué escribí.** `### I1 · El esqueleto de punta a punta`, al final del README de ID-1. Tiene el estado y la etiqueta `id1-i1`, qué demuestra, las cuatro diferencias, qué junta (11 piezas por id) y el terminado punto por punto contra `SALIDA.md`. Sólo agregué (`git diff --stat`: 133 inserciones).

**Medida.** 12.725 caracteres (`wc -m`), dentro de 11.000–26.000. Las dos órdenes salen de `SALIDA` §5. Los enlaces a las 8 carpetas existen (`test -d`). `grep -E` de fases, turnos, K-, P-, D8, `PC:`, `PA:` y `NI`: 0.

**Terminado.** Tomé `ID-1.D8.md` (a): el hito del esqueleto (`PC:L385`, «esqueleto completo según D.4») y K-I.2. Lo detallé con la lista literal del Anexo D.4 (`FPT:L1931-L1938`), parte por parte, más los puntos 2, 4 y 5 de `FPT:L1558-L1563` y las dos condiciones de `NI` §4.2. Resultado: 3 cumplen (capas y pruebas, desde cero, dependencias de las capas), 1 en parte (base versionada: sólo cuentas), 6 no están, 2 no aplican y 1 queda condicional (CI). El punto 4 cumple en «levanta desde cero», y la revisión no se ve en ninguna salida. Las claves fuera van aparte, con el paso 7.

**Decisiones (se avisan).**
1. **El ingreso sin etapa.** La decisión 1 dice que «llega en I2». `ID-1.D8.md` pone EJ-N4.20 en I2, sin ingreso, y lo deja para I4. El despacho (PdC-2) también dice I4. El texto dice «en un incremento siguiente». Si la presidencia elige, cambia una línea.
2. «API documentada» y «cuentas separadas» van como «No está». Busqué `openapi` con `grep -rli` en `src/` de la cadena: aparece en EJ-N3.6, 3.9, 3.11, 3.12, 3.14, 3.15 y 4.12, y no en EJ-N1.11, 3.16 ni 4.20. Por eso no digo en qué etapa llega. La corrida muestra sólo cuentas separadas en la base (paso 5), y lo digo así.
3. EJ-N6.10 (U-N6.4) entra en la tabla porque sus Dockerfile construyen las imágenes. Su unidad es de I4 (`MR` §5).
4. PdC-4 y PdC-2 no tienen carpeta todavía: van como texto, A CONSTRUIR. Sin enlace.

**Para la presidencia.**
- **El README tiene dos estados.** La parte de arriba («Estado», «Qué demuestra», «Qué hay en la carpeta», «Cómo se corre»…) describe EJ-N6.11, de la 1148: tres servicios con esquema, `depends_on` y `sin-espera.yaml`. El `compose.yaml` de `id1-i1` no tiene nada de eso. Mi sección lo declara en «La carpeta en esta etapa». No edité esa parte porque es de la 1148. Hay que decidir si se reescribe como introducción de ID-1 o se mueve, y anclar U-N6.5 y EJ-N6.12 en `95c5fdd`, como pidió el constructor.
- Declaré sin uso en I1 `db/30-esquema.sh`, `db/esquema.sql`, `db/generar-esquema.sh` y `pruebas/sin-espera.yaml`. Sin borrar.
- El riesgo del constructor sigue en pie: los 4 archivos de EJ-N6.10 están fuera de `Integracion/` (`git status`: ` M`). Sin ellos, `id1-i1` no construye.

**Para las notas de `MR`.** El final de §5 dice que la deuda D8 «sigue abierta». Con `ID-1.D8.md` tiene que remitir a la errata 2.1.3. A `CDE` no le encontré nada que cambiar.

**Encendido:** ningún contenedor ni turno.
