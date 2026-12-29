# Falta: G3, ajustador (fase 1236)

Capítulos U-N1.4 a U-N1.8. Script: `diffs/ajuste-G3.1236.py` (reemplazos exactos con su cuenta; copia las órdenes y los `Atajo.cs` de las `SALIDA.md` y comprueba cada línea contra ellas). Diffs: `diffs/<capítulo>.1236.diff`. Los bloques de código anteriores siguen iguales y en orden; no se quitó ningún destino de enlace.

## Caracteres (`wc -m`)

| Capítulo | Antes | Después |
| --- | --- | --- |
| U-N1.4 | 60.877 | 63.296 (+4,0 %) |
| U-N1.5 | 64.618 | 67.038 (+3,7 %) |
| U-N1.6 | 41.672 | 45.358 (+8,8 %) |
| U-N1.7 | 53.232 | 56.242 (+5,7 %) |
| U-N1.8 | 15.243 | 15.660 (+2,7 %) |

## Pistas

Las 62 preguntas tienen pista, también las «¿Cuándo no aplica?»: U-N1.4, 16; U-N1.5, 16; U-N1.6, 13; U-N1.7, 14; U-N1.8, 3. Van como subítem `*Pista:*`, con el ancla de la sección y la parte. La «(Pista: la falla 2.)» de T-N1.6.2 pasó a ese formato.

**Sin respuesta en la guía (para la presidencia):** T-N1.5.3, la primera (quitar la regla de la ruta). Sólo se corrió la falla del código repetido. La pista dice que se responde con la corrida de EJ-N1.13.

## Órdenes

- **Sumadas:**
  - U-N1.6, T-N1.6.2: el `docker run` de EJ-N1.11 y los pasos 5, 6 y 7 que pide «Qué deja», con el deshacer de los pasos 6 y 8. El paso 2 ya traía sus órdenes.
  - U-N1.7, T-N1.7.2: el `docker run` de EJ-N1.15 y los pasos 3, 4 y 5 (la copia de EJ-N1.11 en `/tmp`).
  - U-N1.5: los pasos 2 a 4 de EJ-N1.13 ya estaban.
- **Faltantes (para la presidencia):** ninguna `SALIDA.md` trae la orden que escribe el archivo de cada falla (`Atajo.cs` en EJ-N1.11, `TramoQueSeGuarda.cs` en EJ-N1.15), sólo su `cat`. No se inventó. Los dos `Atajo.cs` van copiados del `cat`, y los de EJ-N1.15 ya estaban transcritos.

## Ajuste mecánico

- **Fechas de consulta en el cuerpo:** salieron 2 en U-N1.4, 6 en U-N1.5, 2 en U-N1.6 y 2 en U-N1.7. «Fuentes» las trae.
- **Cita repetida en «Fuentes» o en el cuerpo:** las URL visibles repetidas pasan a la sigla. Son 3 de Lab-Documentos en U-N1.4, 2 de `ARQ` en U-N1.6 y 2 en U-N1.7. En U-N1.5 salieron 3 «(repositorio público, consultado…)» y una cita de Martin. U-N1.8 ya cumplía.
- **Entorno:** casi todo está en «Precondiciones», «Dónde» o «Fuentes», y se queda. Sólo salió «SDK 10.0.400» de la salida V02 de U-N1.5.
- **«En C1 no hay diferencia»:** salió de T-N1.4.3, que no decía otra cosa. Quedan las otras cuatro, que dicen qué cambia o el motivo: T-N1.4.4, T-N1.5.2, T-N1.6.1 y T-N1.7.3.

## Siglas

- Al principio de la primera parte 3 de U-N1.4 a U-N1.7 se suma un párrafo. Explica E1 a E7 y C1 a C5 en una frase cada uno, con enlace a `#mr-escenarios`, `#mr-contextos` y `#mr-lineas`. En U-N1.6, E1 y C2 de la apertura se explican donde aparecen. U-N1.8 ya los explicaba.
- `ART` se presenta como «el temario de las guías» la primera vez, en U-N1.5 a U-N1.8.
- Hay 41 anclas de la bitácora (`PC:`, `PA:`, `PG:`, `FPT:`, `0x_PLAN…:L`, `TR-G1`, `DET`) en `<!-- etapa 6: … -->`. Donde quedaba sola, el texto nombra al Plan de Trabajo de la PPS.

## Para el revisor

T-N1.6.2, tercera pregunta: el paréntesis dice que no se corrió lo que mide la prueba con una referencia sin uso, pero el paso 9 de EJ-N1.11 sí lo midió (la parte 4 lo cuenta). No lo toqué porque es contenido.
