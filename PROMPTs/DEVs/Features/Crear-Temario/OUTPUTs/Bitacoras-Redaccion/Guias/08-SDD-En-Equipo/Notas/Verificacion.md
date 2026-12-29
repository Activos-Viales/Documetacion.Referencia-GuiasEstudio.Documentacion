Método: verificador de la guía, sin cómputo y sin corregir (carta 038 §3.3.2; despacho 1350 §6) · 2026-12-09T22:5x-03:00

# Verificación de la guía 8, «SDD en equipo»

**Veredicto: CONFORME,** con cuatro notas para la presidencia. Leído: U-N14.1 a U-N14.7, el frontmatter, las cuatro plantillas y `RG/Ejemplos/08-SDD-En-Equipo/` (24 archivos).

1. **Claves.** 168 claves distintas citadas (I2-, I3-, I4-, R- y GE-). Las 168 tienen fila en `IS/Fuentes.md` o `IS/Busquedas.md`.
2. **Citas literales.** 51 cotejadas contra la fuente abierta hoy, 0 fallas: 43 de los siete capítulos y 8 de planes en T-N14.6.4. Fuentes: GitHub Docs (API de artículos y, para los recuadros de planes, el HTML), el clon de Spec Kit `v1.4.9` (`37ab63b`) y diez páginas de terceros.
3. **Ausencias.** 100 líneas con una ausencia, todas acotadas («en lo leído», «en las fuentes leídas»). Ninguna dice «no existe» de una fuente. Llevan su búsqueda o lectura en la línea o en la sección (claves B y L), salvo la nota (a).
4. **La hipótesis** va como convención: 119 rótulos; T-N14.5.1 dice «Nadie la prescribe, en lo que se leyó» y «no está probada con un equipo». Ninguna frase la da por prescrita.
5. **Sólo GitHub.** «GitLab», 0. «Jira», una vez, en el título de una fuente de Atlassian rotulada «parte interesada» (U-N14.5:481); no se enseña.
6. **Privado y hosts.** En capítulos, plantillas y `RG/`: 0 hosts, 0 IP, 0 rutas del workspace, 0 tokens. `FPT` y las cartas, sólo en comentarios `<!-- etapa 6 -->`. En `RG/`, nada de la bitácora.
7. **Vista previa.** 26 líneas; con fecha (9/12/2026) donde se afirma. Sin fecha propia, sólo resúmenes y la nota (b).
8. **Remisiones.** 795 menciones; 44 ids de otras piezas (N6, N7, N8, N11), todos en sus trazados; los N14, en `Trazado.md`. 700 enlaces, ninguno roto; los que salen de la pieza llevan la marca de etapa 6.
9. **Guía 5.** Ningún archivo suyo cambió después de las 20:43; los cambios de 20:16 a 20:43 son de su costura (`Costura.G5-a.ejecutor.md`), y las mesas de la guía 8 escribieron desde las 20:44. LG-05 y LG-05E, sin cambios desde las 12:31. Límite: la carpeta no está en git; es por fechas, no por hash.
10. **T-N14.6.4.** No supone un plan. Tabla con privado gratuito, de pago, educativo y público, cada uno con su página (GE-F67 a GE-F69 y los recuadros de rulesets y code owners), y la revisión por convención cuando el plan no la impone.
11. **`docker ps --filter name=guias-g8`:** vacío (22:56), también con `-a`.

**Notas.**
- (a) U-N14.4:888 (T-N14.4.3): «ninguna fuente leída da el criterio» no trae términos ni clave de búsqueda; su alcance es la lista de la parte 7. P3.
- (b) U-N14.4:1064: «(vista previa)» en la lista de fuentes, sin fecha. P3.
- (c) EJ-N14.4 y EJ-N14.6 (b) no corrieron (BLOQUEO, turnos 1457 y 1462). Los capítulos y el frontmatter lo dicen y no muestran salida. Falta la corrida.
- (d) I4-G25: la URL de `Fuentes.md` redirige a `…/copilot-surfaces/copilot-on-github`, la que citan los capítulos.
