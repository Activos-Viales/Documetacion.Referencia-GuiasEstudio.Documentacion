Método: mesa de escritura (carta 019 §2.3; despacho 1144) · Fecha: 2026-12-09 · Voces: V-NET, V-EDM, V-ACA, V-NOV (`TR` §1)

# U-N1.6 · escritura

**Caracteres (`wc -m`):** apertura 2.173; T-N1.6.1 12.994; T-N1.6.2 13.407; T-N1.6.3 9.018; capítulo 37.592 (`TR` §3 estimaba 18 mil: 2,1×; código y salidas medidas incluidos).

**Lo que `PL` no resolvió:**
1. Ejemplo AC de otro capítulo ya construido: cabecera «EJ-N1.11 (AC, con su salida; ver T-N1.2.1)», mezcla de §5.1 (mismo ejemplo en dos secciones) y del estado. `PL` no prevé AC «ya con `SALIDA.md`».
2. Ids K-I.1/K-I.2 en la marca: `TR` los usa, el despacho prohíbe ids K- en `RG/`. Puse «decisión del temario, `ART` §4.4».
3. Captura existente de `LAB` (EJ-N1.6) en «Dónde»: seguí el piloto (`LAB/capturas/L23…`, revisión).
4. Recorte de salida: dos líneas de error con la ruta acortada en `…`, declarado en el texto.

**V-NOV** marcó: «metadato», «ensamblado», «solution folders», «cliente remoto», «loopback», «transitiva» y `typeof`: se definen en su primer uso. Pidió «¿y si compila y está mal?»: tabla y diagrama de T-N1.6.2. La pregunta guía de la referencia sin uso queda con pista, no con respuesta: el build con esa referencia no se corrió.

**Decisiones técnicas que se avisan:**
1. **EJ-N1.8, corrección a la nota del ejecutor:** `Application_SinInfrastructure` (L42-L44 en `1f02f40`) busca **texto** en los fuentes de `Application`, no tipos del ensamblado (sólo `Domain_SinDependenciasDeIa` mira tipos). El texto lo dice así.
2. «EF en Domain pone en rojo la prueba» (Cadena.1) no está corrido: va SIN VERIFICAR en la fila E2 de T-N1.6.2.
3. `DisableTransitiveProjectReferences`: sin página oficial de Microsoft hallada (búsqueda R5: «DisableTransitiveProjectReferences MSBuild property Microsoft Learn»; sólo issues y código del SDK). Va con `ARQ:L2407` y SIN VERIFICAR.
4. La tabla de referencias de T-N1.6.1 adapta `ARQ` §8.3 al caso (`Tramos.*`, Panel como cliente remoto). Infrastructure → Application (y Domain por transitividad), como el código de EJ-N1.11.
5. Lámina LG-01 (Panel → Application) contra el código (Panel → Contracts): el texto describe el código, como manda el despacho. La lámina no se nombra.
6. Panel → Contracts en los siete pasos: comprobado con `grep` de los `.csproj` del panel en `RG/Ejemplos/01-Clean/`.
7. El Plan se cita (`PA:L239`, `PC:L232`, `FPT:L623-L625`), según la carta 019 §5.
8. Sin equivalencia con Spring o React: los módulos son de Maven o Gradle, no de Spring.

**Para otros:** EJ-N1.11 se describe entero en T-N1.2.1 (cap. 5); aquí, pasos 2 a 8. Enlaces de etapa 6: U-N6.5, T-N5.7.3.

**G1/G2 (autocontrol):** siete partes en los tres temas; T-N1.6.2 sin pregunta propia, remite; siete escenarios por fila o agrupados; mermaid revisado a ojo (no renderizado: SIN VERIFICAR). Ninguna salida predicha: todo resultado sale de `SALIDA.md` de EJ-N1.11 o de L23; EJ-N1.8 sin resultado. Sin hosts, turnos ni conocimientos de la KB.
