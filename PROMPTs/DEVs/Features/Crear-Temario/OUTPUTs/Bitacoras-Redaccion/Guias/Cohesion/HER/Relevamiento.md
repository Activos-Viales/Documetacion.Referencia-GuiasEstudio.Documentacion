# HER · Relevamiento: qué le sirve a un grupo que hereda

Dom 20/12/2026, sobre origin/main. Propuesta para el PO (D110); el repo no se tocó.
Rutas: RL `02-Mapa-Conceptual/Rutas-De-Lectura.md`; MR y CE `01-Marco-De-Referencia/Marco-De-Referencia.md` y `Caso-De-Estudio.md`; G1 `Guias/01-Arquitectura-NET-Clean/`; G8 `Guias/08-SDD-En-Equipo/`; ENT `Guias/Complemento-Entorno-Contenedores-Git-CI/`; P1 `Presentaciones/Presentacion-001/`.

| Pieza | Dónde | Le da al que hereda | Le falta |
|---|---|---|---|
| Rutas | RL §2 | RL-5, consulta puntual, para retomar un tema | Ninguna ruta «recibo un sistema»; RL-1 es «empiezo de cero» |
| Ruta PPS | RL §6.1, §6.3 | T9 «Manual, guía, diccionario final y traspaso», h 52–57 | T1 a T5 suponen relevar y armar el esqueleto; la fila T9–T10 da sólo T-N6.5.4, H-1 y H-2 |
| Traspaso | `Ejemplos/03-Tradicional/` EJ-N7.6, EJ-N7.10 | Nombran el «informe de traspaso» | Sin capítulo, plantilla ni criterio |
| Incrementos | MR §5; RL §6.6 | I6 e I7 (Bloques 1 y 2, hasta 136 h): trabajo natural del grupo siguiente | No hay etapa «tomar lo de otro»; I0 es «del problema a la lista» |
| Perfiles | MR §4 | A red, mapa y respaldo; B inventario; C acceso | Atados a los tres practicantes; sin dueño saliente ni entrante |
| Lo no decidido | CE §4.5, §8 | Pendientes heredables: regla de codificación, RH/RI, historias de Bloques 1 y 2 | No se presentan como deuda para quien sigue |
| ID-1 | `Integracion/ID-1-Compromiso-Desde-Cero/README.md` | Etiquetas id1-i1 a id1-i5, INSTALACION.md, `probar.sh`, aceptación HC-1 a HC-9: el estado que se entrega | PdC-1 prueba levantar desde cero, no continuar sobre id1-i5 sin sus autores |
| Código ajeno | G1 U-N1.9 (esencial), EJ-N1.17 | Leer un alta ya escrita sin cambiarla y marcar dónde duele | Es el esquema clásico, no un Clean de otro grupo |
| Base existente | G1 T-N2.8.5, EJ-N2.19 | Línea base sobre una base heredada con datos | Complementario: fuera de las 60 h |
| ADR | G1 T-N1.7.1, T-N1.7.2, EJ-N1.15 | El porqué de cada decisión | La Plantilla-ADR está sólo en EJ-N12.24 (guía 6) |
| Equipo | G8 T-N14.4.3, T-N14.6.4; G8 `Plantillas/` | Spec revisada, CODEOWNERS, ruleset, `requerimiento.yml` | «Sin fuente en el Plan»; dueños del mismo grupo |
| Manuales | ENT T-N6.5.4; H-1 (G1 …-4-Panel), H-2 (ENT) | Instalación, usuario por nivel, manual técnico | H-1 y H-2: «todavía no enseñan a producir» |
| Presentación | P1 `Guion.md` §6, §7; `Plan-Ejecucion-*.md` | Alcance, «Terminado quiere decir seis cosas», registro de avance | «Ustedes tres», sprint 1, specs 001 a 004 y Jira desde cero |

**Huecos más grandes**
1. No hay ruta ni etapa para heredar (RL §2; MR §5).
2. El traspaso de T9 no tiene pieza que enseñe a producirlo ni a recibirlo (RL §6.3; EJ-N7.6).
3. ID-1 prueba «desde cero» (PdC-1), no «continuar sin los autores».
4. Lo de recibir (T-N2.8.5, G8) es complementario o «sin fuente en el Plan».
5. Perfiles, P1 y planes suponen un grupo único que arranca.
