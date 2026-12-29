Tipo: verificación (carta `EXP2/evidencia/016` §2.2) · Fecha: 2026-12-08 · Fase 1186 · Verificador de la 2.1.1, sin editar

## 1. Los puntos de §1, mirando el texto

| Punto | Dónde está | Estado |
| --- | --- | --- |
| P1 | `ART` §0 (`SPR-DI`, `REACT-CTX`), T-N1.10.8 en §5.1.2, P-ENM-D.2 en §10 con el literal; TR-G1 §9 (L447) | Aplicado. Lo comprobé en la web: la cita de Spring es literal y la página muestra 7.1.0 como «Stable»; la de React también es literal |
| P2 | `ART` §5.2.1 («Plantillas de la guía 2»), TR-G2 §5 (L136), TR-G3 §5 (L148) y §9.4.2, TR-G7 §4-§5, `PLAN` §5.3 (L325) | Aplicado. La copia 2.1 no nombraba las plantillas [E1: `grep`]: por eso se agrega un párrafo |
| Devolución 0002 | `ART` §5.7.1 y §10 (P-N13.2 y P-N13.3); TR-G7 §5 (L138) y §9 | Aplicado. El apartado es una sección de T-N13.7.2, sin tema nuevo. `KUIC` existe en `e63fe48` [E1: `git cat-file -e`] |
| U-5 | `ART` §10 y T-N13.8.3; TR-G7 §8 (L225) y §9 (L254) | Aplicado. Las rutas están en `b5a215a`, descendiente de `e63fe48` [E1: `git merge-base`]. Que la plantilla no trae receptor queda SIN VERIFICAR, como corresponde |
| Guía partida | TR-G7 §8 (L230-L231, fases 1155 y 1180) | Aplicado |
| E1 | `ART` §4.1.1 (L366); TR-C-MAP L66 y L157, que ahora coinciden; `PLAN` §4.1 (L215); `MR` §8 (L226) | Aplicado |
| E2 | `ART` §4.3.1 (L421); `MR` §8 | Aplicado |
| E3 | `ART` RL-6 (L434); `PLAN` §4.3 (L264); TR-G7 §9 | Aplicado como remisión |
| E4 | `ART` §6 (L1431); TR-G7 §9 (L248) | Aplicado con la salida que propone TR-G7 |
| E5 | `ART` §4.1.1 (L371), §5.5 (L1106) y §6 (L1429) | Aplicado: el dueño es T-N8.1.1 |
| E6 | `ART` T-N5.2.1 (L922) | Aplicado. Tiene una pregunta propia y su «qué no es» nombra T-N1.5.3 |
| E7 | `PLAN` §6.3 (L483) | Nota fechada. `ART` L399 confirma N2, N3 y N4 |
| E8 | `PLAN` §3.5 (L182) | Nota fechada. `ART` L934 confirma que T-N5.6.3 es el dueño. TR-G5 no cambia, y el aplicador da el motivo |
| E9 | `ART` §5.8.2 (L1380); TR-G7 §9 (L244) | Se rechaza la propuesta de TR-G7, con motivo y evidencia: Fases-Construccion pone la 1150 (N9) antes de la 1151 y de la 1155. U-N9.5 conserva U-N4.8 |
| E10 | TR-G5 §6 (L172) | Aplicado |
| E11 | `ART` §4.3 (L436); TR-C-MAP §1; `PLAN` §4.3 | Aplicado |

## 2. Los ids de `ART`

- `git diff --no-index` contra `ART-2.1.copia.md`: 25 líneas agregadas y 17 quitadas.
- `grep -o '(U|T|EJ)-N…' | sort -u`: 555 ids en la copia y 555 ahora, con `diff` vacío.
- Filas `^| [UT]-N`: 414 en la copia y 414 ahora.
- La versión es 2.1.1, el estado sigue APROBADO CON DEUDA con la nota de la 1186, y §12 suma la fila 2.1.1.

## 3. Lo privado

En lo agregado a `ART`, el `Plan` y los trazados no aparecen hosts, MyAI, PushDispatch, «de la casa», IP ni contenido de `KB/` [E1: `grep -iE`].

Una sola mención de `KB/`, en la fila de `KUIC`: dice que ese conocimiento «no es de `KB/`». `ART` ya usaba esa sigla en §0 (9 veces) y `ART` no es una guía, así que no es una filtración. Sí contradice lo que dice el informe del aplicador («ninguna línea nombra `KB/`») (inexactitud menor del informe).

«Consulta 44» y los números de fase ya tenían precedente en la copia.

## 4. El `Plan`

No hay una copia del `Plan` tomada justo antes de la 1186. Lo comparé con el respaldo de las 17:55, posterior a la aprobación de las 15:35:
- `git diff --numstat`: 37 líneas agregadas y 0 quitadas;
- las cinco notas «Actualización 2.1.1 (2026-12-08)» están en §3.5, §4.1, §4.3, §5.3 y §6.3; las tablas no cambian.

Conserva el texto aprobado.

## 5. Observaciones que no cambian el veredicto

- Cada trazado que cambió tiene su fila «1.3 · 2.1.1»: G1, G2, G3, G5, G7 y C-MAP. `MR` suma «0.2 · 2.1.1».
- El título de T-N1.10.8 («Para quien viene de otros entornos») no cambia. El id se conserva; el título quedó desparejo con P1 y lo decide la escritura de la guía 1.
- LG-02 y LG-05 1.1 siguen con los textos viejos. Declaradas para la 1187.
- Los desvíos fuera de la carta (`PLAN` §4.1, `MR` §8, TR-G2 §6) están declarados y son coherentes con E1 y E6.

VERDE
