| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N5 |
| Corrige | — |
| Secciones leídas | Carta 012 entera; `001` entero; `002` §1–§5; `003` entero; MAPA §0, §1, §2 (N5), §3, §4 (K16, K17, K20, K21), §5; N5 entero; su refutación entera; N10 §3.2 (L82-L95), §5.2 (L191-L197), §5.4; `FPT` L612-L626, L744-L765, L1555-L1567, L1801; `TG/README.md` L50-L55; `TUA` L1-L8 e índice; N1 L227 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | Cabecera (L1-L12); §2.1 paso 9 (L152); §3.2 (L265-L280); §3.3 (L282-L294). `Rule-Escalas-De-Juicio` §3.3. IA.Knowledge.Base @ 4947314 |
| Lo que cargué de ellas | Quien aplica verifica (§3.2, L280); un `C` sólo funda una pregunta; la unidad de aplicación es el documento (§3.3); una afirmación de ausencia, sólo con E1 (§3.2) |

# Aplicación — N5 Testing con sus variantes y criterios

Siglas como en N5 (su L12-L19). `FPT` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md` (`fbc6653`); `TUA` = `TG/Pruebas-Unitarias-Y-Arquitectura.md`.

## Índice

1. [Hallazgos y decisiones](#1-hallazgos-y-decisiones)
2. [Comprobación posterior](#2-comprobación-posterior)

## 1. Hallazgos y decisiones

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N5.1 · P1 · E2 | `sed -n` sobre `FPT:L623-L625`: «rendimiento (tiempo de respuesta de los listados), usabilidad (…) y mantenibilidad (dirección de dependencias entre capas y cobertura de pruebas…)». `TG/README.md:L53-L55` nombra carga, contrato, mutación, seguridad y cobertura, no «rendimiento». `PC:L344`: «Unitarias de reglas y autorización … suplantación» | Aplicar | §1 «Fuera de alcance» en tres grupos y capacidades; T-N5.7.3 con las tres métricas (A CONSTRUIR); K20 (seguridad entra); K21 (magnitud sin valor) | `grep -c 'Carga, rendimiento'` = 0. La exclusión de carga, mutación y contrato se apoya en E1: `grep -c -i` en `FPT` de «mutaci», «contrato entre» y «pruebas de carga» da 0 |
| H-N5.2 · P1 · E2 | `FPT:L758-L759`: «una prueba de usabilidad guiada breve —una tarea: dar de alta un tramo y un bacheo— con un usuario de carga del organismo»; L1801 lo repite; L764: «informe de pruebas de aceptación y de usabilidad» | Aplicar | §1 actores; §2 desacuerdo 3; T-N5.7.2; evaluación de U-N5.7; EJ-N5.10 | `grep -c 'sin fuente del Plan'` = 0 |
| H-N5.3 · P1 · E2 | `FPT:L754-L756`: «En el compromiso, las de las escrituras del tramo y del bacheo con la cuenta de la aplicación… las demás, en los Bloques 1 y 2». `FPT:L616`: «el primero, sin datos espaciales» | Aplicar | T-N5.4.2 partido en esencial y complementario; foco de U-N5.4 (C3); pregunta 6 sin «geometría»; EJ-N5.8 sin «código repetido»; EJ-N5.13 con los casos de los Bloques; §1 escenarios (E3 en los Bloques) | `grep -c 'geometría, cuentas'` = 0; «código repetido» sólo en T-N5.4.2 (complementario) y EJ-N5.13 |
| H-N5.4 · P2 · E2 | `FPT:L757`: «Ejecutar las pruebas de aceptación del criterio de cierre del compromiso, con cada prueba vinculada a su historia»; `FPT:L1566-L1567`: «es la prueba de aceptación del plan» | Aplicar | Nuevo T-N5.6.4; objetivo, nivel y evaluación de U-N5.6; pregunta 12; §2 desacuerdo 4; mermaid (nodo AC); EJ-N5.9; §8 prioridad 2 | La automatización sigue opcional sobre la prueba completa, como resolvió la comisión |
| H-N5.5 · P2 · E3 | Contraejemplo reproducido: la pregunta 11 (usabilidad, con una persona) también respondía la 7. `N10:L89` (condición 2, «Discrimina») coincide. `FPT:L1555`: «Una historia de usuario se considera terminada» | Aplicar | §3: la pregunta 7 dice «en cada cambio, sin una persona» y su «qué no es» nombra la usabilidad; la 9 dice «historia» | `grep -c 've cumplida la promesa'` = 0; `grep -c 'una tarea está hecha'` = 0 |
| H-N5.6 · P2 · E2 + E4 | `PC:L236`: «Docker: base, API y panel en contenedores levantados juntos»; `FPT:L1562`: «levanta con contenedores desde cero». `grep -i testcontainers` en `FPT` = 0 y en R1-R6 = 0: el agregado es de la comisión | Aplicar | §2 desacuerdo 2 (compose esencial, Testcontainers opcional y declarado agregado, sin medición previa); T-N5.4.3; EJ-N5.8; §6 fila N6; §8 prioridades 1 y 6 | `grep -c 'dos variantes'` = 0; `grep -c 'medición aislada'` = 0 |
| H-N5.7 · P2 · E1 | `grep -c 'Pruebas-Unitarias-Y-Arquitectura' 05-…md` = 0 (antes). `TUA:L5` coincide («La definición operativa de «unidad»», «el criterio para elegir el doble»). `git ls-tree -r 1f02f40` lista `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs`; `ls` en el clon: no existe. `01-…md:L227`: «opcional la prueba de arquitectura (el Plan no la pide)» | Aplicar | Sigla `TUA`; U-N5.2 con el material (§3.1 L98, §5.2 L246) y en T-N5.2.2; nuevo EJ-N5.14 (sólo en `LE@1f02f40`); §6, fila N1 con diferencia declarada que decide la integración | `grep -c 'Pruebas-Unitarias-Y-Arquitectura\|TUA'` = 8 |
| H-N5.8 · P2 · E2 | `N10:L195`: «la identificadora de cada concepto y al menos dos guías». U-N5.8 no tenía identificadora ni metodología; T-N5.5.3 no tenía preguntas | Aplicar (se completa, no se funde) | Pregunta 13 (ancla `FPT:L625`) y metodología B/C en U-N5.8; T-N5.5.3 con identificadora (la 7) y dos guías que ya formula la base (`TUA:L354`, `L368`) | Las dos guías son títulos literales de `TUA` (`grep -n '^#'`) |
| H-N5.9 · P3 · E2 | `P:indexes/00_MASTER-INDEX.md:L13-L14`: plan T-24 «sin horas por tarea»; `PC:L326` es del corte T-22 | Aplicar | §4 «Horas»; §2 fila V-ACA; nivel de U-N5.7; §8 prioridad 4 | `grep -c 'corte T-22'` = 5 |

## 2. Comprobación posterior

- **Clase C:** ningún hallazgo es de clase C, así que no hace falta una sección «Preguntas abiertas».
- **Rechazos:** ninguno. Las nueve evidencias se sostienen, abiertas o con el comando corrido de nuevo el 2026-12-06.
- **Autocontenido:** cada cambio se llevó a todas sus menciones: siglas, alcance, voces, mapa, cadena, fichas, ejemplos, dependencias, filas K, insumos y fuentes. Los restos de texto viejo dan 0 en `grep -c`.
- **Sin contenido nuevo no pedido:** las preguntas 12 y 13 y T-N5.6.4 responden a H-N5.4 y H-N5.8. EJ-N5.14 responde a H-N5.7.
- **Forma:** índice con 11 secciones; §11 «Control de cambios» (1.0 comisión, 1.1 esta aplicación); última línea `Sigue: integración (WF3) · presidencia`. No se ejecutó código.
- **Para la integración:** el nivel de la prueba de arquitectura (N5 la toma para la métrica de `FPT:L624`, N1 la marca opcional) y la diferencia con N7 sobre la aceptación automatizada.

Sigue: integración (WF3) · presidencia
