# Borrador del despacho de la fase 1160 (anexo de la carta 019) — etapa 5, piezas transversales

- **Pieza:** `02-Mapa-Conceptual/`, `03-Metodos-Y-Marcos/` y `Anexos/` (`PLAN` §5.4 y §6.1, etapa 5; `ART` §8). No hay `TR`: hacen de trazado `PLAN` §5.2 a §5.4 y §6.3, `ART` §4.3.2, §4.3.3 y §8 (L1527, L1530, CON-1 a CON-8 en L1545-L1558) y las filas de piezas y anexos de cada trazado (`TR-Gn` = `BR/Guias/<pieza>/Trazado.md`). Resumen y remiten al dueño: no enseñan ningún tema.
- **Sin cómputo** (nota de la fase). Mesa de piezas: V-EDM, V-ACA, UX y V-NOV (`PLAN` §6.2). Compuertas G1 y G3 (`PLAN` §6.1).
- **Dónde se escribe:** `BR/Piezas/02-Mapa-Conceptual/`, `BR/Piezas/03-Metodos-Y-Marcos/` y `BR/Piezas/Anexos/`; las notas, en `BR/Piezas/Notas/<archivo>.<rol>.md`. La 1163 los lleva a `RG/` (`PLAN` §5.1, «sin choques»). Nadie edita un capítulo, un trazado, `ART`, `PL`, `MR`, una lámina ni `RG/`.

## Las unidades (un escritor, un revisor y un aplicador cada una; las tres en paralelo)

1. **Mapa** (escritor A):
   - `02-…/README.md`: el índice de la carpeta y el mapa del conjunto, que es la explicación en texto de LC-00 (`PLAN` §5.2). Lee `CT/OUTPUTs/Laminas/LC-00-Conjunto/LEEME.md`, `insumos/inventario-del-conjunto.md` y `LC-00.def.json`, de este último sólo los nombres de los nodos;
   - `Estoy-Aca-Que-Aplico.md`: las tablas de entrada por escenario, por contexto y por artefacto, A PRODUCIR (`ART` L1527), desde `ART` §2.1, `BR/01-Marco-De-Referencia/Marco-De-Referencia.md` y `Caso-De-Estudio.md`;
   - `Mapa-Simple.md`: la procedencia del original (`CT/INPUTs/mapa-simple.bmp`, 25.145.382 bytes, que no se toca: R-N10.3) y cómo se lee, con remisión a la guía 3 (`TR-G3` L82 y L124).
2. **Rutas y consultas** (escritor B):
   - `Rutas-De-Lectura.md`: RL-1 a RL-6 con las erratas E3 y E11, y RL-4, la ruta de la PPS, en detalle (`ART` §4.3.3). El Plan de Trabajo se cita (carta 019 §5);
   - `Preguntas-De-Consulta.md`: el criterio, CON-1 y CON-2, literales, y las candidatas CON-4 a CON-8 (no hay CON-3; no se inventan preguntas). Los recorridos de la guía 5 son los de `TR-G5` L113: CON-4 → T-N8.1.1 y T-N8.0.1; CON-5 → T-N8.1.3; CON-6 → T-N8.0.3; CON-2 con SDD → U-N8.3. CON-7 → U-N11.2 y U-N11.3 (`TR-G4` L140); T-N8.0.5 remite.
3. **Métodos y anexos** (escritor C):
   - `03-…/README.md`: resume las líneas A, B y C de `ART` §3.2 y remite. Clean frente a vista/servicio/DAL → U-N1.9 y EJ-N1.18, que ya existe (`RG/03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md`). Tradicional frente a SDD → T-N8.1.1 y EJ-N8.12, `Tradicional-Frente-A-SDD.md`, que construye la 1153;
   - `Anexos/Glosario.md`: el glosario común de términos técnicos (`PL` L250; `MR` L266). El del caso queda en `MR` §9, y este remite a él. Las entradas salen de `TR-G2` L148 y L331, `TR-G3` L301, `TR-G4` L306, `TR-G5` L398-L401 («funcionalidad»; «agente» en la línea C), `TR-G6` L159, `TR-G7` L125 y L266, `TR-C-MAP` L333 y `TR-C-ENT` L103, y de las notas que lo nombran (`grep -rli glosario BR/Guias/*/Notas`). Cada entrada lleva una línea, «qué no es» si tiene un vecino y la remisión al tema que la define en su primer uso. No se escribe ninguna definición nueva: si la guía no la escribió todavía, va «pendiente de su guía» en las notas;
   - `Anexos/Listas-De-Verificacion/`: una lista por guía que las manda (`TR-G2` L148; `TR-G5` L211; §5 de los demás trazados).

**Lo que no hace esta fase:**
- `Mapa-De-La-Estructura-SDD.md` (EJ-N8.18) y EJ-N8.12 son de la 1153: el README remite a ellos.
- `Mapa-En-Dos-Niveles.md` (EJ-N8.11) sale (`TR-G5` L189): no se escribe, aunque `PLAN` §5.4 y `ART` §8 todavía lo listen.
- `mapa-simple.png` lo deja la 1151 (`Propuestas-Prerrequisitos-C.md`, fila 14 (a)). Si no está al abrir la fase, esa línea va como BLOQUEO, sin convertir nada.
- LC-00 no se copia ni se regenera: espera la 1188.

**Remisiones:** por id de tema (`PL` §5.1), marcadas para la etapa 6. Ninguna lleva un ancla inventada. Cada id se comprueba con `grep -n '^### <id>' BR/Guias/*/U-*.md`; si la sección no está escrita, lleva `<!-- etapa 6: sin escribir -->`.

