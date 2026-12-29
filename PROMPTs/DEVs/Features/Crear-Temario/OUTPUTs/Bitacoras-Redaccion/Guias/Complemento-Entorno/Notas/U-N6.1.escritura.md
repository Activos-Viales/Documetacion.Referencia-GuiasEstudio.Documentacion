Método: mesa de escritura (carta 019 §2.3), fase 1143 · 2026-12-09 · voces V-OPS, V-EDM, V-ACA, V-NOV (`TR` cabecera)

# U-N6.1 · Escritura

**Caracteres (`wc -m`):** apertura 1.527 · T-N6.1.1 9.950 · T-N6.1.2 10.504 · T-N6.1.3 9.753 · T-N6.1.4 10.389 · total 42.123. Supera la estimación de `TR` §3 (24.000 + 1.500, SIN MEDIR): pesan los archivos completos (M4) y las salidas citadas.

**Lo que `PL` no resolvió**
1. Un ejemplo para cuatro secciones: se describe entero en T-N6.1.1 y las demás escriben «ver T-N6.1.1» (ajuste 4 de `TR` §10).
2. Estado de un AC ya corrido: «AC, con `SALIDA.md`»; EJ-N6.1, «E: guía práctica, sin salida propia».
3. Cómo citar una fuente privada con texto: el Plan de Trabajo va como «el Plan de Trabajo de la PPS», con su texto entre comillas y sin ruta, como U-N6.3. Anclas (sólo aquí): `PA:L134`, L239, L269, L280, L342, L414, L418, L419, L421, L424; `PC:L341`. `N6` §4 da .NET en `A:L417`: está en L418, y PostgreSQL en L419.
4. «Revisión» de un ejemplo sin commit: «Dónde» da la ruta en `RG/` y la revisión `79d501f` de la corrida; el commit lo hace la presidencia.

**Lo que marcó V-NOV y cómo quedó**
- Clon, árbol de trabajo, índice, rama, integrar, PR, variable de entorno, código de salida, OSI, `.nuspec`, transitivo: definidos en su primer uso (para el glosario).
- «Hashes»: aviso de que cambian en cada corrida.
- `set -a`: explicado; PowerShell, SIN VERIFICAR.
- Instalar git y crear una cuenta de GitHub: «se da por sabido», deuda del temario (M10).
- `--no-ff` y `check-ignore -v`: explicados.

**Decisiones técnicas (se avisan)**
- T-N6.1.1 tiene tres bloques (repositorio, commit, historia): el primero usa literal la identificadora de `ART`; commit e historia llevan preguntas propias. Las de T-N6.1.2 a T-N6.1.4 también son las de `ART`; T-N6.1.4 suma dos bloques (autores, avisos).
- T-N6.1.2, «Qué no es»: GitFlow, con `GFE:L628-L629` como contexto y el Plan como motivo (K-N6.a).
- T-N6.1.3: nota de PowerShell SIN VERIFICAR; «revoke or rotate» de docs.github.com como dirección ante una clave commiteada.
- T-N6.1.4: MIT «criterio de esta guía» (el Plan pide sólo OSI). `AUTHORS.md` y `THIRD-PARTY-NOTICES.md`: nombres de criterio. La fila de la imagen de la base se remite a T-N6.2.2.
- `.env.example` en la parte 4 lleva el nombre del archivo en su primer comentario.
- Cierre metodológico «prueba exploratoria en rama sin integrar» en «¿Cuándo no aplica?» de T-N6.1.2.
- El hallazgo del ejecutor (EF Core 10.0.4 transitivo frente a 10.0.12 fijado) no entra: la sección dice sólo «la versión que resolvió el build» y remite a T-N1.7.3.
- Escenarios: E7 y E4 en las cuatro (fila de `TR` §3); E1 y E2, «No aplica como escenario propio».

**URL abiertas el 2026-12-09:** git-scm gitglossary, First-Time Git Setup, gitignore, git-merge; docs.github.com github-flow, about-pull-requests, about-protected-branches, removing-sensitive-data; opensource.org/license/mit.

**Pendiente:** el PR real de EJ-N6.3 (fase 1165).
