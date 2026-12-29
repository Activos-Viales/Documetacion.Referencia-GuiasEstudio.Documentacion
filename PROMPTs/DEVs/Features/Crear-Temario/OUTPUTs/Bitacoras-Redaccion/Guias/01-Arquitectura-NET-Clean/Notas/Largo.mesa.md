# Largo: la síntesis de la mesa (fase 1235, rol 5)

Leí las cuatro notas y `Largo.medida.md`. Medí además cada sección (de `### T-N` al siguiente) en los 27 `U-N*.md` de la medida (1.774.940; sin U-N4.10, en escritura). Lo demás es de los lectores y del refutador.

## 1. Diagnóstico

**El largo es, casi entero, lo que las reglas piden. Sobran de 30.000 a 55.000 (1,7 a 3,1 %; estimado).** De 16 propuestas de quitar, 8 cayeron y 8 se sostienen en parte.

| Causa que sobrevive | Caracteres | Firmeza |
| --- | --- | --- |
| «Fuentes»: la URL repetida en el capítulo (70) pasa a sigla | ≈ 18.700 | Medida del rol 2; el refutador no la repitió |
| Versión y entorno: forma corta después de la primera del capítulo | Hasta 15.000 a 20.000 | Techo: 74 de 99 líneas están donde `PL` las pide |
| Paráfrasis entre capítulos | 6.000 a 12.000 | Floja: sale de 15 pares leídos |
| Fórmula «En C1 no hay diferencia» (41 de 50 párrafos siguen con contenido) | 2.300 a 3.700 | Medida |
| Proceso dicho dos veces; «consultada el…» que «Fuentes» ya trae | Pocos miles | Sin medir por separado |

Lo demás es necesario, por estas causas:
- **Parte 4 (665.389; 37 %):** archivos enteros que el lector escribe a mano (M4): 138 bloques, 229.931. Se reimprime el 3,3 %. De las `SALIDA.md` se pega el 6,7 %.
- **Parte 2 (370.963; 21 %):** 217 bloques de concepto, de 1.532 de media. Los que parecían repetidos responden cada vez otra pregunta.
- **Tablas:** el 73 % las pide `PL` §5.2; en la muestra no repiten.
- **Salvedades (522 cláusulas; 64.814, techo):** las pide M5. Bajan con corridas.
- Frente a `MOD`, la sección media lleva 8.056 más: 3.186 de código, 941 de tablas y 3.929 de prosa. `MOD` casi no tiene archivos a mano y trae tres definiciones; las secciones más largas, cinco.

Falló la previsión (6.000 por sección, SIN MEDIR), no el texto. **Con el criterio de calidad, la guía 1 pide sumar más que quitar:** 46 de 59 preguntas guía sin respuesta ni pista (`PL` no la pide; hay 416), U-N2.5 sin una orden para correr lo que manda reproducir, y U-N4.9 con 22 SIN VERIFICAR de navegador, que cierra una corrida con captura.

Las 89 secciones, sin la apertura: mediana 16.554; P10 11.054; P90 25.912; máximo 43.486. Cinco pasan de 30.000 y tres, de 40.000 (T-N4.9.1, T-N4.1.1 y T-N2.5.1). La apertura mide ≈ 4.855 por capítulo, contra 1.228 del piloto.

## 2. Regla para las guías 2 a 7 (líneas para el despacho)

1. El archivo que el lector escribe a mano y el tema enseña va entero, una vez por capítulo (M4). También va entero el archivo del que depende una salida pegada.
2. El archivo que viene de un paso anterior va como `diff`, con su ruta en `RG/` (modelo: U-N3.2:1532), sólo si el capítulo trae la base o da la orden para copiarla.
3. Del archivo de apoyo (ayudante de prueba, hoja CSS) va la parte que la prosa explica, con su ruta, sólo si `RG/` está publicado y el texto manda copiarlo. Hasta la 1165 va entero.
4. Las salidas, como hoy: el tramo que el tema necesita y el puntero a `SALIDA.md`.
5. La fuente va completa la primera vez del capítulo; después, por sigla. La fecha de consulta va una vez, en «Fuentes».
6. La versión y el entorno van completos una vez por capítulo; después, la forma corta («Las de EJ-N4.1; puerto 5082»).
7. Parte 3: el párrafo «En C1» va sólo si hay diferencia. Las filas «No aplica» conservan su motivo.
8. Van a las notas y no al texto: los avisos a la presidencia, lo A CONSTRUIR, «no se midió», «revisión pendiente» y la historia del ejemplo. SIN VERIFICAR queda en su afirmación (M5), una sola vez.
9. Las siglas internas (E1-E7, C1-C5, `PC:`, `ART`) se explican en el texto o no aparecen.
10. La revisión puede sumar lo que enseña o lo que M5 exige. Informa el antes, el después y lo que quitó. Si suma más del 10 % (medido: +3 a +20 %; mediana +9 %), dice por qué.
11. Alarma, no tope: al cerrar, cada sección se compara con 11.000 a 26.000 (P10 a P90 de la guía 1). Fuera de ese rango, la nota de cierre dice el motivo. Con más de 30.000 o cinco definiciones, se evalúa partirla.

Las líneas 2 y 3 no están probadas, y los números de 10 y 11 salen sólo de la guía 1: se miden de nuevo al cerrar la guía 2. La línea 5 pide ajustar la carta 019 §5.

## 3. Qué hacer con la guía 1

| Opción | Costo | Riesgo |
| --- | --- | --- |
| **A. Aceptar el largo y completar lo que falta:** pistas, órdenes de U-N2.5, corrida de U-N4.9 | Una fase de escritura y una corrida; la guía crece | El aparato repetido queda |
| **B. A, más un ajuste mecánico en las costuras** (líneas 5, 6 y 7) | Un script y un `diff` por capítulo; quita 30.000 a 55.000 | Toca texto ya revisado: puede romper un enlace o una fecha que G2 pide |
| **C. Podar en la cohesión** | Ninguna fase nueva | Mezcla dos trabajos en el lector más cargado |
| **D. Cambiar `PL`:** M4 con remisión a `RG/` | Reescribir la parte 4 | Rompe M4 y la lectura suelta; `RG/` no está publicado; se pierde teclear el ejemplo |

**La mesa recomienda B**, limitada a lo que hace un script y verifica un `diff`, sin podar. La paráfrasis va a la cohesión como hallazgo: sólo ella la ve. Partir las tres secciones de más de 40.000 toca el trazado: lo decide la presidencia. D cabe sólo si quien pidió acepta que el pasante copie en vez de teclear. La previsión de las guías 2 a 7 conviene rehacerla con la mediana medida.

## 4. Lo que la mesa no pudo medir

- Si el pasante teclea el archivo o lo copia de `RG/`: de eso depende cuánto exige M4.
- La paráfrasis con otro vocabulario, y cuánto repite la apertura (126.238).
- Los caracteres de las 70 URL repetidas y el techo del entorno: el refutador no los repitió.
- Si las partes 6 y 7 se repiten entre sí (36.189 en tres).
- Los 10 capítulos que faltan, y el costo de cada opción. El practicante leyó 3 de 27.
- `Largo.medida.md` trae dos errores probables: cuenta como comentarios HTML dos tramos de U-N4.1 (≈ 27.000; los reales son ≈ 8.300) y da 9.000 menos de tablas que el rol 3. Además, 51.620 (2,9 %) son marcado que no se ve al publicar.
