# ID-2 · Comparación, escritura (V-COO, V-NOV; 1158, punto 5)

9/12, sin cómputo: lectura, `git log`, `git rev-parse`, `grep` y `find`. Ningún contenedor ni sonda.

## Qué dejé (`wc -m`)

- `RG/Integracion/ID-2-…/Comparacion.md` (EJ-N8.10): 17.566. Tabla 1 (E1, B y C), tiempos de C por paso, ejes fijos y tabla 2 («C a mano» ↔ Spec Kit).
- `C-Con-SDD/README.md`: 11.093. `PdC-6-Dos-Metodos/README.md`: 6.475.
- Enlaces relativos: todos existen (`test -e`). Los de `B-Tradicional/README.md` a C y a la comparación ya resuelven.

## La medida (d. 2), con la asimetría declarada

- **C:** `Cadena-1` a `Cadena-3`. De SK-2 al converge 2: 3.651 s (checklist ∥ tasks una vez); 3.736 s sumándolos. Es el mismo 3.421 del alcance más specify y clarify 1. Init y constitución, 114 s; cambio de E2, 622 s. Las `SALIDA.md` de EJ-N8.5 a 8.7 traen la duración del agente (63, 87, 141): lo dice la tabla.
- **B:** las notas de la 1156 no traen duración de I2 (I1: «~5 min» de turnos). Uso sus horas, más dos datos de `RG/`, declarados: `git log --diff-filter=A` (EJ-N4.20 a las 09:11; EJ-N7.7 y 7.9 a las 15:23) y `SALIDA-I2.md` de ID-1 (corridas de 16:03 a 16:22). **Decisión técnica (aviso):** la tabla dice que en B el código precede a sus historias y tareas. Es la asimetría más fuerte y no estaba escrita.
- Defectos de B: los de la nota de I2 y los 6 MAL de PdC-6. Los de la construcción de EJ-N4.20 no se cuentan, y la tabla lo dice.
- Sin conclusión sobre velocidad; el orden, como pregunta al piloto (PP-3, sin nombrarlo en `RG/`).

## Ausencias, con su evidencia

- **Revisión firmada de C:** `grep -ril firmad` en `C-Con-SDD/` y en EJ-N8.9: sólo «token firmado» y plantillas. «En lo buscado no aparece».
- **`CLAUDE.md` y `.claude/agents/` en C:** `find`, nada.
- **Zonas en la spec 001:** `grep -i zona spec.md`, 0.

## Para la presidencia

1. **`id2c-i5` (`025baa0`)** sigue apuntando a «las sesiones de la spec 002», y i5 no se construyó (`ID-2C.004`). El README de C no la nombra: HC-9 va «A CONSTRUIR» en la línea de estado.
2. La tabla 2 es una correspondencia por archivos. `workflow.yml` está en C y no se usó; lo dice.
3. `constitution.md` de C conserva el comentario «borrador para revisión; se quita antes del commit». No es mío: es de la revisión.
4. Sin commit ni etiqueta. Comparacion y los dos README, sin seguimiento (`git status`: `??`).
