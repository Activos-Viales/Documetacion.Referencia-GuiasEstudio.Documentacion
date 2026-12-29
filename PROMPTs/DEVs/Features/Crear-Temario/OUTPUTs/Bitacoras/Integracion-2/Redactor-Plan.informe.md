| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | redactor del Plan (carta `EXP/evidencia/032`) |
| Producto | `CT/OUTPUTs/Plan-De-Desarrollo.md`, versión 1.0: 40.858 caracteres (`wc -m`), dentro del rango de 25.000 a 42.000 |

# Informe del redactor del Plan de Desarrollo

## 1. Secciones y caracteres

| Sección | Caracteres |
| --- | --- |
| Cabecera, siglas e índice | 2.120 |
| 1 · Para qué es y cómo se lee | 1.408 |
| 2 · Lo que lo funda | 1.786 |
| 3 · El diseño con SDD, con forma | 5.527 |
| 4 · Las guías | 4.306 |
| 5 · La forma | 7.486 |
| 6 · Cómo se construye | 6.673 |
| 7 · Estimación por etapa | 3.684 |
| 8 · Riesgos | 2.955 |
| 9 · Lo que decide quien pidió | 2.377 |
| 10 · Lo que no arranca | 583 |
| 11 · Fuentes | 1.953 |

## 2. Puntos de `DEV` cubiertos

| `DEV` | Dónde |
| --- | --- |
| L23, L34 (la opinión y las cuatro preguntas), L44-L67 | §3.1 a §3.5 |
| L73-L75, L81-L87, L93-L99, L474-L478 | §2 |
| L83, L89, L286 (preguntas de consulta) | §6.3 |
| L142, L459 (qué se construye y dónde) | §1 |
| L150-L176, L184-L226 (guías, frameworks, ejemplo común) | §4.1 y §4.2, con remisión a `ART` 2.0 |
| L253-L260 (rutas) | §4.3 |
| L266-L288 (etapas, tres sumas, costo) | §6 |
| L296-L437 (árbol, documento, lámina, plantillas, ejemplos, Visual Studio, lo que no va) | §5 |
| L441, L445, L468 (origen) | cabecera |
| L449, L451 (orden y versión preliminar) | §6.1 y §6.3 |
| L471 | §10 |
| L488, L490 | §9.2 y §7 |

**Decisiones del folio 012.** Las cuatro se aplicaron:
1. un solo id por ejemplo compartido, con el tema de N11: §4.2;
2. E8, a la sección «Preguntas abiertas para el piloto»: §8;
3. la regla de versiones: §2 y §8;
4. EJ-N12.19 «Er»: §5.5.

## 3. Lo que no pude cubrir o cubrí con salvedad

1. **El conteo de unidades no coincide.** `EST` supone ~77 unidades, y los documentos 1.1 dan 76: ENM-B 1.1 retiró U-N8.5. Copié las cifras de `EST` sin cambiarlas y dejé una línea de lectura en §4.1. La cuenta exacta la da la 2.0.
2. **Las etapas son siete, no cinco.** La carta nombra las etapas 0 a 4 y la versión preliminar. El Plan usa las siete de ENM-C, C-6, que también usa `EST`. En §6 explico cómo la «Integración» de `DEV` se parte en las etapas 4, 5 y 6.
3. **Lo que propone el Plan.** No sale de una enmienda: es una propuesta para ejecutar, y el trazado la confirma.
   - **Las voces por mesa (§6.2)** están armadas con ENM-C, N11 §2, las voces de N12 en la carta 026 §4 y los roles de F14.
   - **Quién aprueba el piloto y la versión preliminar (§6.1).**
   - **El nombre del expediente nuevo (§6.3),** «0002-Construccion-Guias».
4. **La visibilidad de `RG/`.** Se verificó sin sesión: la página responde 200 y lleva la etiqueta «Public». La API devolvió 403 sin sesión, así que el campo `private` de la API autenticada queda para la etapa 0. Es un dato nuevo, que no estaba en las enmiendas, y lo llevé a §5.7 y §9.4.
5. **Las recomendaciones que agregué.** Los puntos 9.1, 9.2 y 9.4 no tenían recomendación en las enmiendas: la puso este Plan, con su motivo. El 9.8 recoge la pregunta de N12 §8, que no traía recomendación.
6. **La sección de `ART` 2.0 que cito por título.** No leí el `ART` vivo, como pide la carta. Los títulos «Las guías y su núcleo dueño», «Orden de las guías y rutas de lectura» y «Plan de la construcción» salen de ENM-C. Si la 2.0 los cambia, la WF4c tiene que reanclarlos.
7. **Las anclas de terceros.** Las de `MEM`, `CC-EXT`, `DOC-SDD`, `MPS` y `LD01` las tomé de ENM-B y ENM-C, que las verificaron. No volví a abrirlas.

Sigue: consistencia (WF4c) · presidencia
