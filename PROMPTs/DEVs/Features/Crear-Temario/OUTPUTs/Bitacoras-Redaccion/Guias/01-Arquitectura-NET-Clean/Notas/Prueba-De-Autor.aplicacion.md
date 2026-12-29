# Fase 1215 · pieza 3, la prueba de autor en U-N2.5 y U-N3.6 · aplicación

Sólo sobre los bloques marcados (despacho 1215), con Edit. U-N3.6 no se tocó: su bloque (L680) pasó la revisión sin cambios.

**Aplicados (en el bloque, U-N2.5).**
- **H1 (P1):** el paso trae sus órdenes (carta 026, línea 11): `dotnet tool restore`, `dotnet build EJ-N3.15-Autor-Sin-Suplantacion.slnx` y el `export ConnectionStrings__TramosPruebas=…`, antes del `dotnet test … --no-build`, tomados de `SALIDA.md` («Contenedores» L23, paso 1 L67 sin `-v q -nologo`, paso 5 L232). Los dos `docker run` van por remisión a T-N3.6.1, parte 4, «Cómo se corre» (versión y entorno una vez por capítulo, línea 6), que los trae enteros (U-N3.6 L471-L478).
- **H5 (P3):** «el ingreso y los niveles de EJ-N3.11 ([U-N3.3] y [U-N3.4])»; verificado: EJ-N3.9 es el base de U-N3.3, EJ-N3.11 el de U-N3.4, y `SALIDA.md` L3 dice que EJ-N3.15 parte de EJ-N3.11.
- **H6 (P3):** cabecera de T-N2.5.1 con la forma de la plantilla, «Ejemplos que no son del tema»: «EJ-N3.15 (E: ver [T-N3.6.1]; la parte 4 cita su prueba de autor con identidad)».
- **H7 (P3):** L21 en una frase y sin fecha; la cabecera, sin fecha. La fecha y la `SALIDA.md` quedan sólo en el bloque de la parte 4. L82 ya no tenía fecha y no cambia.
- **H8 (P3):** ruta y «revisión `<rev>`<!-- etapa 6 -->» en el bloque, como U-N3.6 L24 (la revisión local es 73a6603; se fija al publicar).
- **H9 (P3, opcional):** se nombra la tercera prueba que falla en el paso 7, `Ni_el_pedido_de_alta_ni_el_Command_tienen_un_campo_de_autor` (verificado en `SALIDA.md` L460: 3 fallan de 6).

**No aplicados (fuera del bloque; el despacho limita al aplicador a la marca).**
- **H2 (P1, `RG/`):** los README de EJ-N2.11 L32 y EJ-N3.15 L52 contradicen el capítulo. Es de la presidencia, antes del commit de `RG/`.
- **H3 (P2):** U-N2.5 L17, «y al final la prueba de autor por vía (aquí)», ya no es cierto. A la presidencia o a la 1234.
- **H4 (P2):** T-N2.5.1, parte 7, no lista EJ-N3.15 en «Fuentes». A la presidencia o a la 1234.
- **H10 (P3):** pista de la segunda pregunta guía de T-N2.5.1 (línea 10). Para la 1234, con la dirección de la revisión.
- **H11 (P3):** `[U-N4.3](#u-n4-3)` sin `<!-- etapa 6 -->` en U-N3.6 L680 (preexistente). Para la 1234.

Ningún hallazgo pide una corrida nueva. `grep -i "ola 3"` da 0 en los dos archivos.

**Caracteres finales (wc -m).** U-N2.5: apertura 6.243 (antes 6.319); T-N2.5.1 44.575 (antes de la aplicación ≈ 44.131; +1 %); T-N2.5.2 13.904 (sin cambio). U-N3.6: T-N3.6.1 51.255 y T-N3.6.2 14.307 (sin cambio). Alarma (línea 13): T-N2.5.1 y T-N3.6.1 pasan de 30.000 desde antes de la fase; T-N2.5.1 ya está en la propuesta de la errata 2.1.3 (carta 026 §2). Lo sumado son las tres órdenes que pide la línea 11.
