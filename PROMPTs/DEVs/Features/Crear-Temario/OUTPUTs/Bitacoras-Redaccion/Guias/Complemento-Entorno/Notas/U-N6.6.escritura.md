Método: mesa de escritura (carta 019 §2.3; despacho 1150; carta 026 §3) · Fecha: 2026-12-09 · Voces: V-OPS, V-EDM, V-ACA, V-NOV

# U-N6.6 · Escritura

**Caracteres (`wc -m`):** apertura 5.601; T-N6.6.1 22.248; T-N6.6.2 20.713; total 48.562. Las dos secciones, dentro de 11.000–26.000 (carta 026, línea 13). Definiciones: 4 por sección.

**Lo que `PL` no resolvió:**
- El contraste de T-N6.6.1 (`docs-guard.yml`) no tiene id de ejemplo: va en la cabecera como «`docs-guard.yml` de Lab-Documentos (E, contraste)», sin EJ-.
- EJ-N6.15 sirve a las dos secciones: va como ejemplo base de la apertura (`PL` §4); `ci.sh` entero en T-N6.6.1 y `ci.yml` entero en T-N6.6.2 (línea 1).
- Parte 3 de T-N6.6.2: E1 a E6 en una sola fila «No aplica» (M8 por rango).

**V-NOV marcó:** «código de salida», «runner», «job», «check», «token», «SHA», «pipeline». Quedan definidos en su primer uso; «pipeline» se evitó en el texto propio (sólo en citas). `bash` se da por sabido, como en U-N6.5 (deuda del temario).

**Decisiones técnicas (se avisan):**
1. Prerrequisito U-N5.4, no «N5» (decisión 6 del despacho, E-CENT.1); el texto no menciona la errata.
2. GitHub Actions como «criterio de esta guía»: el Plan no nombra plataforma (`PA:L466`, «a confirmar»).
3. Se abrió hoy la lista de `actions/runner-images` y `Ubuntu2604-Readme.md`: `ubuntu-latest` = Ubuntu 26.04, imagen 20261129.15.1, Docker Server 29.4.2 y Docker Compose 5.1.3. Cierra el SIN VERIFICAR del ejecutor («que traiga Compose»). Queda SIN VERIFICAR que `ci.sh` dé lo mismo con Compose 5.1.3 (equipo: v5.8.1) hasta la corrida de la 1165.
4. Cuarto bloque de T-N6.6.1 (protección de rama, `GHF:L298-L301`): es lo que hace que «PR en rojo antes del merge» bloquee. Su efecto en el repo de guías va SIN VERIFICAR hasta la publicación.
5. Cita de Fowler abierta hoy en martinfowler.com (definición y la frase de Continuous Delivery). GitHub Docs: workflow-syntax (ubicación, `paths`, `continue-on-error`) y github-hosted-runners (VM nueva), abiertas hoy.
6. Runner propio: no se transcriben `docs-guard.yml:L60`, `LE ci.yml:L38-L40, L117-L119, L165-L167` ni `LD …/Anexos/workflows/ci.yml:L39, L41-L42, L77` (L41-L42 también nombran la máquina; el trazado §9 no los listaba). Los extractos de EJ-N6.13 son `L12-L22`, `L35-L37` y `L41-L59`; de EJ-N6.14, `L79-L92`.
7. Comparación de los resúmenes `ci-ok`: EJ-N6.13 acepta `skipped` (`L178`) y EJ-N6.14 no; va a la parte 4 y a una pregunta guía.
8. La orden de activación (`mkdir`/`cp` a `.github/workflows/`) sale del `README.md` de EJ-N6.15, no de `SALIDA.md`; se escribió con la corrida en GitHub marcada SIN VERIFICAR.
9. El trazado cita `GHF:L183-L197` para el escenario 03: eso es la tabla de escenarios; el texto usa las líneas del escenario (`L613-L622`) y de la preparación (`L223-L225`, `L298-L314`).

**Pendiente para la presidencia:** ninguna corrida nueva. La corrida en GitHub y la protección de `main`, con la publicación (1165).
