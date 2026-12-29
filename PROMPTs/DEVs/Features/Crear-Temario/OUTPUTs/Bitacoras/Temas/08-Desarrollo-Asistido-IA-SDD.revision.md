# Revisión de fidelidad: 08-Desarrollo-Asistido-IA-SDD

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/08-Desarrollo-Asistido-IA-SDD.md` (núcleo N8, origen `CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md` 1.1).
- **Carta:** `evidencia/025`, con el agregado de la presidencia de las 15:39. Lo leí durante la corrida, antes de cerrar, y lo apliqué entero: tope de 42.000 y restitución de lo fiel.
- **Caracteres (`wc -m`):** 29.897 antes y 41.667 después, por debajo de 42.000.
- **Restituido:** unos 11.800 caracteres. Vienen de §1.1 (mermaid), §1.2 (los dos `grep`), §1.4 (motivos completos), §2.1 y §2.2 (columnas Vecino, Artefacto y Lo usa), §3.0 (regla, hechos, consecuencia y mermaid), §3.1 a §3.4 (prerrequisitos con nombre, evaluación por unidad y los campos de N10 §5 que se habían recortado), §3.5 (ciclo de `DOC-SDD`, `ISDD`, `SDDG:L60`), §4 (columna Tema), §5, §6 y §8.1.
- **Lo agregado desde `ART` y `COH`:** §1.5 (orden e incremento IC), P-10, S-14, U-N5.8 y la flecha N8 → N6.
- **Cumplimiento:** no recorté nada fiel.

## 2. Completitud

Comparé los IDs con `grep -oE … | sort -u` en el documento, el núcleo y `ART` §5.3.1:

| Clase | Núcleo | ART | Documento |
| --- | --- | --- | --- |
| U-N8.x | 4 | 4 | 4 |
| T-N8.x.y | 12 | 12 | 12 |
| EJ-N8.x | 10 | 6 (§5.3.1 los cita por rango) | 10 |

No falta ningún ID. Ejemplos por unidad: coinciden con la tabla de `ART`. Marcas «Bajo L-1»: coinciden con la columna K-N8.1 de `ART`; T-N8.2.2 y T-N8.4.1 son núcleo, con sus partes opcionales. Las marcas están donde las ponen el núcleo y `ART`: SIN VERIFICAR (Spec Kit y Clarify, `SDDG:L55-L63`, `L60`, `L65`, IA.SDD), ILUSTRATIVO y A CONSTRUIR. Forma: secciones 0 a 8 con índice, 3 bloques mermaid y 1 bloque markdown, todos cerrados. Los 6 enlaces a documentos hermanos existen en `ARTIFACTs/Temas/`. No queda ninguna sección de voces ni de control de cambios, ninguna tabla K y ningún hallazgo H-.

## 3. Anclas abiertas

Abrí 77 anclas con `sed -n` y `grep -n`:
- 33 de `DOC-SDD`;
- 12 del Plan (PC, PA, PM);
- 4 de `TEM07`, 5 de `SDDG`, 4 de `ISDD`, 2 de `001`, 1 de `IDEA`, 1 de `S:`, 2 de IA.SDD y 1 de Referencias;
- 7 citas de R6 §1;
- 5 de núcleos hermanos.

**Sostienen 73.** No sostienen 4, todas de líneas de núcleos hermanos que el núcleo N8 tomó antes de que esos núcleos llegaran a la versión 1.1:
- `07-…:L163`, `L182` y `L209`: ya no son U-N7.3, U-N7.4 ni T-N7.5.3, que hoy están en L202, L224 y L255; U-N7.5 está en L245.
- `01-…:L121`: es U-N1.0. U-N1.2 está hoy en L150; U-N1.4 a U-N1.6, en L188, L204 y L220.

**Atribuciones mal dirigidas (3):**
- «documento 10, §3.5» y «§3.1» remitían al documento de tema 10. Allí §3.5 es el frontmatter; lo citado es el núcleo N10 §3.5 y §3.1.
- «criterio de esta comisión» era de la comisión de N10 (N10 §5.5).

## 4. Correcciones

| Qué | Dónde | Fuente |
| --- | --- | --- |
| Líneas actualizadas de U-N7.3 a U-N7.5 y de U-N1.2 a U-N1.6 | §3.1 a §3.3; §8.1; §8.3 (6) | `grep -n` sobre los núcleos 07 y 01 |
| Saqué «IDs A CONSTRUIR»: U-N5.2 y U-N6.1 en U-N8.3; U-N5.2, U-N5.3 y U-N3.2 en U-N8.4 | §3.3, §3.4 | `ART` §5.3.1; `COH` §2.1, L119-L120 |
| EJ-N8.10 sobre E1, con E2 como cambio por la spec y con el orden de las corridas | §4 | `ART` §4.4 (K-NI.1) y §7 |
| Agregué el incremento IC y el orden de la Ruta C | §1.5 | `ART` §4.3 y §7 |
| N10 §3.5 y §3.1 en lugar de «documento 10» | §1.3, §2.2, T-N8.4.2 | Núcleo §1.3, §3.2 |
| Prueba de identificación atribuida a N10 §5.5 [C] | §5 | N10 §5.5 |
| Agregué P-10 (entorno de U-N6.3), S-14, U-N5.8 y la flecha N8 → N6 | §3.3, §6 | `COH` L115, L238, L283; `ART` §4.3 |
| Evaluación por unidad y «qué no es» de T-N8.1.2 | §3.1 a §3.4 | Núcleo §4.1 a §4.4 |
| Restituí cadena, mermaid, §3.0, ejemplo con «Malo/Bueno», antipatrones, «Su valor», versiones del ciclo | §1, §2, §3 | Núcleo §1, §3, §4, §7.1, §2 (resolución) |
| Columna Tema y descartado completo | §4 | Núcleo §5 |
| Rutas `CT/`, `IN/`, `IDEA/`, `P:`, `S:`, `COH`, R1 a R6 y núcleos | §8.1 | Núcleo §0; mapa §0; `ART` §0 |
| Diferencia (1) más precisa, y (4) a (6) nuevas | §8.3 | `ART` §5.3.1 y §10 |
| Viñeta con doble guion | T-N8.2.3 | Forma |

**Diferencias que declaró el redactor:**
- La (1) la mantengo con más precisión: `ART` todavía usa «K-N8.1» en su tabla de §5.3.1, y L-1 y L-2 aparecen en §10.
- La (2) y la (3) sostienen.
- La (4), lo recortado por el tope, quedó resuelta con la restitución.

Aplicadas: K-I.3 y K-I.4 (aceptación demostrada y CI opcional, sin conflicto) y K-NI.1. K-I.1, K-I.2 y K-I.5 no tocan a N8. Ninguna corrección de `ART` §9 toca a N8, y N8 no tiene tema piloto (§8).

## 5. Lo abierto

- **U-N1.3 en U-N8.2.** `COH` L117 la pone como prerrequisito de U-N8.2; `ART` §5.3.1 sólo pone U-N1.2 y U-N1.6. Rige `ART` y no la agregué. Que la integración lo confirme.
- **Las «flechas nuevas» del mapa.** El núcleo pidió que el mapa se corrija (ejemplos de N8). `COH` §2.3 resolvió no tocarlo. No es tarea de este documento.
- **Ruta circular.** `COH` L115 hace que U-N6.1 tome de U-N8.3, y L119 que U-N8.3 tome de U-N6.1. La consigné tal cual en §6. Ni el núcleo ni `ART` deciden el sentido.
- **Constancia del agregado.** Leí el agregado durante la corrida y no restituí de menos: queda constancia para la presidencia.

Sigue: constancia de la WF3b · presidencia
