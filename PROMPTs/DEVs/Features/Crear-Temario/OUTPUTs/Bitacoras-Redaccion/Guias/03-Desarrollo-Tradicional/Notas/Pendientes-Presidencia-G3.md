# Pendientes de la presidencia · guía 3 (desarrollo tradicional)

Lo que las mesas de la guía 3 dejaron para la presidencia. Cada punto dice quién lo toma: la **1328** (costuras: corridas y cambios en `RG/`), la **1163** (cohesión) o la **1165** (lo que se captura con la publicación). Fuente de cada punto: `Notas/<capítulo>.aplicacion.md` y `Verificacion-Fase.md`.

## 1151 (U-N7.1 a U-N7.7, G3-Pruebas, 00-Como-Leer y el frontmatter), cerrada a las 15:23 del 9/12 · commit `7cbcc15`

Son nueve capítulos y ningún hallazgo se rechazó sin motivo. Ninguna sección pasa de 30.000; la más larga es T-N7.5.1, con 24.848. Algunas quedan por debajo de 11.000, por diseño (decisión 8). Hubo un ajuste de tope: 1576 contra 1370 estimados (1,15×), con el tope ampliado a 1850. No quedó nada encendido.

### Decisiones de la presidencia (15:2x)

1. **Las cabeceras de U-N7.3 siguen la fila de `TR` §3:** no se suma E4. Es el mismo criterio que la guía 2, decisión 2: la cabecera copia el trazado, y la sección remite donde se trata.
2. **Tres restos de un agente en la raíz de `RG/`** (`plan.md`, copia idéntica del plan de EJ-N7.10; `porcionC.md`, una variante de prueba; `simular.py`, de 73 bytes) se movieron a `scratchpad/restos-1151-raiz-RG/`. No se borraron y no entraron al commit.
3. **El render de los diagramas mermaid** de T-N7.3.1 y U-N7.6, y del Gantt de EJ-N7.10, queda SIN VERIFICAR hasta la publicación (1165), como dice la decisión 2 del despacho.

### Para la 1328 (corridas y `RG/`)

- **U-N7.3:**
  - corregir las casillas 62 y 66 de la plantilla (H2) y la `SALIDA.md` de EJ-N7.7 (H3);
  - registrar la corrida del H4.
- **U-N7.2:** el paso 3 de EJ-N7.6 (H1). Su paso 1 pasa de §2.1 a §1, con su `SALIDA.md` y su `sha256` (H4).
- **U-N7.4:** H3 y H4, pendientes de corrida: cambian `TAREAS-HC-2.md` y su `SALIDA.md`.
- **U-N7.5:**
  - los cambios de EJ-N7.8 de H1, H3 y H4, pendientes de corrida;
  - la revisión del ejemplo, que ahora es `7cbcc15` (H10).
- **U-N7.7:**
  - H1 y H4, pendientes de corrida en `SALIDA.md`;
  - H3, en `README.md` y en la línea 98 del plan, en `RG/`.
- **G3-Pruebas** (toca un ejemplo de la guía 2: lo hace el grupo de la guía 2): ver fallar TC-203, TC-205, TC-206 y TC-207 y asentarlo en la `SALIDA.md` de EJ-N5.9.

### Para la 1163 (cohesión)

- **La errata de `MR` §7**, que señalan tres capítulos: U-N7.1 (H5), U-N7.4 (H9) y 00-Como-Leer (H4, que suma `MR` §9).
- **U-N7.2:** el H12.
- **U-N7.7:** el enlace de mermaid repetido y la fecha en las tres «Fuentes», que la mesa no aplicó.
- **El campo 1 de la plantilla de la guía 2** dice «historias del período», y en la guía 3 el plan cubre el compromiso. Se alinea.
- **El frontmatter:** `related` nombra `Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/`, que construye la 1158. Si a la hora de la cohesión no existe, se saca.
