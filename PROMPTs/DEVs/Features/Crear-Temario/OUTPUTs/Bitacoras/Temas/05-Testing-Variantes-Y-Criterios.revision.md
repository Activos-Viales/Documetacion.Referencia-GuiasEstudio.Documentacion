# Revisión de fidelidad — 05-Testing-Variantes-Y-Criterios

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md` (N5, «Testing con sus variantes y criterios»).
- **Carta:** `evidencia/025`, con el agregado de la presidencia de las 15:39 (tope de 42.000; restituir lo fiel recortado). Fuentes: núcleo N5 1.1, `ART` 1.3 (§5.4.2, §4.4, §7, §9), filas N5 de `00-Cohesion-Global.md`.
- **Caracteres (`wc -m`):** antes 29.954; después 38.033, dentro del tope de 42.000.
- **Restituido:** unos 7.000 caracteres, de §1 (fuera de alcance en cuatro partes, horas, lugar en los incrementos), §2 (columnas «Qué no es» y «Artefacto» de la cadena), §3 (citas literales, guías, metodologías, marcas), §4.1 (columna de aporte) y §7 (tabla priorizada y deriva). El resto del aumento viene de un editor concurrente (ver §5).

## 2. Completitud

Cuenta por ID con `grep -oE | sort -u` sobre `ART` §5.4.2, el núcleo y el documento:
- **Unidades:** 8/8 (U-N5.1 a U-N5.8) en las tres fuentes.
- **Temas:** 22/22 (T-N5.1.1 a T-N5.8.2) en las tres.
- **Ejemplos:** 14/14 (EJ-N5.1 a EJ-N5.14). En `ART` §5.4.2 y §6 aparecen 7 por ID y el resto por rango («EJ-N5.7 a 5.13»). Los 14 están en el documento.
- No falta ninguno.

## 3. Anclas abiertas

Abrí 64 anclas con `sed -n`, repartidas entre las secciones: `PC` 9, `PA` 7, `PG` 3, `00_MASTER-INDEX` 1, `FPT` 7 tramos, `PAN` 10, `TPL` 8, `TCS` 2, `TUA` 5, `TG/README` 3, núcleos hermanos 5, `E2G` 2, `IN` 1 y Knowledge 1.
- **Sostienen 59.**
- **No sostenían 5,** todas por la ruta: `01-…:L41`, `02-…:L327`, `07-…:L323`, `08-…:L383` y `08-…:L391` llevaban el nombre del documento hermano de `Temas/` (por ejemplo, `Temas/08` tiene 283 líneas), pero la línea citada es del núcleo. Se corrigieron con la sigla `NUC/`.
- **Atribución corregida:** «aísla la regla del repositorio» estaba anclado a `TUA` §3.1. En el núcleo, §3.1 es el material de T-N5.2.1 y §5.2 el de T-N5.2.2.
- **Sostienen en sustancia:** `PAN:L568` dice «adentro, sin dobles y sin infraestructura», y el documento lo resume como «entrada → salida, sin colaboradores».

## 4. Correcciones

| Qué | Dónde | Fuente |
| --- | --- | --- |
| Guías inventadas («¿cómo vi fallar esta prueba?», «¿qué quedó sin ejercitar?») sacadas | T-N5.2.1, T-N5.2.2 | Núcleo §4 U-N5.2 |
| «Sin pregunta propia» restituido | T-N5.1.3, T-N5.5.3, T-N5.7.3 (y su pregunta de arquitectura, A CONSTRUIR) | `ART` §5.4.2 |
| Lugar de cada unidad en I1, I2, I4, I5, I6–I7 y X; U-N5.3 partida entre I2 e I4 | §1, «Lugar en el caso de estudio» | `ART` §7 |
| «Las horas por unidad no tienen fuente» y las tareas 6 y 7 | §1, horas | Núcleo §4 |
| Cadena con «Qué no es» y «Artefacto» | §2 | Núcleo §3 |
| Citas en inglés restituidas literales (R6 ×2, EF Core ×2, SQLite, bUnit, NN/g), con su glosa | T-N5.1.2, T-N5.2.2, T-N5.3.1, T-N5.4.1, T-N5.5.2, T-N5.7.2 | Núcleo §4 |
| «Microsoft la define» era ambiguo: es la unitaria | T-N5.1.2 | Núcleo §4 |
| Detalle de Testcontainers (imagen `postgres:15.1`, `postgis/postgis`) y por qué queda SIN VERIFICAR | T-N5.4.3 | Núcleo §2, desacuerdo 2 |
| Material de la base (`TUA` «Qué deja»), metodologías de U-N5.1, U-N5.3, U-N5.7 y U-N5.8, puntos 4 a 6 de terminado, cifra de NN/g, «valor: lo fija la tarea 4» | §3 | Núcleo §4 y §7 (K21) |
| Nivel de U-N5.4 con `PA:L131`; nivel de U-N5.8 con ancla a N6 §4 y la nota «el núcleo la daba complementaria» | Fichas U-N5.4, U-N5.8 | Núcleo §4; `ART` §5.4.2 |
| Ancla de actor `PA:L261` e ítem 13 citado | §1 | Núcleo §1 |
| Columna de aporte | §4.1 | Núcleo §5 |
| Tabla priorizada (con la prioridad 6) y deriva K17 completa | §7 | Núcleo §7 y §8 |

**Aplicadas y verificadas sin cambios:** K-I.2 (T-N5.7.3, esencial), K-I.3 (U-N5.6, T-N5.6.4), K-I.4 (Compose esencial; Testcontainers opcional; CI opcional condicionada) y K-I.5 (.NET 10). Para N5, K-I.1 y K-NI.1 no cambian nada. La corrección de §9 sobre N7 §1 está aplicada en §6 y §8. El piloto de §8 es de N1 o N7, no de N5.

**Sin restos de proceso:** no quedan «Voces», «Control de cambios», K numeradas ni H-…. El mermaid abre y cierra. Los ocho enlaces a hermanos existen.

## 5. Lo abierto

1. **Editor concurrente.** Mientras revisaba, otro proceso editó el mismo archivo: amplió las siglas (`NUC/`, `IN/`, R1–R6, `LD/`, `P:`), cambió «Marcas» y agregó «(R1 §3)». Unifiqué mis anclas con su `NUC/` y saqué mi sigla duplicada. La presidencia debería confirmar que las dos pasadas no se pisen ni dupliquen texto.
2. **Diferencias con la cohesión,** sin decisión nueva: rige `ART`, que es posterior. En U-N5.4, la cohesión lista U-N2.3 y U-N2.4, y `ART` U-N2.2–U-N2.4. En U-N5.6, la cohesión lista U-N7.3 y U-N7.5, y `ART` U-N7.3 y U-N5.1. U-N7.5 sigue nombrada en §6.
3. **Puntos abiertos de `ART` §7** (terminado de I1; I2 «sin pantalla»): son de la deuda D8 y no los toca este documento.

Sigue: constancia de la WF3b · presidencia
