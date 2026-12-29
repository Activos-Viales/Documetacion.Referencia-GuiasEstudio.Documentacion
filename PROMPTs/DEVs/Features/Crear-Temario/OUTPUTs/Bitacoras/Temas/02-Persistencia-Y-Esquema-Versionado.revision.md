# Revisión de fidelidad — N2 «Persistencia y evolución versionada del esquema»

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/02-Persistencia-Y-Esquema-Versionado.md`.
- **Carta:** `evidencia/025` con su agregado de las 15:39 (tope de 42.000 y restitución), leído antes de empezar. Fuentes: núcleo N2 1.1; `ART` §4.4, §4.6, §5.1.2, §6, §7 y §9 (el archivo está en la versión 1.3; la carta dice 1.2); `COH`, filas que nombran N2.
- **Caracteres (`wc -m`):** 29.996 antes y 41.092 después.
- **Restituido:** unos 11.100 caracteres en §0, §1, §2, §3 (las seis unidades), §4, §6, §7 y §8.

## 2. Completitud

Comparación con `grep -oE` entre `ART`, el núcleo y el documento:
- **U:** 6 de 6 (U-N2.1 a U-N2.6).
- **T:** 19 de 19 (T-N2.1.1 a T-N2.6.2).
- **EJ:** 14 de 14 (EJ-N2.1 a EJ-N2.13, más EJ-N2.I). `ART` §6 los abrevia en rangos.

No faltaba ningún ID. Sí faltaban campos de la ficha de `N10` §5.2: metodología con B y C, y ejemplos de cada unidad. Los restituí desde el núcleo.

## 3. Anclas abiertas

Abrí 74 anclas con `sed -n`, `grep` y `ls`:
- Plan: 24.
- `MSV`, `ESQ`, `EFL`, `VPI` y `EXC`: 25.
- `ARQ`: 10.
- `LAB`, `LD` y `LE`: 10.
- `IN`: 3.
- `S:`: 2.

Las 74 sostienen. Tres matices:
- `ARQ:L1717`: «Domain no cambia de huella» no es literal. Resume la comparación de la huella SHA-256 antes y después, y el núcleo trae la misma redacción.
- `EFL:L126-L127`: el rechazo de migrar al arrancar está sólo en L127. Ajusté el ancla.
- `NPG-NTS`: no sostenía. El redactor escribió «desde EF 6.0 la extensión se instala sola», pero la cita del núcleo dice lo contrario: con EF 6.0 hay que instalarla y las versiones posteriores lo hacen solas. Restituí la cita literal.

No volví a abrir las anclas web (`MS-*`, `NPG-NTS`, `PG-DUMP`) ni las secciones de los relevamientos `R1` a `R6`: las tomé del núcleo, consultadas el 2026-12-06.

## 4. Correcciones

| Qué | Dónde | Fuente |
| --- | --- | --- |
| Sigla `R1`…`R6`; rutas exactas de `…/` | §0 | Núcleo §5; `Bitacoras/Relevamiento/` |
| Condición de carga y regla del padre; `EFL` como realización y `VPI` como contrato; `EFL:L72`; `MSV:L435`; límite de `EFL`; laboratorio frente al Plan (fase) | §1.1 | `ART` §5.1.2; núcleo §7.1-§7.2 |
| Tabla de capacidades 5, 12, 13 y 14; citas de los actores; SQLite al cliente MAUI | §1.2-§1.3 | Núcleo §1.2-§1.4 |
| Lugar en el recorrido: T3, T6–T7 e incrementos I0, I2 a I6, corte T-22 | §1.3 | `ART` §4.3 y §7 |
| Aristas a Testing, Mapas y Entorno (se había perdido MIG → Entorno); cadena de preguntas con sus artefactos | §2 | Núcleo §3 |
| DoD 3 literal y prueba de identificación | §3 | Núcleo §4 |
| Nivel, evaluación, ejemplos y metodología B/C | U-N2.1 a U-N2.6 | Núcleo §4.1-§4.6 |
| Contenidos de `IN/` con su nivel (L126-L136, L139-L146) | T-N2.1.1-T-N2.1.5, T-N2.3.1 | Núcleo §4.1, §4.3 |
| Citas literales de `MS-TRK`, `MS-APL` (actualización local, script, *bundle*), `MS-SEED`, `MS-QF` y `PG-DUMP`; corrección de `NPG-NTS` | §3 | Núcleo §4 |
| `ESQ:L50` en T-N2.3.4; EJ-N2.5 en T-N2.3.3 | §3.3 | Núcleo §4.3 |
| Dueño del respaldo (este tema) y voz V-OPS | U-N2.6 | `COH` S-10; `ART` §3.3 |
| Tablas de ejemplos con tipo, escenario y cita de EJ-N2.4. El «(E1)» del estado se confundía con la clase de ancla. Columna «Inc.»; EJ-N2.11 sin T-N2.2.2, que el núcleo no le asigna; SRC ILUSTRATIVO en EJ-N2.10 | §4 | Núcleo §5; `ART` §7; `ART` §4.6, P-11 |
| U-N7.3 y diccionario v1 en «Toma» | §6 | `COH` P-7 y fila U-N2.1/U-N2.4 |
| Insumos con sus dependencias; preguntas 2, 3 y 4 alineadas con P-14, P-11 y L-5 | §7 | Núcleo §8; `ART` §4.6 |
| Npgsql sí y PostGIS no en LD; referencias de las diferencias corregidas | §8 | Núcleo §10.2 |
| Línea en blanco antes de §5 y antes de §7 | forma | Carta 020 |

**Forma.** Las secciones 0 a 8 tienen índice. El mermaid abre y cierra su bloque. Los enlaces a hermanos coinciden con los diez nombres de la carta. No quedan «Voces», «Control de cambios», tablas de K ni H-…. Las decisiones K-I.1 a K-I.5, K-NI.1 y las correcciones de §9 no tocan a N2. La ficha de excepción de P-6 sigue aplicada.

## 5. Lo abierto

1. La columna «Inc.» de los ejemplos A CONSTRUIR sale de la unidad de cada ejemplo. `ART` §7 da incrementos por unidad y sólo nombra a EJ-N2.I (I5). Que la presidencia confirme esa derivación.
2. `ART` §7 deja abierto que el terminado de I1 pide el punto 5 de la definición de terminado (fecha y autor) mientras U-N2.5 está en I4. Lo decide el coordinador (deuda D8); el documento no lo toca.
3. La fase del producto sigue SIN VERIFICAR (pregunta 1). Por eso T-N2.3.4 sigue opcional y T-N2.3.2 complementario.
4. La carta 025 nombra `ART` 1.2, y el archivo está en 1.3. Verifiqué contra la 1.3.

Sigue: constancia de la WF3b · presidencia
