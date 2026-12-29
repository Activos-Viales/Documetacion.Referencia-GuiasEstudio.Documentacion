# Revisión de fidelidad — N3, Web API REST, identidad y autorización

## 1. Cabecera

- **Objeto:** `CT/ARTIFACTs/Temas/03-Web-API-Identidad-Y-Autorizacion.md`.
- **Fuentes:** núcleo N3 1.1 (`CT/OUTPUTs/Bitacoras/Nucleos/03-Web-API-Identidad-Y-Autorizacion.md`); `ART` 1.3 §0, §4.3, §4.4, §5.1.3, §6, §7 y las correcciones de §9; filas de `COH` que nombran N3 (§2.1, §5 S-1/S-8, §6 K-I.1, §7 P-9/P-12).
- **Caracteres (`wc -m`):** antes 29.954; después 40.743 (tope del agregado de las 15:39: 42.000).
- **Restituido:** 10.789 caracteres netos, de §1 (tabla de capacidades, escenarios C1-C3, actores, «fuera del tema» completo), §2 (columna «Entrega al siguiente» y cierre de la cadena), §3 (guías, cierres, metodologías y criterios de calidad recortados en las siete unidades), §4 (tipo, estado y aporte de cada ejemplo; compuerta completa), §6 (tabla de dependencias), §7 (insumos 3 y 6) y §8 (siglas con ruta, URL completas y tabla de fuentes).

## 2. Completitud

Cuenta por ID con `grep -oE … | sort -u` sobre el núcleo, `ART` §5.1.3 y §6, y el documento:

| Tipo | Núcleo | `ART` | Documento |
| --- | --- | --- | --- |
| U-N3.x | 7 | 7 | 7 |
| T-N3.x.y | 20 | 20 | 20 |
| EJ-N3.x | 15 | 15 (§5.1.3 por rangos; §6 completo) | 15 |

No faltaba ningún ID. Sin «Voces de la comisión», «Control de cambios», tablas de K ni referencias H-… (`grep -c` da 0). El mermaid abre y cierra (2 cercos). Los nueve hermanos citados existen en `CT/ARTIFACTs/Temas/`. Índice al principio; secciones 0 a 8 de la carta 020.

## 3. Anclas abiertas

Se abrieron **61** anclas con `sed -n`, `grep` y `ls`, repartidas en todas las secciones: Plan (15: `PA:L239`, `L249-L253`, `L255`, `L259`, `L261`, `L262`; `PC:L178`, `L179`, `L232`, `L277`, `L339`; glosario `L199`), `REST` (12), `TAUTH` (4), `TMIN` (2), `TPRU` (1), código de `JWT/` y `LE/` (12, con los archivos de `capturas/` y el `grep -c 403` = 4), `IDEA` (3), `KB-PANEL` (2), `ARQ:L2424`, `AUTH` (4), `STK:L299`, `N8:L384` y `N4` (2).

- **Sostienen: 59.**
- **No sostienen: 2.** `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md:L58` y `L70` (frontera con N4, en T-N3.4.5): en N4 1.1 esas líneas son la cabecera de la tabla y una línea vacía; la frase «Sólo la vista por nivel; la autorización es de N3» está en `L62` y la exclusión, en `L77` (§1.4). Además la ruta parecía la del hermano en `Temas/`. Se re-ancló.
- **Cita alterada: 1.** T-N3.6.1 decía «Abstracción de identidad»; `AUTH:L569` dice «- Abstracciones de identidad.». Se restituyó la cita del núcleo.

Las páginas `MS-APIS`, `MS-POL` y `MS-SEC` no se reabrieron (la carta no prevé lectura web); sus citas coinciden con las del núcleo, que las abrió el 2026-12-06.

## 4. Correcciones

| Qué | Dónde | Fuente |
| --- | --- | --- |
| Frontera con N4 re-anclada a `L62`, `L77`, con ruta completa del núcleo | §3, T-N3.4.5 | `sed -n` sobre N4 1.1 |
| «Abstracciones de identidad» | §3, T-N3.6.1 | `AUTH:L569` |
| Título de U-N3.7: «Lo que no hace falta todavía» (el redactor lo declaró adoptado pero el encabezado seguía con el del núcleo) | §3 | `ART` §5.1.3 |
| Cierre de T-N3.4.5 completado con la variante de los ejemplos | §3 | N3 §4; K-I.1 (`ART` §4.4) |
| EJ-N3.12: «sólo si NI fija una regla con fuente» (decía «el proyecto») | §4 | N3 §5 |
| Lugar de cada unidad en I1, I2, I4 y `X`; integraciones parciales; PdC-2 y PdC-3; orden en T4, T5 y T6–T7 (faltaba) | §4, nuevo bloque | `ART` §7 y §4.3 |
| Cadena de preguntas con «Entrega al siguiente»; pregunta 7 con «clave de firma» | §2 | N3 §3; `ART` §5.1.3 |
| Tabla de capacidades; C3; cuenta de la aplicación; «fuera del tema» con sus anclas | §1 | N3 §1.2-§1.4 |
| Guías, cierres y metodologías recortados; criterios de calidad con la cita de `MS-SEC` | §3, U-N3.1 a U-N3.7 | N3 §4 |
| Tipo, estado (E, E\*), aporte; compuerta con LD `19fa5b9` | §4 | N3 §5 y §0; `ART` §6 |
| Tabla de dependencias con N9 (U-N9.4) y N8 (U-N8.2) | §6 | N3 §6; `COH` §2.1 |
| Insumos 3 (guía re-anclada al dominio vial) y 6 (lámina U-N3.7); P-12 | §7 | N3 §8; `COH` §7 |
| Siglas con ruta (`ARQ`, `KB-PANEL`, `FPT`, `DOC-SDD`, `COH`, `NI`, `ART`), URL completas y tabla de fuentes | §8 | N3 §0 y §9; `ART` §0 |
| Diferencia 5 completada con «SIN VERIFICAR hasta que la segunda instancia abra la página oficial» | §8 | `COH` §7, P-12 |

Se verificó que K-I.1 (variante de los ejemplos, propagación de identidad esencial) y la corrección de §9 sobre U-N3.5 ya estaban aplicadas. K-I.2 a K-I.5 y K-NI.1 no tocan este núcleo. El tema piloto de `ART` §8 es T-N1.1.2, no de N3. Nada fiel se recortó.

## 5. Lo abierto

1. Equivalencia «sistema de identidad de la plataforma = ASP.NET Core Identity»: SIN VERIFICAR hasta que la segunda instancia abra `AUTH:L734` (`COH` §7, P-12).
2. El terminado de I1 pide los puntos 4 y 5 de terminado, y U-N3.6 está en I4 (`ART` §7, «Queda abierto»). Lo resuelve el coordinador en el paso 5 de `ART` §8; el documento no lo decide.
3. El estado de los árboles (`19fa5b9`, `59399ba`, `?? Guides/RestAPI/`) viene del núcleo; no se volvió a medir con `git`, que esta carta no lista. Rige la compuerta de §4.
4. Las líneas de N4 cambiaron después de N3 1.1: otras citas de N3 a N4 que circulen fuera de este documento pueden estar corridas.

Sigue: constancia de la WF3b · presidencia
