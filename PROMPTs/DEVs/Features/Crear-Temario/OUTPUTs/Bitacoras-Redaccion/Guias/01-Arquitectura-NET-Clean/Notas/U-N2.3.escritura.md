# U-N2.3 · Escritura (fase 1145, cap. 19)

2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1145). Voces: V-NET, V-EDM, V-ACA, V-NOV (`TR` §1).

**Caracteres (`wc -m`):** apertura 3.331; T-N2.3.1 22.634; T-N2.3.2 11.829; T-N2.3.3 12.860; T-N2.3.4 7.757. Total 58.411, 2,4 × los 24.000 de `TR` §3 (M13; no se recortó). T-N2.3.1 pesa por el código escrito a mano (M4) y las salidas de EJ-N2.8.

**Lo que PL 0.4 no resolvió:**
- Revisión de RG de un ejemplo sin commit (EJ-N2.8, EJ-N2.13): «revisión pendiente: se fija con el commit que versione la carpeta», como otros capítulos. La presidencia la pone al cerrar.
- Herramienta usada antes de su capítulo (`dotnet ef`, T-N2.8.1): prerrequisito invertido de §4 aplicado a una herramienta.
- Tema opcional sin ejemplo con boceto (T-N2.3.4): «Ejemplos: ninguno» y el boceto ILUSTRATIVO, no corrido, en la parte 4.

**V-NOV marcó y quedó:** «instantánea» sin vecino claro → bloque propio en la parte 2 con «qué no es: la migración»; «idempotente» → se define por lo que hace (aplicar dos veces sin cambiar nada) con la salida del paso 18; 23514 y 42P07 sueltos → siempre con su mensaje; el mermaid del ciclo en T-N2.3.1. Queda declarado: `DO $EF$` del script no se explica (PL/pgSQL fuera del alcance).

**Decisiones técnicas que se avisan:**
1. `ESQ` y `EFL` (privados) no se nombran. De `EFL`: instantánea que no se edita, rechazo de migrar al arrancar, número de esquema y clase de reversión, como «criterio de esta guía». El contraste de `ESQ` §5.1 queda como cabecera ILUSTRATIVA «-- Reversion: …», sin SQL Server ni `sqlcmd`.
2. MS-APL y MS-MIG releídas el 2026-12-09 (`updated_at` 2026-08-11), con cita literal. La de migrar al arrancar cambió desde el núcleo: Microsoft lo admite con condiciones («A separate migration deployment step is still preferred…»). El texto lo dice así, junto con el matiz de LD (L166, «instancia única»).
3. Equivalencia con Spring: Spring Boot 4.2.0, *Database Initialization*, «It is recommended to use a single mechanism for schema generation» (consultada el 2026-12-09). R5: «spring boot database initialization ddl-auto flyway».
4. H12 (`Cadena.revision.md`): el conversor que vuelve a validar el código al leer va como límite SIN VERIFICAR en T-N2.3.1, parte 6. La instantánea de EJ-N2.8 la comparé con `diff` contra la de EJ-N2.7 (con el prefijo de proyecto normalizado): es idéntica. El texto dice «comparada en la misma copia del repositorio» y no habla de huella.
5. `Caso-De-Estudio.md` §4.3 pone `Pavimentada` / `Ripio` como ejemplo de superficie, pero el catálogo (§5.2) y el código dicen `NoPavimentada`. Seguí el catálogo. Va a la coordinación del caso.
6. Las líneas de LD se citan por número tras verificarlas: L162 (leer), L164 (cuándo se aplican), L166 (al arranque); `Deployment-Guide.md:L198`.
7. Marca de T-N2.3.2: «complementario (la etapa del producto en que se vuelve obligatorio: SIN VERIFICAR)», que traduce «fase SIN VERIFICAR» sin nombrar la convención privada.

Sin BLOQUEO.
