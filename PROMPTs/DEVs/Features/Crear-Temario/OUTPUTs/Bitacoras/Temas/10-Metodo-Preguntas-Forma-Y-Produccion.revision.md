Método: revisión y aplicación de fidelidad (carta `evidencia/025`, con el agregado de la presidencia de las 15:45)
Fecha: 2026-12-06
Quién: revisores y aplicadores de fidelidad, despacho N10 (dos instancias, ver §1)

# Revisión del documento por tema N10

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/10-Metodo-Preguntas-Forma-Y-Produccion.md`.
- **Fuentes:** núcleo N10 1.1; `ART` 1.3 §3.1, §3.3, §4.4, §5.5, §7, §8, §9 y §10; filas de `COH` que nombran N10 (P-1, P-2, P-3, P-16, L-4).
- **Caracteres (`wc -m`):** antes 29.938; después 37.245, dentro del tope de 42.000.
- **Restituido:** unos 7.300 caracteres, en §3.1.1 a §3.1.4, §3.1.6, §3.2, §3.5, §3.6.1, §3.6.2, §3.7.1, §3.7.3, §3.7.4, §5.1, §7.1, §7.2, §8.2 y §8.3.
- **Doble despacho.** Dos revisores con esta misma carta editaron el archivo a la vez, entre las 15:39 y las 15:42. La instancia A escribió la primera versión de este informe a las 15:41. La instancia B había hecho antes cuatro correcciones, marcadas «B» en §4, y después hizo una segunda pasada. Este informe reúne las dos. Se leyó el documento final entero: no hay texto duplicado ni secciones pisadas.

## 2. Completitud

N10 no tiene unidades, temas ni ejemplos propios (`ART` §5.5).

| `grep -oE '(U|T|EJ)-N10[.0-9]*'` | `ART` | Núcleo | Documento |
| --- | --- | --- | --- |
| U-N10.k | 0 | 0 | 0 (sólo el patrón, como negación) |
| T-N10.k.j | 0 | 0 | 0 |
| EJ-N10.k | 0 | 0 | 0 |

Las IDs ajenas (T-N1.1.2, U-N1.1, EJ-N1.1, T-N7.3.3, U-N7.3, EJ-N7.3) son las del piloto de `ART` §8. Faltaba un componente del núcleo, §3.3 «El mapa como caso que funciona», y se restituyó como §3.1.3.

## 3. Anclas abiertas

- **A:** 97 anclas abiertas con `sed -n` y `grep -n`, repartidas en todas las secciones. **Sostienen las 97.**
- **B:** unas 115 anclas abiertas por separado, entre ellas `001:L31-L34`, `R-Narrative-Voice:L30`, `RS:L15-L23`, la regla 1 de la carta 010 y los riesgos 1 y 5 de `00-Nucleos-Y-Cohesion.md` §5. **Sostienen todas.**
- Observaciones: «La unidad de aplicación es el documento» está en L288 de Mesa-De-Expertos y se cita por sección; L280 sostiene la otra cita. `R-Evidences:L33` sostiene «diferenciando hechos de interpretaciones». Las coordenadas `tRC` se cotejaron con la transcripción de R5 (L42, L58, L67, L88-L92, L132), no con las teselas, que son imágenes.

## 4. Correcciones

| Qué | Dónde | Fuente | Quién |
| --- | --- | --- | --- |
| Anclas de «sin dependencias de entrada» y del lector (R1 §2) | §1 | núcleo §1 | B |
| Frase sin fuente («un autor ajeno al diseño puede llenarla») cambiada por la compuerta del paso 1 | §4 | `ART` §8 | B |
| Pregunta 1 elevada a quien pidió, con recomendación (L-4) | §5.3 | `ART` §10; `COH` L-4 | B |
| Paso 4 con el orden de `ART` §4.3 (corte T-22) | §7.2 | `ART` §8 | B |
| Componente «El mapa como caso que funciona», con su tabla | §3.1.3 | núcleo §3.3 | A |
| Columna «Ejemplo literal»; citas completas de `ARQ` | §3.1.1, §3.1.2 | núcleo §3.1, §3.2 | A |
| Mermaid del método, versión de `ART` | §3.1.6 | `ART` §3.1 | A |
| Columna de pregunta guía y textos completos de la plantilla | §3.2 | núcleo §4 | A |
| R2:L90 y `sdk_validado` | §3.5 | núcleo §5.3 | A |
| `REST:L157` y segunda ancla de A CONSTRUIR | §3.6.1 | núcleo §6.1 | A |
| Citas completas de O'Reilly; «con su medida y su rango» | §3.7.1, §3.7.3 | núcleo §7 | A |
| Reglas de nivel; `PC:L57`, `L306` | §5.1 | núcleo §5.4; `ART` §3.1 | A |
| Producción concreta; piloto; PdC, G2 y V-COO en el paso 5 | §7.1, §7.2 | `ART` §7, §8, §9 | A |
| Tabla de fuentes y tabla de rutas rotas | §8.2, §8.3 | núcleo §9, §10 | A |
| «No copia ningún valor de SigmaVial» y «saltos de 10» | §3.1.4 | núcleo §3.4 | B |
| Ancla de «se copia el patrón» (riesgo 5) | §3.1.5 | núcleo §3.5 | B |
| Sujeto del punto 2 («un ejemplo pasa de A CONSTRUIR…») | §3.6.2 | núcleo §6.2 | B |
| Ancla precisa de A CONSTRUIR: carta 010, regla 1 | §3.6.1 | núcleo §6.1 | B |
| «Convenciones que rigen la mesa y no la producción»; «y no sólo el ejemplo» | §3.7.4 | núcleo §7.4 | B |

Verificado sin cambios: K-I.1 a K-I.5, K-NI.1 y las correcciones de `ART` §9 no tocan N10, que no tiene unidades en los incrementos de §7. El piloto de §8 está aplicado. No quedan «Voces», «Control de cambios», tablas K ni IDs H-…. Hay dos mermaid cerrados (cuatro cercas). Los nueve hermanos se nombran como en `ARTIFACTs/Temas/`. No hay frontmatter. No se recortó nada fiel.

## 5. Lo abierto

1. La tabla de opciones A/B/C del núcleo §3.5 (dónde va la pregunta) se dejó afuera como tabla de una K interna; la decisión está en el texto. Si la presidencia la quiere como fundamento para los autores, son unos 900 caracteres.
2. La cuarta entrada del mapa conceptual, por pregunta identificadora, sigue como propuesta: `ART` §8 no decide sobre ella.
3. Las coordenadas `tRC` no se cotejaron con las teselas.
4. **Doble despacho de N10:** la presidencia debería revisar si su orquestación lanzó otros núcleos dos veces.

Sigue: constancia de la WF3b · presidencia
