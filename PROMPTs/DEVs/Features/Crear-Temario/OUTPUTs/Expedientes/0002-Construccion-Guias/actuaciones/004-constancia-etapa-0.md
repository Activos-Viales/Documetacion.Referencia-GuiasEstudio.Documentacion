| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-08 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Constancia — la etapa 0: trazado, láminas y base técnica

## 1. Corridas incorporadas por cita

| Fase | Workflow | Cartas | Resultado | Medido contra estimado (ktok) |
| --- | --- | --- | --- | --- |
| 1137 (0b) | `wf_a412f1a3-ec6`, de 19:07 a 19:18 | 013 | La rama local `construccion/base-tecnica` en `RG/` (`e822ddf` y `79d501f`, sin push). Turno 858: el SDK 10.0.403 compila `Ejemplos.sln` y las 22 versiones existen. El NU1605 (bUnit frente a WebAssembly 10.0.11) queda para el piloto | 72,6 contra 130 |
| 1138 (0c) | `wf_466b73ae-717` y `wf_99361c54-ced`, de 19:07 a 19:44 | 012 y 015 | Nueve trazados en `CT/OUTPUTs/Bitacoras-Redaccion/Guias/`. La cobertura está completa: 91 unidades y 313 temas, cada uno una vez. La coordinación dio 19 cruces, todos aplicados | 1.216,7 contra 1.070 (1,14×, dentro del tope) |
| 1139 (0d) | `wf_f0284382-615`, de 19:45 a 20:11 | 014 | Las láminas LG-01 a LG-07, LG-ENT y LG-MAP 1.1, con verificador en verde y la regla 5 de render, y LC-00 2.0 con la 2.1 y RL-6, en `CT/OUTPUTs/Laminas/` | 1.117,5 contra 1.135 |

Junto con la 1136 (141,8), la etapa 0 suma 2.548,6 contra 2.500 estimados (1,02×).

## 2. Lo que queda para la revisión de quien pidió (1140)

La nota es `CT/OUTPUTs/Nota-Para-El-PO-Revision-Etapa-0.md`, que se le envió con las diez láminas a las 20:2x. Le pide cinco decisiones:
1. P-ENM-D.2, de qué entornos vienen los pasantes;
2. la plantilla del plan de pruebas, que pasaría a la guía 2;
3. estratos o anillos en las láminas 1 y 2;
4. las etapas en la lámina 3;
5. el artefacto de las láminas 1 y 2, que se unifica en la etapa 6.

## 3. Deuda que pasa a la etapa siguiente

- **Las erratas de la 2.1** salen en una **2.1.1** antes del piloto. Son las de la coordinación (§3, punto 4) y de los trazados, y también P-N13.2 y P-N13.3, ya respondidas (folio 003).
- **De los aplicadores de láminas:**
  - la rama SDD de la LG-05 (pastilla 9 u 11) y el texto de la nota de la LG-05 en el trazado G5;
  - en el trazado C-MAP, la L66 contradice la L157 sobre E3;
  - en qué paso leen RL-1 y RL-2 el complemento de mapas.

  Pasan a la cohesión (etapa 6) o a la 2.1.1.
- **Para el barrido de G5, antes de versionar el `.Documentacion`:** algunas `Revision.md` de las láminas nombran fuentes internas.
- **Antes de publicar `RG/`:** los mensajes de los commits de la rama nombran la fase.

Sigue: la revisión de quien pidió (1140) y el piloto (1141) · presidencia
