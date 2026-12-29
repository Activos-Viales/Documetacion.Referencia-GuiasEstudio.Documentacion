| Fila | Valor |
| --- | --- |
| Tipo | resolución |
| Fecha | 2026-12-12 |
| Autor | presidencia de la mesa, por decisión de quien pidió |
| Corrige | 001 (en lo que dice de publicar) |

# Resolución — devolución 0011: se revoca «Nada de la construcción se publica sin mi revisión» y la publicación pasa a PR automático

## 1. La decisión de quien pidió

Fuente: `Infra/Infra.Documentacion/Mis-Devoluciones/0011-Informe-Agenda-2026-12-12-Repaso/Devolucion-Agenda-2026-12-12-Activos-Viales.md`, ítems N203, N120, N307, N33, N24 y N34. Las respuestas de quien pidió son del sáb 12/12, entre las 16:4x y las 17:0x, y Mi-Claudia las comunicó a las 17:0x.

1. **N203.** Quien pidió no escribió la regla «Nada de la construcción se publica sin mi revisión». La agregó Claude en el segundo prompt, el de la redacción del contenido, y **queda revocada**. Están en `CT/Redaccion-Guias-Y-Ejemplos.md`: la L164 (la regla) y la L113 («como acepté el §9.4 (a)»). La revocación también alcanza al `Plan-De-Desarrollo.md` L503, que la citaba.
   - El archivo del prompt es de quien pidió y la mesa no lo edita. La revocación vale por esta resolución, y la presidencia le avisa a Mi-Claudia que, si quien pidió quiere marcar las líneas en su prompt, lo hace él.
2. **El plan que la reemplaza** (N203, «[MC] Sí, con este plan»):
   - **las guías** (`RG/`) se publican por PR automático, con el barrido de G5 como control;
   - **la mesa** va entera a un repositorio `.Private`, privado, que hace de respaldo;
   - al **`.Documentacion` público** pasa sólo lo que supere el barrido y, de las imágenes, sólo las que cite un documento. La visibilidad se comprueba antes de cada push.
3. **N120.** «Estoy de acuerdo con vos, podés publicar sin que las revise». La revisión de las guías (fase 1164) **pasa a aviso** y no frena la publicación.
4. **N307.** «Es razón pura». La adaptación a la 0.1.6 (fases 1660 a 1665) se reemplaza por **una ronda de actualización** que espera el cierre del tramo 1 de UICascaron (tarea 81) y trabaja sobre la versión que resulte. La regla de publicación es técnica: la decide la presidencia, con su propuesta (`Cohesion/UIC-ACT/Para-Mi-Claudia.md`). La nota a quien pidió llega como aviso. La parte 2 de la guía 7 (1180) sigue esperando a RelevamientoVial (tarea 191).
5. **N33.** `Guides/RestAPI` de Lab-Documentos se publica, y lo hace la sesión de la guía de capa de IA. Cuando esté, la guía 1 la vuelve a citar en la ronda.
6. **N24.** La guía 5 rediseñada y sus láminas quedan aprobadas.
7. **N34.** Keycloak no va: queda teórico, y UICascaron separa la autenticación en piezas opcionales. El ejemplo 10 de la guía 7 muestra el ingreso sencillo en la ronda.

## 2. Lo que hace la presidencia

- **Fases** (tarea 189, cargadas el 12/12 a las 17:1x; las fechas las pone INFRA):
  - **descartadas:** la 1164 y la 1660, 1662, 1663, 1664, 1665 y 1666;
  - **1165 · Pub-RG:** el barrido de G5 y el PR automático de las guías. Va después de la 1679 (restos de la 1499) y queda retasada en 130;
  - **1709 · Priv-1:** el repo `.Private` y todo el `.Documentacion` versionado ahí;
  - **1710 · Pub-DOC:** el `.Documentacion` público, con el barrido y las imágenes citadas. Depende de la 1709 y de la 1694, que hace el inventario de la consulta 58;
  - **1711 a 1716 · la ronda de UICascaron:** depende del cierre del tramo 1 (1232, 1372 y 1695 de la tarea 81) y de la 1165. La 1180 queda detrás de la 1716.
- **La regla de publicación de la ronda** es la propuesta de `Para-Mi-Claudia.md`, ya sin el visto de quien pidió:
  - sale enseguida si quita un tropiezo del camino principal o si la versión citada deja de instalarse; si no, se junta con la próxima;
  - la guía nunca queda más de dos versiones ni más de 30 días atrás;
  - los arreglos chicos salen con aviso.
- **Lo que no cambia:** V1 a V9, el revisor independiente, la regla 1 de §2 de la carta 037 (en lo público no va nada de la bitácora), y ningún secreto, host, IP ni dato personal en lo público.

## 3. Pase

A INFRA, con [PASE]: el repo nuevo y las fases. A Mi-Claudia: la respuesta a la consulta 58 con este plan, y el aviso sobre el prompt. La nota para quien pidió (`OUTPUTs/Nota-Para-El-PO-2026-12-11.md`) pasa a ser un aviso.
