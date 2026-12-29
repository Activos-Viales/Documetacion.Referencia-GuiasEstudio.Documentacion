Método: retrazado de la guía 5 sobre `Rediseno-N8.md` (carta 028 §3.7, fase 1237)
Fecha-hora: 2026-12-09T10:03-03:00
Quién: retrazador

# Retrazado de la guía 5

**Hecho.** `Trazado.md` 1.3 copiado a `Trazado-2.1.md` antes de tocarlo (mismo md5). `Trazado.md` 2.0 rehecho sobre `RN8`, con las secciones §1 a §10 de los trazados.

| § | Qué cambió |
| --- | --- |
| 1 | Entra por una funcionalidad; la guía 3 deja de ser requisito; foco «C · E1»; E7 sale de las unidades; U-N8.0 se evalúa sobre EJ-N8.18; DoD 1 y 4, fuera del ciclo |
| 2 | 5 unidades y 19 temas en orden de lectura; T-N8.0.2 retirado; una sola línea sobre el equipo, en la apertura |
| 3 | Ruta PPS; ejemplos por tema (entran EJ-N8.16, 8.17 y 8.18; salen EJ-N8.1, 8.2, 8.3, 8.11 y 8.15); fuentes de `SK` con ruta y línea, de `REF`; quién corre los ejemplos (AJ-4) |
| 4 | Guía 4, primera parte; guía 3, sólo contraste; guía aparte |
| 5 | Las tres plantillas pasan a ser las de Spec Kit `v1.4.9`; la constitución deja `Plantilla-CLAUDE.md` |
| 6 | **LG-05E, lámina de la guía; LG-05, complementaria.** Tabla paso → pregunta → lo que deja → tema, con las preguntas literales de `LG-05E.def.json` |
| 7 a 10 | Frontmatter; tandas (EJ-N1.11, desde la primera); SIN VERIFICAR y cruces; MR-5 y PL-7 |

**Decisiones del trazado, que `RN8` no trae:** las preguntas de U-N8.0, U-N8.2 y U-N8.3; la tabla B ↔ C vive en T-N8.1.1; E1 como escenario de U-N8.1; B «no aplica» en los cuatro temas nuevos; los nombres de carpeta de EJ-N8.9 y EJ-N8.17.

**La LG-05E y el temario no dicen igual** (§6; no edité la hoja):
1. La hoja corta las partes entre SK-7 y SK-8; el temario, entre U-N8.3 y U-N8.4, con implement en la parte 1.
2. La hoja dice «converge verifica contra la spec»; después de `REF` 2, converge no ejecuta pruebas.
3. Sus conceptos no llevan id `T-N8.k.j`; §6 da la correspondencia.
4. No dibuja la matriz, la firma ni dos de los tres niveles (`matriz`, `firma`, `anchored` y `as-source` dan 0 en la definición).

**Cruces nuevos** (§9.3): el archivo de la LG-05 en el repo de la guía; el prompt estructurado en la guía 4; `Plantilla-CLAUDE.md` (`ART` §8, ajuste 7), sin fila propia en la errata; `uv` y `specify init` dan 0 en `ART`; T-N8.0.4, sin ejemplo.

**Comprobado.** Los ids `U-N8.k` y `T-N8.k.j` de `RN8` §2 contra el trazado, con `comm`: 25 en cada lado, sin faltantes ni sobrantes (5 unidades, 19 temas y T-N8.0.2, retirado). En el índice, cada tema una sola vez. Sin IP, nombres ni rutas de máquina, ni URL.

**Sin comprobar.** No abrí la web ni el clon de Spec Kit: las citas son de segunda mano (`SKI`, `REF` y `RN8`). No corrí el verificador de la lámina. `DEV`, `PLAN`, `MR` y `PL` los cito por el trazado 2.1, sin abrirlos. No leí la licencia de Spec Kit, que hace falta para copiar sus plantillas.

**Desvío.** El trazado mide 38.129 caracteres. La carta 028 no fija tope; el de la carta 012 era 30.000, y el 2.1 medía 31.881. Crecen §3, §6 y §9.

No toqué `ART`, la errata, `RN8` ni las láminas.
