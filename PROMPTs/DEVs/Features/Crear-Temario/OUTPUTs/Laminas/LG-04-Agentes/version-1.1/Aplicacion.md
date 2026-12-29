Método: aplicación de la revisión (carta 014, §3.3)
Fecha-hora: 2026-12-08
Quién: aplicador de la LG-04

# Aplicación de la revisión de la LG-04 (versión 1.0 → 1.1)

## Hallazgos

| # | Nivel | Decisión | Qué se hizo y por qué |
| --- | --- | --- | --- |
| H1 | P2 | Aplicado | La nota `GR-NOTA` dice ahora «celdas por completar en el cap. 6». Para que entre en un renglón dentro de Z4 (la primera versión desbordó la zona), los rótulos de fila se acortaron a «Filas blancas: construir · grises: organizar», que repiten las ramas de arriba. La unidad se ancla en `LEEME`, D8: T-N11.6.2, `ART` L1056. No se inventó el contenido de ninguna celda. |
| H2 | P3 | Aplicado | `RAMA-I-EJ` dice «Microsoft Agent Framework en .NET». D6 se ancla en `ART` L1061 (Python, entorno de los ejemplos de N11) y L1051 (T-N11.4.3, MAF por su NuGet `Microsoft.Agents.AI`) y se declara como apartamiento de la regla 3. También se corrigió la fuente del `LEEME`, que decía «C#». |
| H3 | P3 | Aplicado en parte | El subtítulo «quién decide el próximo paso» se queda, porque une la escalera con la P3. D4 declara que se aparta del título de `AIL:L804` («Escalera de agencia · ¿qué puede hacer el modelo?», verificado en la guía). Las flechas 0 → 1 → 2 → 3 (`AIL:L809`) no se suman: el revisor las da como opcionales y los escalones ya marcan el orden. |
| H4 | P3 | Aplicado por la otra vía | Bajar el cuerpo no se puede: el número ya está en 46 px, el mínimo del control de tamaño. La primera prueba, con T4, lo agrandó a 50 px y se descartó. Los diez círculos pasan de 70 a 82 px, todos iguales para no romper la serie (D13). La pregunta 1 pasó a dos renglones, sin choque. |
| H5 | P3 | Aplicado | La leyenda dice «placa negra del recorrido = artefacto que deja la respuesta» (D12). También se probó a sumar «barra negra al pie = guía que sigue», pero la leyenda se salía 18 px de su caja, y se quitó: las salidas empiezan con «→ Guía n» y se leen solas. El estilo de las salidas no cambia, por la familia con LC-00. |
| H6 | P3 | Rechazado | El rótulo empieza con el texto de la carta, y el agregado de formato y origen es el mismo que usa LC-00. El revisor no pide cambios. |

## Regeneración, render y verificación

- `python3 Generadores/lg04.py`: 178 formas, 143 renglones y 12 trazos (eran 142 renglones; +1 por la pregunta 1).
- `verificar_lg04.py`, con `LG04_PRIVADOS` (hosts, MyAI, PushDispatch, la base de conocimientos y «de la casa»): **verde** en los 12 controles y en lo privado, con 39 entradas de inventario. Una corrida intermedia dio rojo (la leyenda se salía 18 px y `GR-NOTA` se salía de Z4), y se corrigió en la definición, no en el verificador.
- Render con la regla 5 de la carta: impresión, 4961 px, en 1,39 s; pantalla, 2400 px, en 1,21 s. No hubo bloqueo.
- Se miró `LG-04-pantalla.png` entero y un recorte del recorrido del PNG de impresión (3180,500, de 1500 × 2200): el 10 tiene aire y ningún texto aparece cortado.
- La definición pasa a `"version": "1.1"`. El generador y el verificador no cambiaron.

## Archivos tocados

`LG-04.def.json`, `LG-04.svg`, `LG-04.png`, `LG-04-pantalla.png`, `LEEME.md` (fuentes, D4, D6, D8, D12, D13, verificación, render y control de cambios 1.1) y este `Aplicacion.md`.
