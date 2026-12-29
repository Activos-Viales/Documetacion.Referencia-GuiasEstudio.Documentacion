# 03-Metodos-Y-Marcos/README.md · revisión (fase 1160, unidad 3)

Fecha: 2026-12-09, 20:50. Voces: revisor de la especialidad (arquitectura y método, que no escribió), V-EDL y V-NOV. Sin cómputo. Umbral PROPUESTA (PP-2): no aprueba ni rechaza. Hay una nota por archivo, como en la escritura: esta, `Glosario.revision.md` y `Listas-De-Verificacion.revision.md`.

**Lo que contrasté.** `ART` §3.2 (L236-L253) y la tabla CON (L1545-L1558); `TR-G5` §1, §5, §9.4 y §10; T-N8.1.3 (partes 1 y 2) y T-N8.0.3 (respuesta); la apertura de U-N1.9 y `TR-G1` §2 (U-N1.9 es el capítulo 2, después de U-N1.0); `MR` §4 y §7; `RG/03-Metodos-Y-Marcos/` y `RG/02-Mapa-Conceptual/` (`git ls-files` y árbol de trabajo); `Preguntas-De-Consulta.md` de la unidad 2; el Profile, L48-L49.

**Verificado sin hallazgo:**
- **Ids:** los 16, con `grep '^#\{2,3\} <id>' BR/Guias/*/U-*.md`, están todos.
- **Línea C:** los nueve pasos y sus glosas son los de `TR-G5` §9.4. `converge` tiene su corrida (`RG/Ejemplos/05-SDD/EJ-N8.9-…/SALIDA.md`, «hasta "Converged"»).
- **«Lo que no cambia entre B y C»:** coincide con la fila «Fijo en los dos» de `ART` §3.2.
- **Las letras A, B y C:** la advertencia está respaldada por `MR` §4, «Atención con A, B y C». Las anclas `#mr-lineas` (L183) y `#mr-actores` (L102) existen.
- **Ejemplos:** EJ-N1.18, EJ-N8.12 y EJ-N8.18 están en `RG/` con su `SALIDA.md`. `Integracion/ID-2-…/` no trae `Comparacion.md`, así que EJ-N8.10 va bien como A CONSTRUIR.
- **Marca «guía 5 sin aprobar»:** a las 20:50 la bitácora no registra ningún «Cierra la 1240», así que corresponde la marca (despacho, opción «sin el OK a las 19:00»).
- **G1 de pieza:** el índice usa los slugs de GitHub con tilde, que valen; el mermaid es válido; no hay frontmatter, como corresponde a una pieza.
- **Barrido** fuera de comentarios: no aparecen K-, P-, AJ-, fases, turnos, hosts, `ART` L… ni fuentes privadas.

## Hallazgos

1. **P2 · L41, «CON-2 empieza aquí».** Según `ART` L1546, el recorrido de CON-2 es «Guía 3: U-N7.4 (T-N7.4.2, T-N7.4.3) → guía 1: T-N1.9.3 […], T-N1.9.4 […], U-N1.5 […]». Es decir, empieza en la guía 3. La frase siguiente del README («pasa por este capítulo») contradice el rótulo. **Dirección:** «CON-2 pasa por aquí: llega desde U-N7.4 (guía 3) y sigue en U-N1.5», con su remisión. Si suma, agregar media línea para CON-8, la paráfrasis «¿Cómo se identifican las clases?», que entra por la apertura de U-N1.9 (`Preguntas-De-Consulta.md` L80).

2. **P3 · L25, la cadena de Spec Kit.** El README lista nueve comandos «que la persona corre de a uno», sin decir cuáles son optativos. T-N8.1.3 dice: «Seis pasos forman el mínimo, tres son revisiones opcionales»; en su respuesta: «con clarify, checklist y analyze como revisiones opcionales». Así como está, el novato lee nueve pasos obligatorios. **Dirección:** un paréntesis que diga «clarify, checklist y analyze son revisiones optativas ([T-N8.1.3])».

3. **P3 · §3 y Profile L48 («criterios para elegir»).** En §2 el README da su criterio: el esquema clásico «es una arquitectura legítima» con pocas reglas. En §3, en cambio, sólo remite. **Dirección:** una línea que resuma la respuesta de T-N8.0.3, sin un criterio nuevo: «el trabajo de construcción grande se especifica, y el cambio chico puede quedarse en un issue y un PR», con su remisión.

4. **P3 · L29, «Cómo trabaja un equipo entero con SDD no es tema de la guía 5».** La frase es correcta, y no nombrar la guía de SDD en equipo es lo que pide el despacho. Pero esa guía existe en `BR/Guias/08-SDD-En-Equipo/` y entra en la cohesión (1163), y sin una marca la remisión se pierde. **Dirección:** agregar `<!-- etapa 6: la guía de SDD en equipo entra en la cohesión; remitir aquí -->`.

5. **P3 · §4, la tabla de archivos (para la presidencia).** En el árbol de trabajo de `RG/03-Metodos-Y-Marcos/` está `ej-n8-12.sh`, sin seguimiento en git: `git ls-files` lista sólo cuatro archivos. `Tradicional-Frente-A-SDD.SALIDA.md`, que está modificado sin commit, lo cita en las L10 y L71 como «al lado de este archivo». Si entra al commit, la tabla de §4 necesita su fila. Si no entra, la `SALIDA.md` apunta a un archivo que no existe. **Dirección:** la presidencia decide si entra con el commit de la 1153. Si entra, se agrega la fila «`ej-n8-12.sh` · el guion que comprueba las anclas de EJ-N8.12 · T-N8.1.1».

## G1, G3, G4

- **G1:** cumple la forma de pieza: resume, remite y no lleva las siete partes (`PL` §11 no la cubre, y la nota de escritura lo declara).
- **G3:** fuera de los hallazgos 1 y 2, lo que el README afirma coincide con `ART` §3.2, con `TR-G5` (que manda, según el despacho) y con los capítulos.
- **G4, lectura crítica:** con el README solo, un novato distingue las tres líneas y sabe adónde ir para cada comparación. Lo que le falta es el criterio de elección entre B y C (hallazgo 3).
