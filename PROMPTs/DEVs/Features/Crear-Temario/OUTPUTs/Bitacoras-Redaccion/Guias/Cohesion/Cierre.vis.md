Método: registrador del cierre de la cohesión (decisión D2; carta 037 §2) · Fecha: 2026-12-10 · Fuentes: `Critica.md` §5.2, `armado/verificar/salida/V2.json`

# Cierre: registro en `VIS`

## Lo que se sumó
`BR/Guias/Visibilidad-Fuentes.md`, 27 filas fechadas el 2026-12-10, con una fila por repo (el parser de `V2_privados.py`, L43-L51, toma la columna 3 entera como `owner/repo`). Las fuentes web dicen «sitio web (sin repo)» en esa columna y la URL va en la columna 2.
- Repos (`GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote …/HEAD`, carta 019 §2.1): bmad-code-org/BMAD-METHOD y los 17 que V2 daba como «fuera de VIS; responde sin credenciales». Los 18 responden y son públicos.
- Web (página abierta y leída): BMAD (docs.bmad-method.org), Kiro (3 páginas de kiro.dev, más el artículo de AWS del 2026-10-15 y el de dev.to), Uvik, Panaversity, MoureDev (por oEmbed; el video no se miró), Asana y Microsoft Learn.
- Microsoft Learn: se abrieron las dos URL más citadas. Las otras ~128 no se abrieron una por una; la fila lo dice y su contenido queda a cargo de V5.
- Diff: `Cohesion/diffs/cierre-registrador.diff`.

## No abiertas
Ninguna. Todas las fuentes de D2 y del `V2.json` abrieron el 2026-12-10, así que ningún aplicador tiene que marcar una cita como SIN VERIFICAR por este motivo.

## Fuera de mi rol
- V2 sigue en rojo por `Presentaciones/Presentacion-001/Guion.md` (L176, dos veces, y L186). La excepción la escribe el verificador (D13).
- No se corrió V2: es parte de la verificación V1 a V9 que el orden 3 de las decisiones ya prevé después del cierre. Por eso no se sumó ninguna fila a `Corridas-Pendientes.md`.
- No se tocaron `RG/`, `ART` ni los archivos protegidos. No hubo commit.
