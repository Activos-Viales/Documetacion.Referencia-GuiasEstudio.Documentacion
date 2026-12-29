# Revisión de fidelidad: 01-Arquitectura-Clean-NET-Y-Dependencias

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/01-Arquitectura-Clean-NET-Y-Dependencias.md` (N1, «Arquitectura Clean en .NET y gestión de dependencias»), revisado contra el núcleo 1.1 `CT/OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md`, `ART` 1.2 (§4.4, §5.1.1, §6, §7, §8 y las correcciones de §9) y las filas de `00-Cohesion-Global.md` que nombran N1.
- **Caracteres (`wc -m`):** 29.976 antes y 29.948 después. Las correcciones suman texto; para no pasar de 30.000 se comprimió la redacción sin quitar ninguna ancla ni marca (fila 13).
- **Mandato:** carta 025. Revisión y aplicación en un solo agente, como adaptación de la presidencia.

## 2. Completitud

Se comparó con `grep -oE` sobre `ART` §5.1.1, el núcleo y el documento:
- Unidades U-N1.x: `ART` 9, núcleo 9, documento 9. Sin diferencias.
- Temas T-N1.x.y: `ART` 26, núcleo 26, documento 26. Sin diferencias.
- Ejemplos EJ-N1.x: núcleo 16 (EJ-N1.1 a EJ-N1.16) y documento 16. `ART` §6 da los mismos 16: EJ-N1.1 a 1.10 existentes o externos y EJ-N1.11 a 1.16 A CONSTRUIR.

No falta ningún ID.

## 3. Anclas abiertas

Se abrieron 58 anclas con `sed -n`, `grep -n`, `ls`, `find` y `git show`/`git ls-tree`, repartidas entre las secciones 1 a 8:
- `P:01` L178, L221, L229, L230, L237, L338, L339, L341;
- `P:02` L206, L239, L386;
- `P:05` L65, L81, L83, L198;
- ARQ L13, L51, L55, L150, L166-L168, L255-L258, L260, L269, L299, L437-L441, L467, L469, L544, L545, L548, L1034, L1262, L2405, L2407, L2409-L2424, L2448, L2473/L2482, L2488, L2717, L2722-L2724;
- `FPT` L623-L625; `TST` §2.2 L25-L34; `TAQ` L128, L150, L227;
- `S:03_DOMINIO.md` L52 y L57;
- `OEP` README L93, 30-Organizacion-Interna L28, Referencias L41;
- `LE` ADR 0003 L16 en `1f02f40`, `ArquitecturaTests.cs` en el remoto y ausente del árbol local, `DependencyInjection.cs` L7;
- `KB-PANEL` L149;
- las rutas de `LAB/capturas` (L02-L04, L09-L12, L23, L24, con MSB4006 en L04), `Conceptos-DI`, `MyProject`, `Variantes/FabricaYResultado` y `ADR-plantilla-entorno.md`.

**Sostienen 58 de 58.** Dos matices, que no requieren corrección:
- `P:05:L81` dice «cuentas de la base»; la mención a QGIS sale de L83, que el texto cita junto a la otra.
- ARQ L467 habla del handler con `DbContext`, que es el caso concreto del Scoped dentro de un Singleton.

La frase «manda la primaria» (sección 5) tiene ancla en `COH` L254.

No quedan «Voces de la comisión», «Control de cambios», tablas de K del núcleo ni referencias a H-…. El mermaid abre y cierra (dos cercos). Los enlaces a hermanos usan los diez nombres válidos; «0003-capas.md» es el ADR de Lab-E2E, no un hermano. Están las secciones 0 a 8 con índice.

## 4. Correcciones

| # | Qué | Dónde | Fuente |
| --- | --- | --- | --- |
| 1 | Se agregó el lugar de cada unidad en los incrementos: I0, I1 e I2 | §1.2 | `ART` §7 (tabla y «Las demás unidades…») |
| 2 | Se agregó el tema piloto: T-N1.1.2 con EJ-N1.1, o T-N7.3.3 si no hay cómputo | §1.2 | `ART` §8, paso 2; §9 Q7 |
| 3 | T-N1.2.3: la pregunta propia reemplaza a «apoyo» | §3 | `ART` §5.1.1 |
| 4 | T-N1.4.3: la pregunta propia reemplaza a «apoyo Invariant» | §3 | `ART` §5.1.1 |
| 5 | T-N1.6.3: «esencial en la variante de los ejemplos, K-I.1; en N1, sin fuente; el ADR del proyecto fija la suya» | §3 | `ART` §4.4 K-I.1; §9, corrección 2 |
| 6 | T-N1.7.2: el criterio de L2424 va «con las dos variantes» | §3 | `ART` §4.4 K-I.1 |
| 7 | EJ-N1.14 queda desbloqueado sólo en la variante de los ejemplos | §4.2 | K-I.1 |
| 8 | EJ-N1.16 pasa de `AltaDeBacheo` a `AltaDeTramo` (E1); el bacheo queda como extensión; integración ID-2 con EJ-N8.10 | §4.2 | K-NI.1; §9, corrección 1; `ART` §7 |
| 9 | La decisión del panel que consume la API se presenta como decisión del temario para sus ejemplos, no del proyecto, con la vuelta al nivel del núcleo si el ADR elige la otra variante | §6 | `ART` §4.4 K-I.1 |
| 10 | Insumo de prioridad 3: EJ-N1.16 en ID-2 y PdC-6, ya no «si la integración la adopta» | §7 | `ART` §7 |
| 11 | Diferencias: (2) y (3) se acotan a la variante de los ejemplos; se agregan (7) EJ-N1.16 y las preguntas de T-N1.2.3 y T-N1.4.3 | §8 | `ART` §4.4, §9 |
| 12 | `FPT` es la «fuente primaria del Plan», no «de la T4»; se define `ART` en la cabecera | §0, §8 | `ART` §0 (siglas, L42) |
| 13 | Compresión de redacción: se sacan la línea de lectores, el paréntesis de 2.1, el duplicado de la justificación de nivel de U-N1.0 (ya está en §5), el puntero de 2.2 a T-N1.2.3 (ahora tiene pregunta propia) y frases de enlace | §0 a §8 | Tope de 30.000 de la carta 020 |

## 5. Lo abierto

- **El terminado de I1 frente a U-N1.6.** U-N1.6 se evalúa con el punto 4 («levanta desde cero»), con el tema de entorno. Su unidad, U-N6.5, está en I4. `ART` §7 lo deja abierto para el coordinador (deuda D8, paso 5 de §8). El documento no lo resuelve.
- **El árbol de integraciones demostrativas** de `ART` §7, donde EJ-N1.16 figura en ID-2, es PROPUESTA DEL DISEÑADOR. Si la integración lo cambia, hay que revisar EJ-N1.16 y el punto 4 de §7.
- **Margen de tamaño.** Quedan 52 caracteres hasta el tope. Cualquier agregado de la segunda instancia (por ejemplo, el «qué no es» que falta) obliga a partir o recortar el documento.

## 6. Segunda pasada: restitución por el agregado de las 15:39

Pasada propia de restitución, con el agregado de la carta 025 (tope 42.000). No se rehízo la verificación de anclas de la primera pasada. Se comparó por ID y por campo contra el núcleo 1.1, con `ART` 1.3 por encima (1.3 no cambia nada de N1: sólo el dueño de D8).

- **Caracteres (`wc -m`):** 29.948 antes y 40.849 después. Dentro de 42.000.
- **IDs:** U 9/9, T 26/26, EJ 16/16; sin cambio.
- **Anclas nuevas abiertas:** 13, las que la primera pasada no había abierto: `MAPA:L94`, `N10:L88-L89`, `N10:L213`, `P:00_MASTER-INDEX.md:L91`, `P:01_PLAN-CUERPO.md:L232`, `L339` («justificar la plataforma con fuentes oficiales y ADR»), `L341`, `L386`, `KB-MESA` («Comportamiento no es restricción»), ARQ L2424 nota 2 («y es el único»), ARQ L2488 (cita completa), `TST` L104-L119 y `TAQ` §4.2. **Sostienen 13 de 13.**
- **Restituí 10.901 caracteres**, aproximadamente: §1 y §2, 2.740; §3, 3.150; §4, 1.160; §6, §7 y §8, 3.850.

| # | Qué se restituyó | Dónde | Fuente |
| --- | --- | --- | --- |
| 14 | «Objeto común» de B y C; tabla de capacidades del Plan con su cobertura por unidad | §1.1 | N1 §1.1, §1.2 |
| 15 | Anclas de escenarios (`N10` §3.5, `MAPA` §1.1); perfiles A, B y C; el organismo sin personal en .NET (`P:00:L91`); «Fuera» con su tema; rótulos entidad de ejemplo y tramo | §1.2 | N1 §1.3, §1.4; `ART` §7 |
| 16 | Mermaid con sus etiquetas de arista | §2 | N1 §3 |
| 17 | Cadena con la columna «Artefacto» y los «qué no es» completos; ancla de la condición 3 | §2.1 | N1 §3 |
| 18 | Tabla de apoyo con «Fuente» y clase [E2]; fila Clean, Hexagonal y Onion; OpenAPI como contrato de otros lenguajes | §2.2 | N1 §3 |
| 19 | Nivel por tema (`MAPA` §5, riesgo 7); metodología C con la marca [C] de Spec Kit | §3 | N1 §4 |
| 20 | U-N1.0: `N10:L209`, `L213`, `MAPA:L94`; cita de R2; U-N1.1: prerrequisito; T-N1.1.1: SIN VERIFICAR de la vista 10.0; T-N1.2.1: [E2 vía R6]; T-N1.2.2: tres anclas y la tabla de correspondencia; T-N1.2.3: L178 y «la fuente no lo dice»; T-N1.3.2: cita de Seemann | §3 | N1 §4, §7 (K1, K3, K-N1.b) |
| 21 | T-N1.4.1: DDD táctico (`TAQ` §4.2); T-N1.4.2: «Comportamiento no es restricción», `N10` §3.4; T-N1.4.3 y T-N1.7.2: metodología propia; T-N1.4.4 y T-N1.5.2: L178; T-N1.7.2: cita completa de L65 y ruta de la plantilla; T-N1.7.3: paquetes privados, L104-L119; U-N1.8: ruta y cita completa de L2488 | §3 | N1 §4 y ficha de cada tema |
| 22 | Tablas de ejemplos con tipo, escenario y aporte al caso | §4 | N1 §5, con K-I.1 y K-NI.1 |
| 23 | Tabla de dependencias con las tres diferencias declaradas frente al mapa; K-I.1 con `L232`, `L339` y «el único» | §6 | N1 §6, §7 (K-N1.a); `ART` §4.4 |
| 24 | Plantilla de `N10` §4 y la forma de preguntas de ARQ (F7) | §7 | N1 §8, §10 |
| 25 | Siglas completas (`LD/`, `MAPA`, `N10`, `FPT`, `KB-MESA`) y tabla de fuentes con las citas literales de las dos páginas oficiales | §8 | N1 §9; `ART` §0 |

**No restituido, por decisión de `ART`:** la variante «panel en el proceso» de T-N1.6.3 como opcional (K-I.1 la deja «sin fuente»); el «Reversible» de K2 (lo reemplaza K-I.2); la espera de EJ-N1.14 y EJ-N1.15 a K-N1.a. Tampoco «Voces», «Control de cambios», «Lo que revisé» como sección ni H-….

**Cierre del agregado:** no restituí de menos: todo lo fiel que la primera pasada y el redactor habían comprimido volvió, salvo lo que `ART` reemplaza. El margen hasta 42.000 es de 1.151 caracteres. Lo abierto de la sección 5 sigue igual; el de margen de tamaño queda superado.

Sigue: constancia de la WF3b · presidencia