## Reglas

- **El largo:** las 13 líneas de la carta 026 §3, que se leen enteras. A las piezas les tocan la 5, la 8, la 9 y la 12. El rango de la 13 (11.000 a 26.000) se midió en secciones de la guía 1 y no se traslada a resúmenes (R4): cada archivo se mide con `wc -m` y la medida va a las notas, sin alarma. Un archivo de más de 30.000 caracteres se señala a la presidencia.
- **En `RG/` no va nada de la bitácora:** ni fases, ni turnos, ni sesiones, ni ids K-, P- o AJ-. Ningún ancla `ART` L… fuera de `<!-- etapa 6 -->`. No se nombran fuentes privadas ni hosts (`PLAN` §5.7). El lector es novel (carta 019 §1, regla 4).
- **Imágenes, paquetes y cómputo:** ninguno. No hay `docker run`, compose ni turno.
- **Al terminar no queda nada encendido:** la fase no levanta nada. El último aplicador corre `docker ps --filter name=guias-` y anota que nada es de la 1160. El volumen `guias-ia-modelos` no se toca.

## Decisiones de quien pidió

- **El rediseño de la guía 5** (9/12 09:1x-09:3x; carta 028; errata 2.1.3 §1): las rutas, las consultas, el glosario y el README de `03-…` siguen a `TR-G5`/`RN8`, que mandan sobre `ART` hasta que se aplique la errata.
  - Con el OK de la 1240: se escribe así.
  - Sin el OK a las 19:00: lo de la guía 5 se escribe igual, con `<!-- etapa 6: guía 5 sin aprobar -->`, y la 1163 lo ajusta.
- **La guía de SDD en equipo** (1239, sin fecha): no entra en esta fase.
- **P-1** (aprobada), **P-3, P-4, P-6 y P-7:** no tocan la pieza, porque no tiene ejemplo, clave, interfaz web ni guías de Lab-Documentos. El texto es el mismo con respuesta o sin ella.
- **P-2:** las entradas del complemento de Mapas no cambian con QGIS ni con el plan B. El texto es el mismo.
- **P-5:**
  - Con un sí: `Preguntas-De-Consulta.md` lleva un apartado «Preguntas reales», vacío, para las que salgan después de la 1162.
  - Sin respuesta: sólo el criterio y las candidatas.

## Revisión

Cubre G1 y G3, y G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza.
- **R2:** un conjunto malo pasaría con enlaces a secciones que sólo nombran el término. Por eso el revisor de B sigue cada CON hasta su sección y comprueba que la sección responde, no que nombra.
- El revisor de C contrasta diez entradas del glosario, elegidas al azar, con su primer uso.
- Los tres comprueban cada id con `grep`.

## Cotejo, al final

Contra el árbol de `PLAN` §5.4 y la tabla del Profile en `ART` §8. Para `02-…`:
- el mapa del conjunto y la lámina, en el README;
- estoy acá;
- las preguntas;
- las rutas;
- el mapa-simple, con su `.md` y el `.png` de la 1151;
- el mapa en dos niveles, que sale.

Para `03-…`, Clean frente al esquema clásico y tradicional frente a SDD. Para `Anexos/`, el glosario y las listas. Lo que faltaba y se sumó: la carpeta `BR/Piezas/`; los recorridos nuevos de CON-4 a CON-7; EJ-N8.18 y EJ-N8.12, que son de la 1153; la regla 13 sin trasladar.

## Para la presidencia

1. **Frena: el orden.**
   - La 1160 depende sólo de la 1151 (`tarea_dependencia`) y está fechada de 15:30 a 16:45. A esa hora no están escritas la guía 5 (la 1153, a las 19:00, que espera la 1240), la 6 (la 1154, hasta las 17:27), la ola C de la 2 (la 1221, de 16:45 a 17:45) ni la parte 2 de la 7 (la 1180, sin fecha). Las piezas remiten a todas.
   - Propuesta: sumar la 1153, la 1154 y la 1221 como dependencias y correrla de 20:15 a 21:30, antes de la 1163 (22:00), con la 1158 y la 1239, que son tres a la vez.
   - Alternativa: partirla en dos. La 1160-a, a las 15:30, con el mapa, estoy acá, el mapa-simple, `03-…` y los anexos de las guías 1 a 4, los complementos y la parte 1 de la 7. La 1160-b, después de la 1153 y la 1154, con las rutas, las consultas y el glosario de la 5 y la 6. El reparto de los 1.135 ktok queda [SIN MEDIR].
   - La parte 2 de la guía 7 y la guía de SDD en equipo entran por la 1163.
2. **La carpeta `BR/Piezas/`:** confirmarla, porque `PLAN` §5.1 no la nombra.
3. **Una fila para la errata 2.1.3:** `ART` L1106 (§5) y L1555 y L1557 (§8) y `PLAN` §3.2 y §5.4 todavía traen `Mapa-En-Dos-Niveles.md` y los recorridos viejos de CON-5 y CON-7 (T-N8.0.2, que se retiró).
4. **LC-00:** está pendiente del rediseño de la guía 5 («LC-00, nodos de la guía 5», errata 2.1.3) y espera la 1188. Propuesta: el README describe la LC-00 2.0, con los nodos de la guía 5 marcados `<!-- etapa 6 -->`.
5. **El borrador de la 1151:** confirmar que trae la copia de `mapa-simple.png` en `RG/02-Mapa-Conceptual/`.
