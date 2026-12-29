Método: revisión de la lámina (carta 014, §3.2)
Fecha-hora: 2026-12-08
Quién: revisor de la LG-04

# Revisión de la LG-04 · Guía 4 · Agentes, orquestación, skills y memoria (versión 1.0)

## Qué se miró

- `LG-04-pantalla.png` entero y recortes del PNG de impresión (4.961 × 3.508), guardados en `recortes-revision/` (R1 a R4).
- Concepto: `BR/Guias/04-Agentes/Trazado.md` §6 (18 elementos, boceto, «Debe coincidir» con G4 de LC-00); capítulos en §3.
- `python3 Generadores/verificar_lg04.py`: **verde**, 12 controles (inventario, texto, superposición, conexiones, contraste, tamaño, línea sobre texto, sobre sin texto, puertos, decoraciones, coincide-lc00, privado); 178 formas, 39 elementos de inventario.
- Contra `ART` 2.1: sigla MCP textual de §0 (L85); escalera de `AIL:L806-L809` (0 Llamada única · 1 Llamada con herramientas · 2 Workflow · 3 Agente); MCP en T-N11.3.3; «6 unidades, 17 temas» (trazado §3, cobertura); BMAD 7.2.1 «instala módulos as agent skills» (fila T-N11.5.1).
- Familia: misma paleta, DejaVu Sans, carteles verdes y placas negras que LC-00; el bloque G4 de LC-00 (pregunta 9, marcos y ejemplo común) coincide textual. Sin hermana (`PLAN` §5.2).

## Lo que está bien

- Están los 18 elementos, en el orden del boceto; la pregunta de apertura arriba, en cartel verde a todo el ancho: **se entiende en 30 segundos** qué pide la lámina y con qué ejemplo.
- Las diez preguntas con su artefacto, encadenadas y agrupadas por capítulo según el trazado §3 (P1–P2 cap. 1, P3–P5 cap. 2, P6–P8 cap. 3, P9 caps. 4 y 5, P10 cap. 6).
- Nada privado: no hay hosts, MyAI, PushDispatch ni `IA.Knowledge.Base`.
- La flecha «BMAD 7 se instala como skills» va de BMAD Method a Agent Skills, en la rama derecha, como pide el elemento 16.

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Dirección de la corrección |
| --- | --- | --- | --- | --- |
| H1 | P2 | La grilla de `Comparacion.md` muestra 54 celdas vacías con un trazo gris y nada dice que estén por completar. El `LEEME` (D7) dice «por completar», pero en la lámina no está. Quien la mira por primera vez puede creer que falta contenido. | R3; `LG-04.def.json` L1678 (nota bajo la grilla); `LEEME` D7 | Sumar a la nota de L1678 «celdas por completar en el cap. 6 (T-N11.6.2)», o el rótulo «por completar» en la primera fila. No inventar contenido de celdas. |
| H2 | P3 | La línea «Ejemplos: LangChain y Agents SDK en Python; Microsoft Agent Framework en C#» no está entre los 18 elementos del concepto. Se ancla en el trazado §3 (D6). `ART` dice Python para el entorno de los ejemplos de N11 (L1061) y nombra a MAF por su NuGet `Microsoft.Agents.AI` (T-N11.4.3), pero no dice «C#» para MAF. | `LG-04.def.json` L1090; `LEEME` D6 | Anclar D6 en `ART` (L1061 para Python; T-N11.4.3 para MAF) y escribir «en .NET» en lugar de «en C#», o quitar la línea. Declararla como apartamiento de la regla 3. |
| H3 | P3 | El subtítulo de la escalera, «quién decide el próximo paso», es la pregunta 3, no el título de la fuente (`AIL:L804`, «Escalera de agencia · ¿qué puede hacer el modelo?»). Además, los escalones no llevan las flechas 0 → 1 → 2 → 3 del boceto y de `AIL:L809`. La forma de escalera se lee igual. | R2; `LG-04.def.json` L927; `LEEME` D4 | Dejar el subtítulo, que conecta con la P3, y citar en D4 que se apartó de `AIL:L804`. O usar «¿qué puede hacer el modelo?». Las flechas son opcionales. |
| H4 | P3 | En el número 10 del recorrido, las dos cifras ocupan el círculo de borde a borde. El 9 y los demás tienen aire. | R1; `LG-04.def.json` L2117 | Para dos cifras, bajar el cuerpo un 15 % o agrandar el radio del círculo. |
| H5 | P3 | La leyenda dice «placa negra = artefacto que deja la respuesta», pero las salidas «→ Guía 5» y «→ Guía 6» también son placas negras, y no son artefactos. | R4; leyenda | Dar a las salidas otro estilo (contorno oscuro con fondo claro) o acotar la leyenda: «placa negra en el recorrido». |
| H6 | P3 | El rótulo agrega «· A3 apaisado · generada desde `LG-04.def.json`» al texto de la carta («LG-04 · borrador para la revisión de quien pidió · 2026-12-08»). Es lo mismo que hace LC-00 y no estorba. | `LG-04.def.json` L2169 | Sin cambio obligado. Si se toca, el texto de la carta va primero, como está. |

## Veredicto

No hay P0 ni P1. La lámina cumple el concepto y se ve de la familia de LC-00. Para el borrador que va a quien pidió, conviene aplicar H1 y H2. H3 a H6 son de terminación.
