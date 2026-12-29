# 1714 · texto7 (guía 7, UICascaron v0.2.0)

Vie 18/12/2026, 14:58-15:40. RG: `construccion/2.2`, `51fe2c4`; al empezar, `status` = 6 `M` de SALIDA.md (1712). Respaldo: `scratchpad/rua-respaldo/1714/texto7/`. **HECHO.** Las rutas son relativas a `G7` (fuentes) y a `RG`.

## Cambios
- `U-N13.1:L26` versiones a v0.2.0 + qué corrió + la frase de la 0.3.0 (`ec645ce`: FcDesbloqueo, puente 2.1.0, no corrida); L32 `checkout v0.2.0`; L193, L264; L268 bloque = EJ-N13.1 §11.3; L303 rodeo chmod/bash (0.1.3/0.1.5 → 0.2.0). 7,7 %.
- `U-N13.2:L23` y L84 (§11.3). `U-N13.3:L24`, L579, L581 (108 comprobaciones, puente 2/3), bloque `v0.2.0`, fila de la tabla, puntos clave. 3,4 %.
- `U-N13.4:L20`; L267-L284: la declaración de v0.2.0 (`requires` auth.session, `>=2.0.0 <3.0.0`); L326 aviso P12 con 0.2.0; L428 puente-2. 6,4 %.
- `U-N13.5:L23`; L143 rodeo; L269 + bloque §7.3 de EJ-N13.6 (L309); L499. EJ-N13.7 sigue con la 0.1.5. 4,3 %.
- `U-N13.6` (N34), 14 %: L21; L357; L884; T-N13.6.5: L996, dueño `api:` (IngresoApi.cs:L77 en `252f9ca`), L1021 «¿Por dónde ingresa?» (Api en práctica, apartamiento RFC 8252 §5), L1027 «OIDC, en teoría» (ADR-0002 `482d621` PR #25, PR #28 `252f9ca`; ROPC y Keycloak como historia), L1057 el ingreso por curl (bloque = EJ-N13.9 §8.1, anclas §8.1-§8.3), L1073 teléfono SIN VERIFICAR + desbloqueo 0.2.0 (L70, L194-L198) + frase 0.3.0 (07-Red L67-L68, L73, L210; Demo/README L505), preguntas, criterios, puntos clave, lista y fuentes.
- `U-N13.7:L23`, L84 bloque = EJ-N13.10 §10.3 + cifras, L99, L124 cortes, L485, L539.
- Ejemplos/07-Movil, README: EJ-N13.1, .3, .6, .9 (sección del ingreso), .10 y .14. EJ-N13.7 sin tocar.
- `RG/CHANGELOG.md:L14` entrada «Guía 7».
- `G7/Plantillas/` (las dos), revisadas y sin cambio (agregado por la corrección): citan `e63fe48` (01- §7 L226-L240, 02- §7 L258-L270), que no se mueve; ese texto es igual en `v0.2.0` (01- L226-L240; 02- L298-L310, por `diff`), y lo del puente es genérico (`<piso> <<mayor siguiente>.0.0`), sin número de 1.x.

## SIN VERIFICAR con la 0.2.0
Teléfono y emulador (RUA-3: BLOQUEO dos veces, sin capturas): EJ-N13.7, las capturas de EJ-N13.9, el ingreso en el teléfono y el desbloqueo con `Api`; `Oidc`; GitHub Packages; las capturas de EJ-N13.3; un receptor propio con el token de `Api` (EJ-N13.14).

## Para la presidencia
- LG-07 sin tocar: su artefacto dice «(e63fe48)» y la JSON es la de ese commit, así que cambiar sólo el literal la dejaría inconsistente. Propuesta para el armado: la declaración de v0.2.0, y la línea de T-N13.6.5 («se desbloquea con la seguridad del teléfono»), falsa con `Api` en la 0.2.0.
- Fuera de lo mío: `ART:L1327, L1338`; los comentarios «v0.1.5» de `Ejemplos/07-Movil/Directory.Packages.props` (L5, L17, L24, L26) y `Hallazgos.Receptor.csproj:L20`.
- U-N13.2 L264-L297 (manifiesto de `v0.1.3`, auth.session) queda: es salida de esa etiqueta y no dice «opcional».
- U-N13.1 cambia el 7,7 %; el tope es 12.
