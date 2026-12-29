# Aplicación final del temario (WF3)

## Índice
1. [Cabecera](#1-cabecera)
2. [Método](#2-método)
3. [Tabla de hallazgos](#3-tabla-de-hallazgos)
4. [Preguntas abiertas](#4-preguntas-abiertas)
5. [Comprobación global](#5-comprobación-global)

## 1. Cabecera

| Campo | Valor |
| --- | --- |
| Carta | `evidencia/018-carta-aplicador-final.md` |
| Objeto | `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` (`ART`): 1.0 (840 líneas) → 1.1 (984) |
| Entradas | `Critica-De-Completitud.md` (`CC`, H-01 a H-11) y `Refutacion-Final.md` (`RF`, H-INT.1 a .12) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice y §3.3 (L282-L295) de `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`; `Rule-Escalas-De-Juicio.md` §3.3 |

`CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. Siglas: las de `ART` §0.

## 2. Método

Cada evidencia se reabrió con `sed`, `grep`, `ls` o `wc` el 2026-12-06. Se editó `ART` entero con Edit: la unidad de aplicación es el documento (`KB-MESA` §3.3). No se agregó contenido sin núcleo ni fuente: lo que falta queda A CONSTRUIR o A PRODUCIR.

```mermaid
flowchart LR
  CC[CC · 11] --> V[Verificar] --> D{Decidir}
  RF[RF · 12] --> V
  D -->|aplica / en parte| E[Edit ART 1.1] --> K[grep · ls · wc]
  D -->|C| P[§4 y ART §10.1]
```

## 3. Tabla de hallazgos

| Hallazgo | Verificación | Decisión | Cambio en `ART` | Comprobación |
| --- | --- | --- | --- | --- |
| H-INT.1 P1 | E2: §4.3 frente a prerrequisitos de §5; además, la matriz de U-N3.4 en T4 y el orden interno de T6–T8 | Aplica | §4.3 rehecho; tabla «prerrequisito → tramo» (10 filas); U-N1.7 partida según N1 §4; ciclo U-N2.5 ↔ U-N3.6 cortado en tres pasos; Ruta C con todos sus prerrequisitos | Ninguna fila hacia adelante; la evaluación de U-N1.6 (DoD 4) queda declarada |
| H-INT.2 P2 | E1: `PC:L339` pide ADR; `PC:L230` dice «compartidas»; `COH` §6 deja el ADR al proyecto | En parte | K-I.1 rige sólo la variante de los ejemplos; T-N1.7.2 enseña el criterio de `ARQ:L2424` con las dos variantes; `Contracts` esencial en esa variante | `grep` «variante de los ejemplos» en §4.4, N1, N3 y N4 |
| H-INT.3 P2 | E2: N3 L305 y L308, y U-N3.5 de N3 | Aplica | U-N3.5: esencial la cadena de conexión (EJ-N3.14); `JwtOptions` y clave de firma sin fuente; marcas de EJ-N3.4 y EJ-N3.7 restituidas | Filas de U-N3.2, U-N3.3, U-N3.5, T-N3.5.1, T-N3.5.3 y §6 |
| H-INT.4 P2 | E1: `ls JWT/RestApiJwt.Auth` no existe; `JWT/src/RestApiJwt.Auth`, `TUS` Home.razor y Dockerfile sí | Aplica | Rutas completas en §6; `TUS` resuelta en §0; marcas de EJ-N1.10 y EJ-N1.8; Q4: 60 locales y 4 sin ruta local | `ls` de las 3 rutas nuevas: OK |
| H-INT.5 P2 | E2: `ARQ` L2405 vía N1; `COH` §6, K-I.2; N5 L288 | En parte | T-N1.6.2 corregido; prueba de arquitectura explícita en T-N5.7.3, esencial como lectura de `FPT`; versión .NET 10 A CONSTRUIR. Sin ID ni pregunta nueva: la integración no agrega contenido | Pregunta propia de la prueba: A CONSTRUIR |
| H-INT.6 y H-03 P2 | E1: 25 filas sin «¿» en la 3.ª columna | Aplica | 4 preguntas de N4 copiadas; 23 temas «sin pregunta propia»; T-N2.2.2 dueña de las cuentas por vía (criterio de `COH` §5); Q5 corregido | `grep -c 'sin pregunta propia'` = 23; sin pregunta ni marca: 0 |
| H-INT.7 P2 | E1: `PM:L13-L14` | Aplica | Marca «corte T-22» en §4.3 y §7, y que con T-24 se rehacen | `grep -c 'corte T-22'` = 8 |
| H-INT.8 P2 | E1: `grep 'H-N2.5'` en actuaciones: sólo `005:L59` | Aplica | P-6 «pendiente de la presidencia» (§5.1.2, §4.6); aviso en §9: `ESQ` sólo como contraste | Sin folio de presidencia |
| H-INT.9 P2 | E1: `ARQ:L2722-L2724`; `PC:L221` | Aplica | T-N1.7.3 con licencia literal, motivo «No disponible para agencias de gobierno», regla del Plan acotada; RPL-1.5 abierta: SIN VERIFICAR | Fila T-N1.7.3 |
| H-INT.10 P3 | E1: 136 en `PC:L57` y `L306`, no en L179; `PC:L341` sin versión; `KB-MESA:L290` es de peritaje | Aplica | Reanclados §3.1, K-I.5 y §7; U-N5.8 con un nivel en §4.3 y §5.4.2 | `grep` de «136 h (`PC:L179`)» = 0 |
| H-INT.11 y H-01 P1 | E1: `PC:L345`, `PA:L392`; `COH` §4 | Aplica | Fichas de hueco H-1 (N4) y H-2 (N6): nivel esencial, prerrequisitos y resto A CONSTRUIR; no cuentan como unidades | Unidades: 60; fichas: 2 |
| H-INT.12 C | Conjetura | Pregunta | `ART` §10.1, PP-1 | §4 |
| H-02 P2 | E1: `ls ARTIFACTs/Temas` no existe | A PRODUCIR (carta) | §8: los 10 documentos A PRODUCIR por el redactor por tema (`evidencia/020`) | — |
| H-04 P2 | E1: 66 filas sin «no» (`grep -i`; `CC` contó 67) | En parte | 8 negaciones copiadas (6 de N4, 2 de N6) y T-N1.6.2; 57 declaradas para la segunda instancia (§5); Q2 corregido | `grep` = 57 |
| H-05 P2 | E1: `grep -cE '\bKn\b'` ≥ 1 en el documento responsable de las 22 K | Aplica | §4.6: tabla de K1–K22 y de P-1 a P-16 con su estado | 22 K y 16 P |
| H-06 P2 | E1: Profile L43-L50 | En parte | §8: tabla de piezas; mapa por contexto y artefacto, glosario, listas y README A PRODUCIR. Frontmatter: se rechaza para `ART`, porque §3.1 lo pide a los temas | — |
| H-07 P2 | E2: N6 §2 (V-OPS); N10 §2 (V-ACA); `MAPA` §0 | Aplica | §3.3: V-OPS revisor de N6; V-ACA, nivel novel | `grep -c 'V-OPS'` = 3 |
| H-08 P2 | E1: `grep` de cada sigla en el §0 de los núcleos | Aplica | §0 con todas las siglas de §6; §4.5, cobertura; §7, unidades por incremento | — |
| H-09 P2 | E1: `grep -l` de cada temario sobre N1 a N10 | Aplica | §11: tabla de los 8 temarios y sus núcleos | 8 filas |
| H-10 P3 | E2: `ART` §5.2.1 y §5.4 | En parte | §5: la falta queda declarada; la completa la sección 3 de la plantilla o va A CONSTRUIR | — |
| H-11 P3 | E2: `ART` §8 paso 2 | En parte | §8: elige el jurado (`evidencia/019`), conduce V-COO (N10 §7.1); umbrales de G4 A CONSTRUIR en el piloto | No va a §10: no es pregunta para quien pidió |

## 4. Preguntas abiertas

- **PP-1 (H-INT.12, C).** ¿Qué parte de U-N1.0 trae el practicante? ¿Cabe T3 en un novel? Para el piloto (`ART` §10.1).
- **PP-2 y PP-3.** Umbral de G4 y el criterio de un solo eje entre B y C (`ART` §10.1).
- **Para el jurado.** U-N3.3 va en I1 según `NI` §4.2 y en T6–T7 según `COH` §3.2. Esta aplicación no elige entre las dos: lo declara en `ART` §7.
- **Para la presidencia.** P-6 (H-N2.5).

## 5. Comprobación global

- 60 unidades, 191 temas y 126 ejemplos, sin cambios [E1: `grep -c`].
- 168 temas con pregunta propia y 23 con la marca; 57 sin «qué no es», declarados.
- Control de cambios 1.1 en `ART` §12; última línea de `ART`: «Sigue: veredicto · jurado» [E1: `tail -1`].
- Desvío declarado de la regla 4: además de `ls`, `grep`, `sed` y `wc`, usé `awk`, `cut`, `head`, `tail` y `cat -A` para leer columnas y recortar salidas, y `cp` para guardar `ART` 1.0 en el scratchpad. Sólo leen o copian: no compilan ni ejecutan ejemplos.

Sigue: veredicto · jurado
