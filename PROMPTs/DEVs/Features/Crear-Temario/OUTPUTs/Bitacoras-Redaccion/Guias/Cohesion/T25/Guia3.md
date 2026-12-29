# T25 · guia3 · U-N7.8 y la plantilla del traspaso

Inicio 2026-12-21 19:26. Rama `construccion/2.8`, HEAD `532e643`, `status --porcelain` vacío.

## Hecho
- `03-Desarrollo-Tradicional/U-N7.8.md` (31,8 kB): apertura y T-N7.8.1 (esencial), T-N7.8.2 y T-N7.8.3 (complementarios), con las siete partes de tema; remite a EJ-N7.11 por su carpeta.
- `Plantillas/Plantilla-Traspaso.md`: encabezado, quién llena, revisa y firma; siete partes con qué va, pregunta y renglón de ejemplo; vínculos relativos (se copia sin resolver anclas).
- `00-Como-Leer.md`: fila 9 de la tabla, «Un capítulo fuera de la lámina», la plantilla en 0.2, la tarea 9 en 0.4, RL-8. `00-Frontmatter.md`: 0.7.0, 2026-12-21, traces U-N7.8 y T-N7.8.1–3.
- `armar.py`: AGREGADOS `'03-Desarrollo-Tradicional': ['U-N7.8']` (capítulo 9, después de G3-Pruebas). `armar.py --seco`: rc 0, 28 documentos, 0 ids repetidos; 2 remisiones sin destino, ambas `t-n1-7-4` (la escribe la parte de T-N1.7.4).
- CHANGELOG: creé la sección `cl-0-7-0` con mi viñeta.
- Respaldos en el scratchpad, `t25-respaldo/guia3/`.

## Para revisar (hallazgos)
1. **EJ-N7.11 ya existe** en la guía 3: la Scrum Guide en PDF (E), en T-N7.1.x y U-N7.6. El encargo lo reutiliza para el traspaso; lo usé así (con su carpeta, para que no se confunda), pero el id queda duplicado. Propuesta: renumerar el traspaso (p. ej. EJ-N7.12) en las dos partes a la vez.
2. **HC-9 en I5:** la etiqueta `id1-i5` (e06c32b) ya trae la corrección (bb0be81, 05:41) de la prueba del recorrido que falló en la corrida de las 01:01. Hoy, en la etiqueta, las 309 pruebas pasan y el informe sale con 1 por HC-7.3 sin caso y HC-8.3, HC-9.1 y RNF-M.1 parciales. Lo escribí así («falló en la primera corrida, se declaró y se corrigió después; HC-9.1 sigue parcial»), no como «falla en la etiqueta».
3. Fuentes nuevas (R3, dos independientes, abiertas): Fowler, *Architecture Decision Record*, y GDS Way, *Architecture decisions* (ADR aceptado no se edita: se reemplaza).
4. El temario (cuentas de unidades y temas 2.5) y la lámina no los toqué.
5. Para el barrido V2, la lista pasó unos segundos por un archivo en /dev/shm, que se borró enseguida: 0 coincidencias en mis cuatro archivos.
