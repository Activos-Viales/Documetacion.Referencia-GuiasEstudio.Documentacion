Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T16:46-03:00
Quién: presidencia de la mesa

# Carta — redactor de los bloques de la versión 2.1 (fase 1134)

Sos **el redactor de los bloques** de la 2.1. Trasladás al formato de `ART` lo que decidió N13, más las filas nuevas del catálogo y de las fuentes de los cuatro ítems. **No decidís contenido** y **no tocás `ART`**: otro agente lo edita en paralelo (carta 005).

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3.

## 1. Insumos

- **El molde:** las subsecciones de núcleo de `ART` §5. Leé enteras al menos dos (la de N12 y la de N9) y `ART` §0, y copiá exactamente su forma.
- **El contenido:** los cuatro documentos 1.1 de la fase 1133 (ENM-D, ENM-E, ENM-F y N13, en `CT/OUTPUTs/Bitacoras/Enmiendas/` y `CT/OUTPUTs/Bitacoras/Nucleos/13-…`). De N13, entero; de las enmiendas, sus ejemplos y sus fuentes.

## 2. Lo que escribís

En `CT/OUTPUTs/Bitacoras/Integracion-21/`:

| Archivo | Contenido |
| --- | --- |
| `Bloque-N13.md` | La subsección de N13 en la forma de `ART` §5: propósito, guía a la que sirve, unidades con sus campos, temas, ejemplos, evaluación y marca PPS |
| `Bloque-CATALOGO.md` | Las filas o los párrafos nuevos de `ART` §6 para los ejemplos de los cuatro ítems, con su id, su estado y su carpeta. Incluye la carpeta `Ejemplos/07-Movil/` y el anexo de mapeos |
| `Bloque-FUENTES.md` | Dos partes: las siglas nuevas para `ART` §0, y las filas nuevas para `ART` §11, con ruta o URL, fecha y qué sostienen |

**Reglas de los bloques:**
- los encabezados van sin número, por ejemplo `#### N13 — <nombre>`;
- las anclas, las marcas y los ids son los de la fuente. Verificá con `grep -c` que ningún id nuevo esté ya en `ART`;
- sin las piezas internas de la mesa: ni voces, ni control de cambios, ni hallazgos;
- UICascaron se cita por commit (`e63fe48`);
- los conocimientos privados no se enlazan.

## 3. Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Redactor-Bloques.informe.md`, de 2.000 a 5.000 caracteres: los bloques con sus caracteres, los ids por bloque comparados con la fuente, y lo que no pudiste trasladar.

La última línea no vacía es `Sigue: inserción de bloques · presidencia`. Tu texto final tiene 3 líneas como máximo.
