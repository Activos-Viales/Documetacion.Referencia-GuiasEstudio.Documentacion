# Revisión de fidelidad — N7, documento por tema

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/07-Desarrollo-Tradicional-Scrum.md` (N7, «Desarrollo tradicional: disciplinas, Scrum y del problema a la tarea»).
- **Carta:** `evidencia/025`, con el agregado de la presidencia de las 15:39 (tope de 42.000 caracteres; restituir lo fiel recortado).
- **Fuentes:** núcleo N7 1.1; `ART` 1.3, §4.3, §4.4, §5.2.1, §6, §7, §8, §9 y §10; filas de `COH` que nombran N7 (L90-L117, L170-L185, L229-L239, L257-L259, P-5 y P-7).
- **Caracteres (`wc -m`):** antes 29.983; después 38.234. Dentro del tope de 42.000.
- **Restituido:** 8.251 caracteres, de §1.3, §2.1, §2.2, §3 (introducción, U-N7.1, U-N7.2, U-N7.4, U-N7.5, U-N7.6 y las prácticas fuera de la Scrum Guide), §4, §5, §6, §7 y §8. Lo agregado que no viene del núcleo es la aplicación de `ART` (incrementos, piloto, prerrequisitos de otros núcleos sobre N7).

## 2. Completitud

Comparación por ID con `grep -oE` sobre el núcleo, `ART` §5.2.1 y §6 y el documento:
- Unidades: 7 en el núcleo, 7 en `ART`, 7 en el documento (U-N7.1 a U-N7.7).
- Temas: 26, 26 y 26.
- Ejemplos: 11 en el núcleo y 11 en el documento (EJ-N7.1 a EJ-N7.11). `ART` §6 los abrevia («7.4», «EJ-N7.6 a 7.10») y por eso `grep` cuenta 6; leídos, son los mismos 11.
No faltaba ningún ID. Faltaban campos: las columnas «Qué no es» y «Artefacto» de la cadena de preguntas, y en §4 el tipo, el escenario y el aporte de cada ejemplo.

## 3. Anclas abiertas

Abrí 74 anclas con `sed -n`: `PC` 25 líneas, `PA` 7, `PG` 7, `TDS` 14, `EG` 8, `CE1` 4, `GJ` 3, `JG` 1, `MD` 1, `IDI` 3 y el commit `82b2fe1` de LD. **Las 74 sostienen** lo que el documento les atribuye. Las teselas (`t11`, `t20`, `t21`), `SG` y R5/R6 no se abrieron: su texto coincide palabra por palabra con el núcleo, que las abrió o las marca.
- Ninguna afirmación sin ancla quedó fuera del núcleo o de `ART`. La frase «N9: sin entrega», puesta junto al caso de estudio con el enlace a `09-…`, confundía el destino; se reescribió como «Sin relación declarada».
- Marcas: SIN VERIFICAR (SEBoK, DoR, PDF de la Scrum Guide, lectura de Jira y PMI Lexicon), «ilustrativo» (`IDI:L285`) y A CONSTRUIR (EJ-N7.6 a EJ-N7.10) están donde las ponen el núcleo y `ART`. N7 no tiene marcas «sin fuente» ni «sin pregunta propia».
- No quedan voces, control de cambios, tablas de K ni H-…. El enlace a la Cohesión de núcleos (`00-…`) no es un hermano: se precisó su ruta en §8.1. Los nueve hermanos enlazados existen. El bloque mermaid abre y cierra.

## 4. Correcciones

| Qué | Dónde | Fuente |
| --- | --- | --- |
| Lista de lo que N7 entrega, con aceptación «demostrada y trazada» y CI opcional condicionada | §1.3 | N7 §1.4; K-I.3, K-I.4 |
| Rótulo «Disciplinas y marcos» y la frase que separa la tarea del trabajo técnico | §2.1 | N7 §3.1 |
| Nombres de las seis etapas; columnas «Qué no es» y «Artefacto»; citas completas | §2.2 | N7 §3.2 |
| Nivel sobre el que se apoya cada disciplina en U-N7.1; cita de la tarea 6; cita completa del Product Goal; «paso 1» | §3 | N7 §4 |
| «deemed ready for selection»; dos preguntas guía; punto 6 completo | U-N7.5, U-N7.6 | N7 §4; `PA:L239` |
| EJ-N7.1 citaba K9: ahora remite a las correcciones de §2.1 | U-N7.6 | regla de la carta 020 |
| Estado de las fuentes de historia, épica e hito | §3, cierre | N7 §7, K10 |
| Tabla de ejemplos completa; incremento de los A CONSTRUIR (I0; bacheo en I3; EJ-N7.6 como integración parcial) | §4 | N7 §5; `ART` §7 |
| Orden con corte T-22, incrementos I0 e I3, PP-1 y L-4 | §5 | `ART` §4.3, §7, §10 |
| Prerrequisitos de otros núcleos sobre N7, ruta C y solape S-5; N9 sin relación declarada | §6 | `COH` §2.1, §5; `ART` §4.3 |
| El documento presentaba EJ-N7.6 como candidato a piloto. Piloto que rige: T-N1.1.2, y T-N7.3.3 si no hay cómputo. Tabla de prioridades con «Depende de» y prueba de concepto | §7 | `ART` §8, paso 2; N7 §8 |
| Diferencias 4 (piloto) y 5 (incrementos); sigla `ART` | §8 | `ART` §7, §8 |

## 5. Lo abierto

- Lo que va del documento a I0 e I3 es lectura por unidad: `ART` §7 asigna unidades a incrementos, no ejemplos. Si la segunda instancia asigna los ejemplos de otro modo, §4 se corrige.
- Los puntos que `ART` §7 deja abiertos (terminado de I1 e I2) no tocan unidades de N7.
- Si rige el plan T-24 (L-5), el orden de §5 y los incrementos de §4 se rehacen.

Sigue: constancia de la WF3b · presidencia
