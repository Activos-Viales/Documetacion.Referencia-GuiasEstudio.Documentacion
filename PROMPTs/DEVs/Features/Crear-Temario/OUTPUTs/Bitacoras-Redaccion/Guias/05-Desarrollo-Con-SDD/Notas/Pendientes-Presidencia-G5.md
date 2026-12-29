# Pendientes de la presidencia · guía 5, «SDD (Spec Kit)»

Cada punto dice quién lo toma: la **1328** (costuras: corridas y cambios en `RG/`) o la **1163** (cohesión). Fuente de cada punto: `Notas/U-N8.k.aplicacion.md`, `Cadena-1` a `Cadena-3.ejecucion.md` y `Verificacion-1153.md`.

## 1153 (U-N8.0 a U-N8.4, la cadena y el frontmatter), cerrada a las 20:23 del 9/12 · commit `a9d26fc`

Son 22 agentes y un run con la pausa de la regla 12 en medio: 1185,7 contra 1365, 0,87×. El verificador da CONFORME en los cinco puntos. La cadena: converge «Converged» en tres vueltas, la matriz de 28 criterios sin filas vacías, 118 pruebas y 18 mutantes, y EJ-N8.17 en verde y en rojo. `specify init` dejó los mismos 21 archivos que dibuja la LG-05E 1.3: la decisión 11 queda cerrada.

### Decisiones de la presidencia (20:2x)

1. **Los tres pendientes que dejó clarify** quedan como los mostró la corrida, porque es lo que pasó y es lo que se enseña: 400 o 422 para un código mal formado o una superficie fuera de catálogo, los motivos mixtos y la consulta por ruta. El capítulo dice cómo se resuelven según el caso: lo que no cumple la forma del contrato es 400, y lo que viola una regla es 422 (la frontera de U-N5.3). Lo comprueba la 1328.
2. **«turno» en `sesiones/SK-8-implement.txt` L362 no es un rastro de la bitácora.** Es un `grep` genérico del agente, y la sesión se copia sin redactar (compuerta R2). Los «turnos 7» de las `SALIDA.md` son turnos de Claude Code.
3. **El título de U-N8.1** queda como lo fija `TR5` 2.3 (H5: «El ciclo de Spec Kit»). La 1163 lo mira con su crítico.
4. **La salida de EJ-N8.4 (E)** va en `RG/Ejemplos/05-SDD/EJ-N8.4-<nombre>/SALIDA.md`, con su README, que apunta a Lab-Documentos en su revisión, como los E con salida de la guía 2. Si la ruta no está publicada, queda «Ext pendiente».
5. **La apertura de la guía 5** (`TR5` §2) no la escribió ninguna mesa. La arma la 1163 desde `TR5` §2, con la línea de qué es Spec Kit y una línea que nombra la guía 8 («Cómo trabaja un equipo con SDD está en la guía 8»). Es una excepción a «la cohesión no escribe»: el texto lo fija el trazado.

### Para la 1328 (corridas y `RG/`)

- **U-N8.0** (EJ-N8.18, `RG/02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`):
  - el mapa §1 a §4 y §7, con su corrida;
  - la clave del mapa §7, respuesta 5, y su guion (H2).
- **U-N8.1:**
  - la `SALIDA.md` de EJ-N8.4 donde dice la decisión 4, con `ls-tree -r --name-only 4510b22`;
  - `ej-n8-12.sh` aparte en `RG/` (H12);
  - el render del mermaid, que queda SIN VERIFICAR hasta la 1165.
- **U-N8.2:**
  - las órdenes de commit de cada paso en `SALIDA.md`;
  - SK-4 a SK-6 sobre la spec del pedido suelto, que se corren (con eso, la presidencia ajusta `TR5` §9.1.2);
  - opcional, clarify sin la instrucción sobre supuestos.
- **U-N8.3:**
  - la cuenta de 24 criterios en `SALIDA.md` §4 de EJ-N8.8;
  - «20 llamadas» en `SALIDA.md` §2 de EJ-N8.9.
- **U-N8.4:** los cuatro arreglos en `RG/` de su nota: las `SALIDA.md` de EJ-N8.17, EJ-N8.9 y EJ-N8.8, más `README.md` y `compose.e2e.yaml`.
- **Decisión 1:** el capítulo dice la regla de 400 y 422.
- **La cadena:**
  - la primera corrida de b dio 0 con la API caída (139). La causa queda SIN VERIFICAR, y el `README.md` de EJ-N8.17 lo dice;
  - el contenedor de Spec Kit corrió como root para instalar git. La `SALIDA.md` lo declara, y no se cambia.

### Para la 1163 (cohesión)

- **La apertura de la guía 5** (decisión 5).
- **`VIS`:** la fila de BMAD (U-N8.0).
- **El aviso de la guía 4** que se sacó del capítulo (U-N8.0, H12, cruce 5): va en las remisiones.
- **U-N8.2:**
  - la identificadora de T-N8.2.1 es de `ART`, y la mesa no la tocó;
  - «Lo trata U-N8.4» (la enmienda).
- **La copia de `Plantillas/`** (Spec, Plan y Tasks, con el aviso MIT) a `RG/Guias/05-…/` al armar.
- **El título de U-N8.1** (decisión 3).
