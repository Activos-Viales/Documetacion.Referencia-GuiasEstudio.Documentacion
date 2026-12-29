| Fila | Valor |
| --- | --- |
| Tipo | crítica |
| Fecha | 2026-12-08 |
| Autor | crítico de completitud de la 2.1 (carta `EXP2/evidencia/007`), fase 1134 |
| Documento | `ART` 2.1, 1.737 líneas (`wc -l`); anclas `ART:L<n>` de este estado |

# Crítica de completitud de la versión 2.1

## 1. Los ajustes, uno por uno

| Ajuste | Dónde está en `ART` | ¿Cumple el literal de `REV`? |
| --- | --- | --- |
| AJ-1 | §5.1.3: las tres secciones con su mermaid (L694-L708); U-N2.7 a U-N2.9 (L719-L721); temas (L744-L756); anexo de mapeos (L760-L778); §4.1.1 (L358, L376) | Sí: EF Core, herramientas y prácticas (U-N2.3 con U-N2.8), contraste DAO con transacción propagada (U-N2.9) y el anexo en la carpeta de la guía 1 |
| AJ-2 | §5.7.1, N13 (L1233-L1292); §4.1.1 (L364); RL-6 (L434); §4.2 (L413) | Sí: la guía 7 trabaja con el framework (U-N13.8, sobre la app de plantilla). Blazor Hybrid entra como contraste (T-N13.3.1), y el aviso de la corrección está en P-N13.1 (L1632) |
| AJ-3 | T-N2.7.4 (L747); filas TPH, TPT y TPC del anexo (L770-L772) | Sí: las tres estrategias, con su fuente |
| AJ-4 | T-N12.1.3 (L1178), T-N12.3.5 (L1187), guía 4 (L1060) | Sí. `grep -ci 'myai\|i9dev\|pushdispatch\|de la casa'` da 0. Sólo queda un «la casa», en §12 (L1735), que nombra el barrido |
| AJ-5 | §12 (L1735); §11 (L1665, L1683); §0 (L88) | Sí: figura como diferido y no tiene contenido (`grep -ci tailscale` = 0) |
| Gateway | No figura en `ART` (`grep -ci gateway` = 0); está registrado como idea en `PLAN:L103` | Sí: queda sólo como idea, sin evaluarse |
| AJ-6 | U-N4.9 (L843), U-N4.10 (L849), temas T-N4.9.x, T-N4.3.2 a .5, T-N4.4.1 a .6 y T-N4.10.x (L856-L881), «El sistema de diseño del panel (V2)» (L892) | Sí: cubre estilos, botones, grilla, ABM, asistentes, filtro, orden, paginado, menú lateral, barra superior y bundle JS para el mapa (U-N9.4, L1345). La guía no nombra el origen |
| AJ-7 | U-N12.9 (L1164) y sus temas (L1203-L1207); remisión de N4 (L890) | Sí: es diseño de interfaz sobre V2, N12 es la dueña y N4 remite en una línea |
| AJ-8 (a) | T-N3.1.2 (L808) y T-N3.1.4 (L810) | Sí: es decisión de quien pidió, se aplicó tal cual y la recomendación de Microsoft va literal |
| AJ-8 (b) | T-N3.1.5 (L811), la fila «Proyección a DTO» del anexo (L776) y EJ-N3.16 | Sí: está ligada a la tabla de T-N1.9.3 |
| AJ-9 | U-N1.10 (L631), T-N1.10.1 a .8 (L647-L654), la metodología (L679) | Sí: es decisión de quien pidió, va después de U-N1.1 con la marca esencial, y trae todos los temas propuestos, con `[FromServices]`, `TryAdd`, servicios con clave y `ValidateOnBuild` |
| AJ-10 | Propósito de la guía 6 (L363), T-N12.3.4 (L1186), la tabla de configuración (L1217-L1222), T-N12.7.2 (L1198) | Sí: es decisión de quien pidió; son tres proveedores por configuración, con el aviso del nivel gratuito y la instrucción de verificar las condiciones al escribir |
| MyAI | — | No se abre en ningún lado |

**Lo que se perdió.** `grep -o 'U-N[0-9.]*\|T-N[0-9.]*\|EJ-N[0-9.]*' | sort -u` sobre la copia de la 2.0 y sobre `ART`, comparados con `comm -23`: no aparece ningún id (436 → 552). Las filas de tabla también coinciden: 91 unidades y 313 temas únicos, con la misma cuenta que dan §4.1, §4.1.1 y §12. El `diff` da 110 líneas quitadas. Todas reaparecen cambiadas, y cada cambio tiene detrás una enmienda o el barrido F-1.

## 2. Hallazgos

**H-CC21.1 · P2 · §6, «Cuenta» (L1404) y fila N13 (L1421).**
- Qué pasa: se cuentan como existentes (Ext) dos ejemplos que no existen. EJ-N13.11, la app de plantilla, está «SIN VERIFICAR, pendiente» de la fase 537. EJ-N13.15 «no existe».
- Impacto:
  - los 100 existentes son en realidad 98;
  - la frase «7 no [tienen ruta local]: los Er […] y los Ext (URL)» es falsa para los dos, que no tienen URL;
  - la etapa de escritura va a tratar como cita algo que todavía hay que esperar.
- Corrección: una marca propia, por ejemplo «Ext pendiente», que no cuente como existente. Ajustar 68/25/4/3/96 y 93/7 en §6, §3.3 (L262) y §8 (L1500).

**H-CC21.2 · P2 · §10, PN-2 (L1627).**
- Qué pasa: la recomendación dice «La guía los cita como criterio» sobre `KAI-Build`, `KAI-Chat` y `KAI-Corpus`. Contradice la regla de §0 (L112): las guías no enlazan ni nombran los `KB/`.
- Impacto: las dos primeras son ahora la fuente de U-N12.9 (AJ-7). Quien escriba la guía 6 tiene dos órdenes opuestas.
- Corrección: «La guía traslada el criterio con ejemplos propios, sin citarlos», o una pregunta a quien pidió.

