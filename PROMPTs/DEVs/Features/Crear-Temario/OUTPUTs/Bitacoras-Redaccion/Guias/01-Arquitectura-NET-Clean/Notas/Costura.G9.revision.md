Método: revisor de costura (carta 027 §2.2), fase 1234, G9 (U-N3.5, U-N3.6, U-N3.7, U-N4.2) · 2026-12-09

# Costura G9 · revisión

**Veredicto: CONFORME.** Quedan tres puntos que decide la presidencia (abajo). `docker ps --filter name=guias-`: no hay nada encendido.

**Remisiones (lista 1214), con Edit y sólo en esas líneas:**
- U-N3.7, L4 y L86: EJ-N3.7 pasa a «Ext pendiente».
- U-N3.5, L563: la marca de T-N3.5.3 queda partida, como en U-N3.3 L596 («la cadena de conexión, esencial (`PA:L262`); la clase de opciones de la clave de firma, sin fuente en el Plan»).
- El digest de PostGIS (el de G5, igual en las tres `SALIDA.md`) se sumó a las precondiciones de U-N3.5 (L21) y de U-N4.2 (L22), con la forma de U-N4.5. U-N3.6 L24 ya remite a los digests de la `SALIDA.md`. `<rev>` (U-N3.5 L25, U-N3.6 L24) y «revisión pendiente del commit» (U-N4.2 L24) se completan al hacer el commit.
- La pregunta para `ART:L826` (H6) va como errata a la 2.1.3. No se edita.

Las remisiones por id de los cuatro capítulos apuntan a anclas que existen. Las que van a otras guías (`t-n6-1-3`, `u-n7-3`, `t-n13-*`…) llevan `<!-- etapa 6 -->`.

| Pendiente | Estado |
| --- | --- |
| U-N3.5 H1 | Hecho. Contradice el texto. `SALIDA.md` 7.1b, L24 y L696 dicen lo mismo |
| U-N3.5 H7 | Hecho (corrida 2) |
| U-N3.6 H1 | Hecho. En la migración, `Bacheos` sólo para `tramos_aplicacion` (L71). El SQL del capítulo es igual al paso 3 |
| U-N3.6 H3 | Hecho: 194 de 197 (7b). Sin SIN VERIFICAR |
| Prueba de autor H2 (EJ-N3.15) | Hecho. EJ-N2.11 es de G5 |
| U-N4.2 H1, H5, H9, H12 | Hechos en EJ-N4.10. El porqué de H9 sigue como inferencia, declarado |
| U-N3.7 | Sin corridas. Remisión hecha (arriba) |

**Marcas.** No quedan «pendiente de corrida», «ola», `<!-- presidencia -->` ni comentarios a la presidencia. Los comentarios HTML son todos `<!-- etapa 6 -->`.

**Código** (script contra `RG/` de las 10:4x): son 20 bloques con ruta o con archivo nombrado en el texto, y todos son iguales. Los 4 `diff` (3 de U-N3.6, regenerados con `diff -u`, y el de U-N4.2, con las 12 líneas contra EJ-N4.19) también son iguales. Las capturas coinciden con `SALIDA.md`, salvo los «(…)» de los recortes declarados.

**Bitácora en `RG/`** (`grep` en EJ-N3.14, EJ-N3.15 y EJ-N4.10): nada.

**Para la presidencia.**
1. **U-N3.5 H1, el código:** tapar `AdministradorInicial` en las fábricas o validar antes de `PrimerAdministrador`.
2. **El 422 con campo:** U-N4.2 enseña `errors`, y EJ-N4.11 y EJ-N4.20 usan `Extensions["dato"]`. Sigue la marca de U-N4.3 L1634 (G10). Hay que unificarlo antes de la cohesión.
3. **EJ-N3.7:** según la 1214, si sale de la guía «el texto ya no depende». En U-N3.7 sí depende: «Dónde cae EJ-N3.7» (L72-L86) y la pregunta de L92. Si sale, salen esas partes.

Avisos del ejecutor que no son de G9: U-N2.5 L466 (G5) y `AltaDeTramo.razor` sin H5 ni H9 en EJ-N4.12 a EJ-N4.14. Del host sólo leí `docker ps --filter name=guias-`.
