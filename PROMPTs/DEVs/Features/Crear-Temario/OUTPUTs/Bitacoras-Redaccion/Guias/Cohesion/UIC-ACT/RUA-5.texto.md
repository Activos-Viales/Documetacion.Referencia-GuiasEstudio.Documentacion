# RUA-5 · Revisión del texto (1715, revision-texto)

Vie 18/12/2026, 15:24-15:31. Sólo lectura. RG `construccion/2.2`, HEAD `2a2d099`, status vacío; diff contra `51fe2c4`: 17 archivos, +972 −94. `AM` = guía 7 armada; `EJ` = `Ejemplos/07-Movil`; la fuente, con `git show` en el clon de UICascaron. **Veredicto: NO CONFORME** (1 P0, 3 P1, 3 P2, 5 P3).

## Hallazgos

1. **P0 (por lectura, sin correr) · La compuerta del lector ya no da verde.** `AM:L4958-L4964` = `EJ/EJ-N13.10-Compuerta/SALIDA.md` §10.3: clonar, `checkout v0.2.0`, `scripts/ci-local.sh --hasta 4`. El paso 0 toma la base de `origin/main` (`Demo/scripts/ci-local.sh:L99` @ v0.2.0), y la corrida valió porque `origin/main` era la etiqueta (§10.1). Desde las 13:50, `origin/main` = `ec645ce` (0.3.0, `contrato.json` 2.1.0). Base 2.1.0 contra código 2.0.0 cae en «la versión del puente bajó … nunca baja (P7)» (`Demo/tests/UICascaron.Gate.Tests/Contrato/ClasificadorDeCambios.cs:L100`): el caso verde daría rojo, y el rojo provocado, otro mensaje. Dirección: `FC_BASE_REF=v0.2.0` en las órdenes (`ci-local.sh:L17`), corrido en un clon de hoy; si no se corre, SIN VERIFICAR.
2. **P1 · «La 0.2.0 suma un aviso de `publicar`» es falso.** `AM:L377` y `EJ/EJ-N13.1-Compilar/SALIDA.md:L943` («con la 0.1.5 no estaba»). El mismo archivo trae el aviso P12 en L831 (§10, 0.1.5) y L594 (§9, 0.1.3); `AM:L2647` lo muestra con la 0.1.2 y `AM:L2654` dice «el mismo aviso». Dirección: quitar la frase en los dos lugares.
3. **P1 · Quedan dos «0.1.5 … la versión que instala el lector».** `EJ/EJ-N13.1-Compilar/README.md:L6` y `EJ/EJ-N13.14-Envio-A-La-API/README.md:L37` (grep de «la versión que instala el lector» sin «0.2.0» cerca). El grep literal de §7 da 0 porque en el medio van la etiqueta y el commit. Dirección: corregir las dos y buscar con `0\.1\.5.{0,40}la versión que instala`.
4. **P1 (declarado) · La lámina y el temario contradicen el capítulo.** `LG-07.def.json:L501` y `00-Temario/README.md:L487` dicen «se desbloquea con la seguridad del teléfono»; el temario, además, «ROPC sólo vale con el emisor de ensayo»; L324, L338 y L350 de la lámina y L476 del temario siguen con `auth.session` opcional y `e63fe48`. `AM:L4748` dice lo contrario con `Api`. §7 pedía «LG-07 regenerada». Texto7 y TextoC lo dejan como pendiente: lo decide la presidencia (y el PO, las dos filas) antes de publicar.
5. **P2 · «El mismo 401 si lo que está mal es el usuario» no corrió.** `AM:L4746` y L4815 lo anclan en §8.1 y §8.3 de EJ-N13.9, que no tiene ese paso: los dos «credenciales rechazadas» son por la clave. Es cierto por la fuente (`Demo/tools/UICascaron.Receptor/IngresoApi/IngresoApiDelReceptor.cs:L61` @ v0.2.0). Dirección: citar la fuente o sumar el paso.
6. **P2 · EJ-N13.14 «corrió con la 0.2.0».** `AM:L95`, L3696, L4032 y `CHANGELOG.md:L14`. La «Cuarta corrida» (`SALIDA.md:L605-L609`) no usa nada de UICascaron: comprueba que las versiones no cambian (repetí el `git diff --stat`: vacío) y repite sus 10 pruebas. Dirección: «volvió a correr, sin cambio de versiones».
7. **P2 · `::0.2.0` da aviso de desuso.** `AM:L344` y L3215; `SALIDA.md` §11.6 de EJ-N13.1: «"::" está en desuso en favor del símbolo de "@"». §7 pedía `@0.2.0`. Dirección: una línea que lo avise, o `@` corrido.
8. **P3 ·** `AM:L95`: «Las dos se abren así» quedó detrás de la frase de la 0.3.0; las dos son `e63fe48` y `v0.2.0`.
9. **P3 ·** Texto7 da 14 % para U-N13.6 (motivo escrito: N34) y 7,7 % para U-N13.1 sin decir cómo mide; por renglones del armado dan 3,8 % y 4,3 % (7,8 % y 5,4 % por caracteres). Ninguno pasa 12.
10. **P3 ·** `EJ/EJ-N13.14-Envio-A-La-API/SALIDA.md:L607` dice que los comentarios «v0.1.5» de `Directory.Packages.props` quedan viejos; el commit `e0ed47a` los cambió, y Texto7 y Correccion dicen que no se tocaron.
11. **P3 ·** `EJ/EJ-N13.3-Contenido-Navegador/README.md:L6`: «publica las dos variantes»; con la 0.2.0 son tres (L11).
12. **P3 ·** El CHANGELOG no nombra el README de EJ-N13.7 ni los pendientes del hallazgo 4.