**H-CC21.3 · P2 · §6, fila N11 (L1419).**
- Qué pasa: EJ-N11.8 es E con ruta `KB-SKILL`, en `IA/IA.Knowledge.Base/`, que es privado. Venía de la 2.0, pero ahora choca con la regla de L112.
- Impacto: la guía 4 tendría que enlazar o copiar un archivo del repo privado.
- Corrección: pasarlo a A CONSTRUIR con un skill propio del caso, y citar sólo el formato público de Agent Skills.

**H-CC21.4 · P2 · Hay delta fuera de §12.**
- Dónde:
  - «**Flechas de la 2.1**» (L413);
  - «Ejemplos nuevos de N4» (L896) y «de N12» (L1225);
  - «Las carpetas de los ejemplos nuevos» (L1425);
  - «Las carpetas de los A CONSTRUIR que suma la 2.1» (L1431);
  - «El rango de N12 pasa a…» (L1437).
- Antecedente: «Flechas de la 2.0» (L411) ya estaba en la 2.0.
- Impacto: el temario deja de ser autocontenido, y la próxima versión va a heredar las etiquetas de versión.
- Corrección: rótulos por contenido, como «Flechas de la guía 7 y de la costura» o «Carpetas de los A CONSTRUIR por guía», y el rango de N12 dicho como estado.

**H-CC21.5 · P3 · §0, fila repetida (L40 y L86).**
- Qué pasa: la fila `ENM-D`, `ENM-E`, `ENM-F` está dos veces, idéntica.
- Impacto: ruido en la tabla de siglas. `grep` da 2.
- Corrección: borrar la de L86.

**H-CC21.6 · P3 · §0, `MS-HOST` (L97).**
- Qué pasa: §0 dice «aquí no se usa la sigla sola», pero T-N1.10.1, T-N1.10.6 y T-N1.10.7 la usan sola (L647, L652, L653). N13 sí la califica (L1252, L1259).
- Impacto: el lector no sabe a cuál de las dos páginas remite cada cita de U-N1.10.
- Corrección: agregar «en el sentido de `ENM-D`» en esas tres filas, o partir la sigla en dos.

**H-CC21.7 · P3 · §4.3.2, RL-6 (L434).**
- Qué pasa: la ruta es «1, 2, el complemento de Mapas y 7», y le falta N6. U-N13.5 pide U-N6.2 y U-N6.3 (L1243), U-N13.7 pide U-N6.1 y U-N6.6 (L1245), y §4.1.1 dice que N6 «lo usa […] la 7».
- Impacto: la ruta móvil nombra un complemento y omite otro que es prerrequisito.
- Corrección: agregar «el complemento de Entorno», o nombrar ninguno de los dos y remitir a la regla de L436.

**H-CC21.8 · P3 · §4.3, tabla de comprobación (L469).**
- Qué pasa: T-N9.4.1 y T-N9.4.3 (T3) listan como prerrequisitos hacia adelante U-N3.1 y U-N4.6. Ahora U-N9.4 también pide U-N4.10 (L1345, `ENM-E` E6).
- Impacto: la comprobación de prerrequisitos de la ruta de la PPS queda incompleta.
- Corrección: agregar U-N4.10 a la fila.

**H-CC21.9 · P3 · Versiones de Node.**
- Qué pasa: la guía 1 dice «Node.js 22.x» (L894), que es una línea y no una versión fija. La guía 4 fija Node 26.14.0 LTS (L1062). El integrador lo dejó «al piloto» (informe, contradicción 2), pero no hay pregunta en §10 ni en §10.1 (`grep -ci node` en §10 = 0).
- Impacto:
  - no se cumple la regla de versión fija de §3.1;
  - el repo de guías tendría dos Node sin una decisión registrada.
- Corrección: fijar la versión del parche con su fuente, y registrar la pregunta (P o PP) con dueño.

**H-CC21.10 · P3 · Última línea de `ART` (L1737).**
- Qué pasa: dice «Sigue: inserción de bloques y jurado…», pero los bloques ya están insertados (constancia, punto 2).
- Impacto: el próximo paso queda mal declarado.
- Corrección: «Sigue: aplicación final y jurado de la versión 2.1 (fases 1134 y 1135) · presidencia».

## 3. Lo que revisé y está bien

1. Las piezas sueltas:
   - no queda ninguna marca `[CUENTA 2.1]`, `INSERTAR` ni `<!--`;
   - las vallas de código son 14, un número par;
   - no hay encabezados duplicados;
   - §5 sigue de 5.1 a 5.9;
   - las 13 anclas del índice resuelven;
   - las tablas tienen sus columnas completas, sin contar las barras escapadas.
2. Las siglas: todas las de las fuentes de la 2.1 (`MS-<x>`, `KB-*`, `NODE-REL`, `LF-INS`, `UIC/`, `DG`, `MFG`, `PERFIL`, `NUGET`) están en §0. Las únicas mayúsculas sin definir son `INTERNET` y `UPDATE`, que son nombres de permiso y de código, no siglas.
3. Las cuentas cierran con `grep`:
   - 91 unidades (N1 11, N2 9, N3 7, N4 10, N13 8…);
   - 313 temas: 243 + 8 + 11 + 2 + 10 + 7 + 32;
   - 96 A CONSTRUIR: 80 de la 2.0 más 16 nuevos, contados uno por uno sobre la lista de §6.
   - Salvedad: la clasificación de H-CC21.1.

Sigue: aplicación final · aplicador 2.1
