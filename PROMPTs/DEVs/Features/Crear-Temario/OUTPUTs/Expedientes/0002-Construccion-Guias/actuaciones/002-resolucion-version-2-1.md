| Fila | Valor |
| --- | --- |
| Tipo | resolucion |
| Fecha | 2026-12-08 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Resolución — la versión 2.1 del temario y la fase 0a

## 1. Corridas incorporadas por cita

| Fase | Workflow | Cartas | Resultado | Medido (ktok) |
| --- | --- | --- | --- | --- |
| 1136 (0a) | `wf_4cddc886-7cf`, de 16:13 a 16:28 | 001 | Marco de referencia (27.865 caracteres) y plantilla del capítulo (19.688) en `CT/OUTPUTs/Bitacoras-Redaccion/`, borrador 0.2. La refutación dio 15 hallazgos: 11 aplicados enteros y 4 en parte | 141,8 contra 165 |
| 1133 (2.1a) | `wf_06f6fc48-d02`, de 16:45 a 17:16 | 002 a 004 | ENM-D, ENM-E, ENM-F y N13, cada uno con su constructora, su refutador y su aplicador (12 agentes) | 656,9 contra 685 |
| 1134 (2.1b) | `wf_f4eddc4f-854` y `wf_e41d8d00-ced`, de 17:17 a 17:44 | 005 a 008 | `ART` 2.1, con los guiones B2 y B3 de la presidencia (`Integracion-21/Insercion.constancia.md`). La crítica dio 10 hallazgos, todos aplicados | 262,2 contra 375 |
| 1135 (2.1c) | `wf_e91cf917-7af`, de 17:45 a 18:04 | 009 a 011 | La consistencia dio 14 hallazgos: 12 aplicados, 1 en parte y 1 que se derivó al jurado. El Plan suma 10 notas fechadas, sin tocar su texto aprobado. Jurado: **APROBADO CON DEUDA** | 157,4 contra 160 |

Las cuatro fases suman 1.218,3 contra 1.385 estimados.

## 2. Lo que aplica la presidencia

Las cinco son correcciones que el jurado le asigna a la presidencia (`Integracion-21/Veredicto-2-1.md` §8):
- **V-1:** la versión de referencia del SDK `Anthropic` va «SIN VERIFICAR hasta esa corrida», con 13.18.0 como candidata;
- **O-1:** RL-6 toma U-N6.1 a U-N6.6, en `ART` y en la nota del Plan §4.3;
- **O-2:** EJ-N1.20 va después del cierre de U-N2.7;
- **C-1:** el propósito de N13 dice que el aviso se dio;
- **§9:** el dictamen de la 2.1, con D2 62/313, D3 25/313 y 97 A CONSTRUIR, y Npgsql 11.0.0 anotada.

La fila «Estado» de `ART` queda en APROBADO CON DEUDA. **La 2.1 es la versión fija del temario para la construcción:** un error posterior entra como errata a este expediente.

## 3. Cifras de la 2.1

- **Unidades:** 91. N1 tiene 11, N2 9, N3 7 y N4 10, así que la guía 1 tiene 37. Siguen N5 con 8, N6 con 6, N7 con 7, N8 con 5, N9 con 5, N11 con 6, N12 con 9 y N13 con 8.
- **Temas:** 313.
- **Ejemplos:** 196. Son 67 existentes, 25 existentes sin salida registrada, 4 que sólo están en el remoto, 1 externo, 2 externos pendientes y 97 A CONSTRUIR.

No se perdió ningún id de la 2.0. `ART` tiene 346.623 caracteres.

## 4. Lo que se le lleva a quien pidió

1. **Ya se le avisó** (17:16) que la guía 7 es Blazor WebAssembly en un `HybridWebView`, no Blazor Hybrid (P-N13.1). También se le preguntó P-ENM-D.2, de qué entornos vienen los pasantes, con vencimiento el mié 9/12 a las 10:00 y también por Mi-Claudia.
2. **Aviso, la lectura de 9.8 (a), PN-2.** Quien pidió aceptó que la guía 6 «cita como criterio» los tres conocimientos de capa de IA en borrador. Pero esos conocimientos son privados, y AJ-7 y el Plan §5.7 dicen que no se enlazan. La mesa lo lee así: la guía 6 traslada su criterio con ejemplos propios, sin citarlos, y el asistente vial se propone como segundo sistema fuera de las guías.
3. **Preguntas sin vencimiento,** porque la guía 7 todavía no tiene fecha de escritura:
   - P-N13.2: ¿las fricciones con UICascaron van como reportes de consumidor?
   - P-N13.3: ¿los fundamentos de la guía 7 sirven de semilla para conocimientos de MAUI y de Blazor WebAssembly?
4. **Decisión técnica de la presidencia (P-ENM-D.1),** que se avisa. La referencia queda en EF Core 10.0.12 con Npgsql 10.0.3, como excepción declarada. El piloto corre EJ-N2.15 con las dos combinaciones, y la vigente entra sólo si esa corrida lo verifica.

## 5. Deuda y destino

| Deuda | Destino |
| --- | --- |
| D2 (62 temas sin «qué no es») y D3 (25 sin pregunta propia) | Etapa 2, G1 |
| G2 (97 A CONSTRUIR) | Etapas 2 a 4 |
| P-NODE.1 y P-ENM-D.1 | Etapa 0 (base técnica, fase 1137) y piloto (1141) |
| P-ENM-A.1 (conjetura) y P-ENM-A.3 | Piloto y `Directory.Packages.props` |

Sigue: el trazado (fase 1138) y la base técnica (1137), el mié 9/12 a las 09:00 · presidencia
