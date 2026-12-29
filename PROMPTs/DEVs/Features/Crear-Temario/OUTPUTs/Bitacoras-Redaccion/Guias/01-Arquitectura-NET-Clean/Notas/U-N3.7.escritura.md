Fecha: 2026-12-09 · Quién: mesa de escritura de U-N3.7 (cap. 33, fase 1214) · Voces: V-NET con V-WEB, V-EDM, V-ACA, V-NOV (`TR` §1)

# U-N3.7 · notas de escritura

**Caracteres** (`wc -m`, por bloque): apertura 2.206; criterio y glosario 2.074; mapa (mermaid) 988; tabla y párrafo de familia 7.515; EJ-N3.7 1.750; preguntas 883; calidad y puntos clave 1.625; fuentes 1.358. Total 18.399 contra 4.000 de `TR` §3 (ocho filas de cinco columnas con cita; carta 019 §5, «el largo»).

**Lo que `PL` 0.4 no resolvió.** No hay forma para una unidad sin temas. Se siguió la de U-N1.8 (cap. 13), que ya la pidió para `PL` 0.5: apertura de §4, «Temas: ninguno», bloques con rótulo en negrita sin `###`, sin las siete partes, fuentes al final.

**V-NOV.** (1) Credencial, token de acceso, emisor, servidor de recursos, cliente, proveedor de identidad, SSO, certificado y delegar: una frase cada uno, al glosario. (2) Citas en inglés cortas, con la idea antes en castellano. (3) Se evitó «arquitectura B» de `AUTH`/`N3`: choca con las letras A, B y C del marco (`MR` §4) y `AUTH` no es fuente pública.

**Decisiones técnicas (se avisan).**
- **EJ-N3.7 sin revisión publicada** (aviso del ejecutor, verificado: `git ls-tree origin/main Guides/RestAPI` vacío en `19fa5b9`). Se cita «E, sin revisión publicada», sin enlace; lo que dice de las tres piezas y de la clave compartida (comparada sin imprimirla) va SIN VERIFICAR para el lector. `REST:L717-L725` está en la misma carpeta: no se cita. Choca con G2 (ruta y revisión). **Pendiente de la presidencia**, junto con EJ-N3.1 y EJ-N3.4 (U-N3.1, U-N3.2): esperar la publicación o retirarlo. Coherencia con U-N3.3: la cabecera remite a T-N3.3.2 como primera descripción; si U-N3.3 lo re-rotula, hay que alinear esta cabecera.
- Las ocho filas son las del objetivo de `ART:L803`; Zero Trust, multi-tenancy y token exchange (`DET:L28`) quedan fuera.
- «Frase del Plan que haría falta»: salvo MAUI (`PC:L231`) y mTLS (`TAUTH` L115), son criterio de esta guía, rotulado.
- BFF: el panel Interactive Server «ya tiene la forma» es criterio de esta guía, apoyado en `PC:L231` y `TEM-CONSUMO` L123; el «BFF» de diseño de APIs se nombra sólo como vecino.
- La fila de servicio a servicio y la de API key se atan a HC-7 y HC-8 (el autor se perdería): la trampa del caso.
- Plan de Trabajo citado por ancla (`PC:L177`, `L178`, `L231`, `L232`), sin listarlo en Fuentes (privado; carta 019 §5). No se cita `IDEA`.
- Equivalencias: sólo React, en la fila BFF.
- La lámina (`N` §8, ítem 6) no es de este rol.

**R1, R3 y R5.** Una búsqueda y tres páginas abiertas: RFC 6749 (Abstract, §1.1, §4.4), OpenID Connect Core 1.0 errata 2 (Abstract) y RFC 10017 (§6.1, BCP 212, agosto de 2026). Las citas son literales de esas páginas; sin autor del RFC 6749, que no se leyó. Banco de consultas: «draft-ietf-oauth-browser-based-apps Backend For Frontend BFF latest version» (llevó al RFC 10017).

**Sin cómputo y sin `SALIDA.md`:** coincide con `U-N3.7.ejecucion.md`.
