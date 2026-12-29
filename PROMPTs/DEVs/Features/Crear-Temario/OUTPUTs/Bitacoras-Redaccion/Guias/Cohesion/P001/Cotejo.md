# Cotejo P001 (0.4.1)

2026-12-20 15:29. Rama `construccion/2.5`, HEAD `04ec1d8`, status limpio al empezar.

## Cambios

| Archivo:L | Decía | Hoy (fuente) | Cambio |
| --- | --- | --- | --- |
| Guion:147→149-150 | parte 2 de la 7 «todavía no está» | escrita, U-N13.8; falta lo que UICascaron no ofrece (CL `#cl-0-4-0`; README §8) | dos partes escritas + «A CONSTRUIR» |
| Guion:170→173 | resumen: falta la parte 2 | ídem | ídem |
| Guion:193→194 | reparto SDD «todavía no lo tenemos… guía aparte» | guía 8 desde 0.1.0 (README §4) | remite a la 8 |
| Guion:+83 | 1: sin la persistencia nueva | T-N2.7.6, 2.8.4, 2.8.5 (CL `#cl-0-2-0`; temario) | una frase |
| Guion:+138 | 6: sin búsqueda | T-N12.4.4, 12.4.5 (ídem) | una frase |
| Plan-SDD:174 | «A CONSTRUIR (guía SDD en equipo)» | guía 8: T-N14.5.1, T-N14.2.2, U-N14.6 (temario; guía 8 L3561) | remite con enlaces |
| LP-portada.def.json:12 | «temario 2.1» | 2.2 (README §1) | sin versión, no envejece |
| LEEME:51 | ecosistema IA local no está en LG-06 | LG-06.svg trae «Tu ecosistema de IA local» | recorte A CONSTRUIR |
| CHANGELOG | — | — | `cl-0-4-1` |

Sin cambio, cotejado: 98 unidades (CL 0.2.0), 37 capítulos de la 1, 6 de la 4 y de Entorno (README §4); ids de planes, instructivo y LP-* (6: T-N14.2.1, 14.2.4, 14.6.1, U-N8.2-8.4) existen; RL-1 a RL-6 de la 05 = Rutas §2. El guion no cita 342/347. Los CSV no tenían texto afectado: no se regeneran.

## Láminas

- verificar.py antes y después: `RESULTADO: ok` (33 láminas, 22 archivos y 987 textos sin prohibidos, 0 celdas pendientes).
- Pizarras cambiadas después del 12/12: LG-01 (16/12), LG-06 (15/12), LG-07 (20/12). LC-00, LG-02/03/04/05/05E/08/ENT/MAP no. Regenerados con `recortes.py` 09, 19 y 21: idénticos al píxel (bbox de diferencia None); su zona no cambió.
- Regenerada con `nuevas.py LP-portada`: 01 (pie sin versión del temario).
- Vistas: 01, 03, 04, 05, 20, 21, 31, 32. 20 dice «8 unidades · N13»: vale. 31 y 32 salen del plan de la práctica, no de las guías.

## Para resolver arriba

1. La lámina 04 (LC-00) dice «200 ejemplos; 117 con su salida». La 0.2.0 a 0.4.0 sumaron ejemplos (EJ-N2.19, EJ-N12.27, EJ-N13.12, 13.13); LC-00 no cambia desde el 12/12. Es pizarra de guía: no se tocó. Cuenta SIN VERIFICAR.
2. Recorte del bloque «Tu ecosistema de IA local» de LG-06: sumarlo cambia el orden (33 → 34, `orden.json`, verificador). No se hizo, por la forma fija.
3. README §4 dice «La versión vigente es la 0.4.0»: con la 0.4.1 queda vieja. No es de esta parte.
4. Respaldo de lo tocado: `scratchpad/p001-respaldo/cotejo/`.