## Comprobado sin hallazgo

- Citas del capítulo de red @ v0.2.0 (L39-L42, L70, L95, L194-L198), `IngresoApi.cs:L77`, ADR-0002 @ `482d621` (L59, L92, L114-L117) y guía del framework @ `e63fe48` (L240-L241, L431): literales.
- Frases de la 0.3.0 (`AM:L95`, L4748) @ v0.3.0: 07-Red L67-L68, L73 y L210; `Demo/README.md:L505`; `versionado/puente.json` 2.1.0.
- La declaración de `AM:L2598-L2610` es la de v0.2.0, y la de 0.1.3 y 0.1.5, la que el texto dice; `publicar v1` la imprime (`SALIDA.md:L1055-L1056` de EJ-N13.1).
- `template.json:L110-L124` (acción posterior, no en Windows); `guion.sh` (L110, L267-L270, L280-L281, `-d`, 8099, `claves/tls`); targets L21 y L26; 300 s y 8 h (`SesionesDelReceptor.cs:L33-L34`); `no-store`; `api:`.
- Bloques de órdenes iguales a su SALIDA: EJ-N13.1 §11.3, EJ-N13.6 §7.3, EJ-N13.9 §8.1, EJ-N13.10 §10.3, EJ-N13.3 §10. Anclas: §11.2 (pasos 3, 4, 7, 8 y 9), §11.4, §11.5, §7.2, §7.4, §10.2.
- Lo que no corrió lleva su versión y SIN VERIFICAR: EJ-N13.7, el teléfono, `Oidc`, GitHub Packages, las capturas, el paso 6 de la compuerta. RUA-3: dos BLOQUEO, sin capturas; el texto no da nada del teléfono por corrido.
- Keycloak: 2 menciones, las dos como historia; `FC_OIDC_EMISOR`: 2, como corte. Plantillas: sin números del puente 1.x.
- N33: 0 enlaces nuevos a RestAPI (diff y `Guias/`), nada que pedir con `curl`; `ls-remote` de Lab-Documentos: `main` = `eced836`, sin `Guides/RestAPI`. N24: guía 5 sin cambio, 0 marcas, como §4.
- Forma: 275 títulos antes y después, sin altas ni bajas; fuentes y armado, con las mismas 80 «0.2.0» y 4 «0.3.0».
- V2 sobre lo agregado: 0 en las cinco clases. Las citas de RFC 8252, RFC 9700 y Spring ya estaban.
