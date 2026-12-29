Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:23-03:00
Quién: presidencia de la mesa

# Carta — redactor de los bloques de unidades nuevas de la versión 2.0

Sos **el redactor de los bloques de unidades nuevas** del temario 2.0. Trasladás al formato de `ART` §5 las unidades que decidieron los ítems de la WF4a. **No decidís contenido:** trasladás lo decidido, con sus anclas. Otro agente edita `ART` en paralelo (carta 030), así que vos **no tocás `ART`**: escribís bloques en archivos aparte, y la presidencia los inserta.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## 1. Insumos

- **Molde de formato:** las subsecciones de núcleo de `ART` §5. Leé al menos dos enteras, por ejemplo la de N8 y la de N5, y `ART` §0, para copiar exactamente su forma: encabezados, campos, tablas de temas, marcas y forma de las anclas.
- **Fuentes de contenido** (sus versiones 1.1 de la WF4a):
  - `CT/OUTPUTs/Bitacoras/Nucleos/11-Agentes-Orquestacion-Skills-Memoria.md`, entero;
  - `CT/OUTPUTs/Bitacoras/Nucleos/12-Capa-IA-Y-Aplicaciones-Conversacionales.md`, entero;
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-A-N1-N5-Comparativo-Y-Pruebas.md`, entero: la unidad del comparativo y las unidades o temas nuevos de N5, si los hay;
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-B-N7-N8-Puente-Y-Alcance.md`, entero: la unidad puente y las unidades o temas nuevos de N7 u N8, si los hay;
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-C-Forma-Caso-Y-Ruta.md`, §3: la convención de la marca PPS y la forma de cada tema en la 2.0.

## 2. Lo que escribís

En `CT/OUTPUTs/Bitacoras/Integracion-2/`, un archivo por bloque:

| Archivo | Contenido |
| --- | --- |
| `Bloque-N11.md` | La subsección de N11 en la forma de `ART` §5: propósito, guía a la que sirve, unidades con sus campos, temas con «qué es», «qué no es» y pregunta, ejemplos, evaluación y marca PPS |
| `Bloque-N12.md` | Lo mismo para N12 |
| `Bloque-PUENTE.md` | La unidad puente de ENM-B, como subsección propia que abre la guía 5: propósito, su tabla de unidades y su tabla de temas, con la forma de `ART` §5 |
| `Bloque-COMPARATIVO.md` | La unidad del comparativo de ENM-A, como subsección propia que abre la guía 1, con la misma forma |
| `Filas-<núcleo>.md` | Para las unidades o temas nuevos que las enmiendas suman a un núcleo existente (por ejemplo, N5): sólo las filas, bajo dos títulos, «Filas de unidades» y «Filas de temas», con las mismas columnas de la tabla de ese núcleo en `ART`. La presidencia las agrega al final de cada tabla |
| `Bloque-CATALOGO.md` | Las filas nuevas del catálogo de ejemplos de `ART` §6, con sus mismas columnas |
| `Bloque-FUENTES.md` | Dos partes: las siglas nuevas para `ART` §0, y las filas nuevas para `ART` §11, con ruta o URL, fecha y qué sostienen |

Reglas de los bloques:
- **Encabezados sin número:** `#### N11 — <nombre>`. La presidencia numera al insertar.
- **Las anclas** son las del documento fuente. Si una sigla no está en `ART` §0, la definís en `Bloque-FUENTES.md`.
- **Las marcas** SIN VERIFICAR, ILUSTRATIVO y A CONSTRUIR van donde las pone la fuente.
- **Los IDs** son los de la fuente; verificá con `grep -c` que ninguno esté ya en `ART`.
- **Sin las piezas internas de la mesa:** voces, control de cambios, tablas K ni hallazgos H-….
- **Largo:** el de las subsecciones comparables de `ART`; N8 es una buena medida. No recortás lo fiel para entrar en un largo. Si queda largo, lo declarás.

## 3. Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Redactor-Bloques.informe.md`, de 2.500 a 6.000 caracteres:
- los bloques, con sus caracteres;
- los IDs por bloque (U, T y EJ), comparados por ID con la fuente;
- lo que no pudiste trasladar y por qué.

La última línea no vacía es `Sigue: inserción de bloques · presidencia`.

Tu texto final tiene 3 líneas como máximo: los bloques escritos, las cuentas de IDs y lo pendiente.
