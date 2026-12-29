Método: aplicador (carta 019 §2.5; despacho 1149) · 2026-12-09

# U-N5.7 · Aplicación

**Caracteres finales (`wc -m`).** Apertura 4.632 · T-N5.7.1 20.359 · T-N5.7.2 58.351 · T-N5.7.3 24.400 · archivo 107.742. `Plantillas/Plantilla-Plan-De-Pruebas.md` 4.020.

**Aplicados (12 de 12; ninguna corrida nueva).**
- H1 · P1: comentarios en `sesiones.psv` y `defectos.psv` (las filas imaginan el panel integrado; cómo se marca la sesión en dos paneles) y una frase en «Lo que este ejemplo no hace». Las filas no cambian.
- H2: §5 del guion alineado con PG:L70.
- H3: «§5» → «§3» en `sesiones.psv`.
- H4: fila de exclusión para RNF-02 y RNF-04 en el plan modelo. No di umbral a RNF-04: la guía no fija valores (T-N5.7.3).
- H5: rotulado «criterio de esta guía» en la parte 2 (quién firma), en C1 de T-N5.7.1 y en C1 de T-N5.7.3. Evidencia de la ausencia, en comentario de etapa 6: `grep -c -i "plan de prueba"` en todo `FPT` (HEAD `e8efd8c`) = 0; tarea 4 leída (L613-L631, entregable L629-L630); tarea 8 (L747-L776), buscando «rendimiento», «respuesta», «métrica» y «calidad»: sólo el título.
- H6: DEF-004 con fecha, origen y responsable ILUSTRATIVOS, en el comentario y en la prosa; que la vieron las pruebas (TC-502 en rojo con 201) lo comprobé en `SALIDA.md` de EJ-N5.9, paso 5. El origen no cambia: si cambiara, haría falta otra corrida.
- H7: los dos planes, nombrados.
- H8: C5 de E2 → «Ninguno» (`MR` §3: C5 es el estado de carga del dato).
- H9: «las ocho que enumera `SRS`», con «eficiencia de desempeño» como equivalente del rendimiento, también en la fila «Característica» del anexo. Comprobé `SRS`:L155 y L378 en `82b2fe1`. No puse la edición 2011: `SRS` no la dice, y la cita de Wikipedia no la abrí ([SIN VERIFICAR]).
- H10: la marca SIN VERIFICAR queda sólo en la parte 4 (tras el paso 4 de EJ-N5.14). «Lo que muestran los dos» se apoya ahora en lo que sí se corrió (pasos 2 y 3; paso 9 de EJ-N1.11), y la tabla del anexo remite a la parte 4. **Pendiente de corrida:** un paso 5 en EJ-N5.14 con una cadena que nombre `MovilidadUrbana.Web.Infrastructure` en `Application`.
- H11: «Sus exclusiones» en el «qué no es» del primer bloque.
- H12: «Fecha» en la cabecera del plan modelo; en la plantilla, «<perfil>».

**Para la presidencia.**
1. **Sincronizar `RG/` sin corrida** (sólo comentarios y prosa; `Archivos.cs`:L8 saltea las líneas `#`): en `EJ-N5.10-Usabilidad-Defectos/`, el §5 de `Guion-De-Usabilidad.md` (H2), los comentarios de `sesiones.psv` (H1 y H3) y el de `defectos.psv` (H1 y H6), con el mismo texto que los bloques del capítulo. No los toqué porque no son de mi rol. Hasta entonces, esos 3 bloques no coinciden con `RG/`.
2. H10: la corrida pendiente.
3. Edité la plantilla del capítulo (H12, una línea): es artefacto de esta mesa, no de otro capítulo.
