# Falta: G1, ajustador (fase 1236)

Capítulos U-N1.0, U-N1.9 y U-N1.1. El script es `diffs/ajuste-G1.1236.py`, con reemplazos exactos y la cuenta de cada uno. Los diffs son `diffs/<capítulo>.1236.diff`. Los bloques de código anteriores siguen iguales, y no se perdió ninguna URL.

## Caracteres (`wc -m`)

| Capítulo | Antes | Después |
| --- | --- | --- |
| U-N1.0 | 46.797 | 48.229 (+3,1 %) |
| U-N1.9 | 79.282 | 82.651 (+4,2 %) |
| U-N1.1 | 48.187 | 49.376 (+2,5 %) |

## Pistas

Las 39 preguntas tienen pista: 8 en U-N1.0, 19 en U-N1.9 y 12 en U-N1.1. También tienen pista las de «¿Cuándo no aplica?». Ninguna pregunta quedó sin pista, y todas se responden dentro de la guía.

Dos preguntas daban la respuesta entre paréntesis: T-N1.9.2, la primera (L10, L22, L26 y L34), y T-N1.9.3, la cuarta. La respuesta pasó a ser una pista que dice dónde buscar. El contenido sigue en la tabla de P1 y en la de T-N1.9.4.

## Órdenes

- **Sumadas:**
  - U-N1.0, T-N1.0.2: la copia con `global.json` y `Directory.Packages.props`, `dotnet test` (pasos 0 y 3) y el `--filter` de la falla provocada (paso 4).
  - U-N1.1, T-N1.1.2: el `docker run` de la corrida 2 de EJ-N1.1. La orden de T-N1.1.1 remite a ese `docker run`.
  - U-N1.9, T-N1.9.2: los pasos 3 a 7 de EJ-N1.17, sacados de las líneas `$` con las comillas de la tabla. «Qué deja» remite a ellos.
- **Faltantes:** ninguna. Nadie manda reproducir EJ-N1.19 (L06/L07), la corrida 3 de EJ-N1.1 ni el paso 5 de los ejercicios de C#.

## Ajuste mecánico

- **Fechas:** salen del cuerpo donde «Fuentes» de la sección ya las trae. Así salieron 12 en U-N1.0, 14 en U-N1.1 y 3 en U-N1.9, más 3 repetidas en «Fuentes» de U-N1.9.
- **Forma corta:** se usa después de la primera mención: *global.json overview* y *The using directive*. En «Fuentes» de la 2.ª sección en adelante, `ARQ` y `MS` van por sigla y el enlace se queda.
- **Entorno:** queda en la forma corta en U-N1.1 (EJ-N1.12, paso 4) y en U-N1.9 (el resultado esperado de EJ-N1.17). El de «Precondiciones», «Dónde» y «Fuentes» no se tocó.
- **«En C1 no hay diferencia»** aparece dos veces en U-N1.1. Las dos se quedan, porque el párrafo dice qué cambia con C.

## Siglas

Se explican la primera vez del capítulo:
- E1 a E7 y C1 a C5: con un enlace al marco, `#mr-escenarios` con `<!-- etapa 6 -->`.
- `ART`: «temario de las guías».
- `ARQ`: en U-N1.1 §1.1.
- `MS`: con el título completo.

En U-N1.9 se trata la apertura (cap. 2) y el cierre (cap. 10) como dos capítulos. No quedan anclas `PC:` ni `ART` L… fuera de un comentario.

## Para la presidencia

- **Fechas de la apertura de U-N1.0:** quedan tres con fecha en el texto: *Nullable reference types*, *Configure language version* y *What's new in C# 14*. La apertura no tiene «Fuentes», y *Configure language version* no está en ninguna.
- **Copia de U-N1.0:** la salida borra `bin/` y `obj/` antes de copiar. La guía no lo pide, porque en un clon limpio no existen.
