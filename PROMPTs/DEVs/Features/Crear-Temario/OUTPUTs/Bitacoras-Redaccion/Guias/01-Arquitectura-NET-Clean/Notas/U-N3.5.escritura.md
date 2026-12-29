# U-N3.5 · Escritura (fase 1214, cap. 31)

2026-12-09. Mesa de escritura (019 §2.3; despacho 1214). Voces: V-NET con V-WEB, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`):** apertura 5.252; T-N3.5.1 15.091; T-N3.5.2 31.140; T-N3.5.3 18.363; total 69.844 (`TR` §3: 18.000, SIN MEDIR → 3,9×). Sube por M4 (tres pruebas, la clase y el bloque de `Program.cs`, completos) y M5 (salidas de los pasos 1, 5, 6 y 7.1 a 7.5). Código y salidas copiados por script desde `RG/` (copia literal, por rango de líneas); cada recorte se declara en el texto. Secretos: sólo `‹tapada›` y `$CLAVE_BASE`; `guias` es la de la falla, ILUSTRATIVA.

**Lo que `PL` no resolvió:**
- Marca de T-N3.5.3: `ART` da «sin fuente hasta K-N1.a (JWT)», pero el ejemplo la construye con la cadena de conexión. Se usó marca partida: esencial (por la marca de la unidad) · clave de firma sin fuente. Lo confirma la presidencia.
- EJ-N3.13 no tiene forma: `REST` está sin versionar (`?? Guides/RestAPI/` en `19fa5b9`). Va como EJ-N3.7 en U-N3.3: «Ext pendiente; ruta y revisión A CONSTRUIR, al publicarse», descrito sin salida y SIN VERIFICAR; `REST` no se cita y la clave se escribe `SOLO-DESARROLLO-…`.
- Pistas en las preguntas guía: la carta 026 rige desde la 1215; se pusieron igual (no cambian la forma).

**V-NOV marcó y quedó:** «clon limpio» (definido); BOM (una frase, de `SALIDA.md`); por qué la cadena vacía en la prueba (comentario y pregunta guía); rc 134 (de `SALIDA.md`); por qué `ApiSinBase` (dicho); «otra computadora» = otro `HOME` (dicho).

**Decisiones técnicas que se avisan:**
1. El inventario de secretos suma el anillo de claves, con «puede fabricar una sesión» como criterio del ejemplo (no medido).
2. «Fabricar tokens válidos» se ancla en EJ-N3.6 (la prueba firma tokens con la clave y la API los acepta), no en `REST`.
3. Se dice que `OpcionesDeLaBase` sólo valida (nadie pide `IOptions<…>`; `AddInfrastructure` sigue con `GetConnectionString`), y que `BindConfiguration` no está en la página de Learn abierta: medido, no citado.
4. SIN VERIFICAR: el error sin `ValidateOnStart` (no medido); dónde guarda QGIS la contraseña (E3); la validación en Spring.
5. Fuera del repo de guías: `compose.yaml` y secretos de contenedor van a U-N6.5; `.gitignore` e historia, a T-N6.1.3 (remisión, sin repetir).
6. Spring: dos citas de Spring Boot 4.2.0. React: no.

**Fuentes abiertas (R3), 2026-12-09:** Learn *Safe storage of app secrets in development* (act. 2026-12-04); *Options pattern - .NET* (act. 2026-12-02); RFC 8725 §3.5; Spring Boot 4.2.0 *Externalized Configuration*.

**R5:** «ASP.NET Core user secrets ValidateOnStart options»; «Spring Boot externalized configuration environment variables»; «RFC 8725 key entropy HS256».

**G1 y G2, de la mesa:** siete partes en los tres temas; siete filas (juntas las «No aplica»); un mermaid; cabeceras con estado. Abierto: `<rev>` de EJ-N3.14 y EJ-N3.8 (sin commit en `RG/`) y el digest de PostGIS (SIN VERIFICAR en `SALIDA.md`).
