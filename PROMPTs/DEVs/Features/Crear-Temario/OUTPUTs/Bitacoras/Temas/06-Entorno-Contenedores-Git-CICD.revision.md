# Revisión de fidelidad — 06-Entorno-Contenedores-Git-CICD.md (N6)

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/06-Entorno-Contenedores-Git-CICD.md`, núcleo N6, «Entorno reproducible, contenedores, Git y CI/CD».
- **Carta:** `evidencia/025`, con el agregado de la presidencia de las 15:39 (tope de 42.000 y restitución de lo fiel). Fuentes: el núcleo 1.1, `ART` 1.3 (§4.3, §4.4, §5.4.3, §6, §7, §9, §10; la 1.3 no cambia nada de N6) y las filas de `COH` que nombran N6.
- **Dos pasadas.** La primera, la instancia del workflow anterior al agregado, corrigió y recortó para entrar en 30.000. La segunda, esta, aplicó el agregado y reescribe este informe.
- **Caracteres (`wc -m`):** 29.968 del redactor; 29.993 tras la primera pasada; **41.134** tras esta. Dentro del tope de 42.000.
- **Restituido:** unos 11.100 caracteres netos sobre la primera pasada, en la cabecera y las siglas, §1 (1.1, 1.2 nueva, 1.3, 1.5), §2.2, §3 (introducción y las seis unidades), §4.1, §5, §6, §7 y §8.

## 2. Completitud

Cuentas con `grep -oE … | sort -u` sobre el documento, el núcleo (§4 y §5) y `ART` §5.4.3 y §6:
- U-N6.x: documento 6, núcleo 6, `ART` 6.
- T-N6.x.y: 20, 20 y 20.
- EJ-N6.x: documento 17 y núcleo 17. `ART` §6 los cubre todos (algunos por rango): 11 existentes y 6 A CONSTRUIR.
- Ficha de hueco H-2: presente, con dueño en N6.

No falta ningún ID. Lo que faltaba eran campos y anclas dentro de los IDs (ver §4).

## 3. Anclas abiertas

Abrí 70 anclas con `sed -n`, `grep -n`, `ls` y `git show origin/main:`: `C:` (11), `A:` (20) y `G:L214`; `GEN` (14, con `L3096` y `L1352-L1355`); `N5X/README.md` (5) y los `experimento.sh` (4); `GHF` (4), `GFE` (2), `GHA` (2); `TUS/compose.yaml` y `Dockerfile` (4); `CONT` (12, con `L17`, `L297` y `L322`); LE (devcontainer, Dockerfile, `ci.yml` y `git status -sb`); el `ci.yml` de LD (`L42`); los núcleos N8 y N2; `00-Nucleos-Y-Cohesion.md:L72`; `verificar.yml`.

- **Sostienen 68.**
- **No sostienen 2:** `A:L417` y `A:L418`. En el Plan, `L418` es .NET y `L419` es PostgreSQL y PostGIS. Se corrigieron en T-N6.1.4 y se declara en §8.2. El núcleo trae el mismo corrimiento.
- Las anclas a `02-…md` y `08-…md` son de los núcleos. Las siglas lo aclaran.
- Marcas: SIN VERIFICAR (versión de PostGIS, licencia de Podman), A CONSTRUIR (prueba de humo, seis ejemplos, H-2) y «sin fuente» (reparto de horas) están donde las ponen el núcleo y `ART`. N6 no usa ILUSTRATIVO ni «sin pregunta propia».
- Sin «Voces», «Control de cambios», tablas K ni hallazgos H-…. El mermaid abre y cierra. Los diez nombres de hermanos existen.

## 4. Correcciones

| Qué | Dónde | Fuente |
| --- | --- | --- |
| Anclas de licencias `A:L419` y `A:L418` | 3.1; 8.2 | Plan, `sed -n 414,424p` |
| U-N6.1 desde el inicio; U-N6.4 → U-N6.5 → U-N5.4; T9–T10; incrementos I0, I1, I4, I5, I6, X | 1.4 | `ART` §4.3 y §7 |
| «Qué no es» de T-N6.1.3; prerrequisito «terminal y editor» | 3.1 | `ART` §5.4.3; núcleo §4 |
| Secretos: dueño N3 (S-8) | 6 | `COH` §5 |
| [C] de U-N6.3 con P-10; L-4; V-OPS | 3.3; 5; 7 | `COH` §7; `ART` §10, §5.4.3 |
| **Restituido:** capacidades del proyecto (1.2) | 1 | núcleo §1.2 |
| **Restituido:** lectura opcional sin evaluación, digest, SQL Server frente a PostGIS, Compose en `A:L422` | 1.5 | núcleo §1.4, §4 y §7 |
| **Restituido:** tabla de la cadena de diez preguntas (concepto, vecino, artefacto, ancla) y cita de `A:L205` | 2.2 | núcleo §3.2, con la redacción de `ART` |
| **Restituido:** nivel por `C:L178`, horas con N10 §8.2, prueba de identificación de N10 §5.5 | 3 | núcleo §4 |
| **Restituido en temas:** cita de GitHub flow; `CONT:L77`, `TUS:L9-L10` y `GEN` A.18; «resuelve» de T-N6.1.4 y T-N6.5.4; escenarios de GHF; «Images are immutable» y `GEN:L1352-L1355`; `CONT:L17`; C2 con `00-Nucleos-Y-Cohesion.md:L72`; «no es» de T-N6.3.4; calificadores de nivel de U-N6.5; `A:L133`; `C:L236`; escenario 03; `A:L466` en T-N6.6.2; `grep` de H-2 | 3.1–3.6 | núcleo §3.3 y §4; `COH` §4 |
| **Restituido:** tipo, salida, SDK con ancla y aporte de cada existente; `git status -sb` de LE | 4.1 | núcleo §5 |
| **Restituido:** `FPT:L625` y U-N5.8 | 5 | `COH` §6, K-I.4 |
| **Restituido:** IDs de `COH` §2.1 y asignaciones S-5, S-7, S-9 | 6 | `COH` §2.1 y §5 |
| **Restituido:** tabla de insumos con cinco prioridades y la línea del piloto | 7 | núcleo §8 |
| **Restituido:** tabla de fuentes | 8.1 | núcleo §9 |

## 5. Lo abierto

1. El corrimiento `A:L417`/`A:L418` sigue en el núcleo N6 1.1. Corregirlo no es de esta carta.
2. La tabla 4.2 da el incremento de cada ejemplo A CONSTRUIR con palabras, como el núcleo. `ART` remite a `NI` §3.2, que no está entre los insumos. No asigné códigos.
3. Prerrequisitos de U-N6.4: el núcleo dice «por ID, cuando esos núcleos los fijen». `COH` §2.1 ya los fijó; la ficha conserva la redacción y §6 da los IDs. Unificar la ficha es decisión de la presidencia.
4. **Restituí de menos, declarado:** no volví a poner la marca ILUSTRATIVO en la cabecera, porque N6 no la usa, ni la frase del redactor «Sin diferencias de fondo en anclas, ejemplos ni niveles», porque ahora §8.2 declara dos anclas corregidas.

Sigue: constancia de la WF3b · presidencia
