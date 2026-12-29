Método: mesa de escritura (carta 019 §2.3; despacho 1144) · Fecha: 2026-12-09 · Voces: V-NET, V-EDM, V-ACA, V-NOV

# U-N1.4 · Escritura (cap. 8)

**Caracteres (`wc -m`):** apertura 3.389; T-N1.4.1 20.369; T-N1.4.2 10.124; T-N1.4.3 10.593; T-N1.4.4 9.320 (con la corrección posterior, ±100). Total 53.795, 2,2 veces los 24.000 de TR §3. T-N1.4.1 lleva completos los cinco archivos de `Domain` de EJ-N1.12 (M4).

**Lo que PL no resolvió:**
1. Un ejemplo AC ya construido no tiene rótulo de estado en PL: uso «AC, con `SALIDA.md`», como la 1143.
2. «Ejemplo base» (PL §4) para EJ-N1.12: lo presento en la apertura y el código va en T-N1.4.1, parte 4. PL no dice dónde va el código del ejemplo base.
3. Las pruebas de EJ-N1.12 también se escriben a mano, pero no las copio: se copian de la carpeta y se enseñan en T-N1.5.3 y U-N5.2. Sí copio `Intento.cs`.
4. Las anclas del Plan de Trabajo van en línea, con el nombre del archivo (`01_PLAN-CUERPO.md:L178`), y no entran en «Fuentes», que lista sólo lo público (carta 019 §5).

**V-NOV marcó:**
- «Invariante» frente a «obligatorio»: queda la fila «Código» de §4.3 y una frase explícita en T-N1.4.3.
- `decimal` frente a `double`: el piloto usó `double`; se explica con cita de Microsoft Learn.
- Los códigos `CS1729` y `CS0200` con «read only» extrañan: se explica cómo leerlos.
- `try`/`catch` y excepción no tienen dueño en T-N1.0.1: van «se da por sabido» (deuda del temario, M10).

**Decisiones técnicas que se avisan:**
1. El invariante del tramo se define en T-N1.4.1 con una pregunta propia (sin el término), y T-N1.4.3 usa la pregunta de `ART` para aplicarlo al código. Así no repito el concepto.
2. T-N1.4.3 cita la salida de EJ-N2.7 (2.ª parte, pasos 12 y 17: el SQL y 23514). Lo hago como ejemplo de otra sección, con remisión a T-N2.1.4. El destino antes del origen escrito por SQL no se corrió: va SIN VERIFICAR, deducido del script y de `CDE` §8.
3. No escribo el 22003 de la sonda sobre EJ-N3.16 como resultado, porque no hay salida capturada en `RG/`. Uso la documentación de PostgreSQL 18 (*Numeric Types*, cita literal, 2026-12-09).
4. T-N1.4.4: los ejemplos lanzan, y lo rotulo «criterio de esta guía». Las cuatro preguntas de `ARQ` §3.8 dan un sí claro y uno a medias. La variante que devuelve un resultado se cita desde Lab-Documentos (V06, SDK 10.0.400), sin id de ejemplo. Interpreto la «variante de fábrica» de `ART` como esa variante.
5. EJ-N1.4 va como E con el SDK 10.0.400 y la fecha de la captura, como contraste del mismo `CS0200`.
6. El sistema de referencia no se nombra: sólo «comportamiento, no requisito» (`CDE` §8). `S:03_DOMINIO` no se cita.
7. No hay equivalencias con Spring ni con React: el tema no las pide, y una sobre `@Entity` de JPA pedía una fuente que no abrí.

**Para la presidencia:** `CDE` §8 todavía dice que la precisión que excede es SIN VERIFICAR; Cadena.revision-3 la midió. Sin BLOQUEO.
