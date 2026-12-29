# Prerrequisitos de la escritura (tarea 189) · barrido del 9/12

Verificado con ls, grep, `docker images` y `tarea_dependencia`. No se repiten la 1212 (caso) ni la 1213 (cadena), que están en curso.

## Lo que falta

| # | Falta | Lo necesita | Desde | Lo produciría | Propuesta |
|---|---|---|---|---|---|
| 1 | **Frena.** El panel (U-N4.1, U-N4.9 y EJ-N4.19), U-N2.5 con EJ-N2.11 y EJ-N1.22, antes de los caps. 29 a 32 (U-N3.3 a U-N3.6). El esqueleto ya no tiene `Tramos.Panel` | 1146 | 9/12 03:15 | 1147, 1145 y 1144: la 1147 depende de la 1146 y la 1146 no depende de ninguna de las tres | Nueva G1-c2 con los caps. 29 a 32, que dependa de 1144, 1145 y 1147 |
| 2 | **Frena.** El valor del SRC ILUSTRATIVO (P-11), en metros, y EJ-N2.10. EJ-N2.15 y EJ-N6.6 usan 4326 | 1145 (T-N2.2.3); 1150 (U-N9.2) | 03:15 | ninguna | Fijarlo en el despacho de la 1145 y avisar |
| 3 | Las versiones de Scalar.AspNetCore y NetTopologySuite directo; P-14, el autor desde QGIS | 1145, 1146 (EJ-N3.6) | 03:15 | ninguna | Sonda y decisión en el despacho |
| 4 | PL 0.3 sin las formas que piden los §10: capítulo partido, hueco, `guia: complemento-*`, sección sin pregunta, `sdk_validado` ampliado. MR 0.2 sin glosario del caso, sin `doc_id` y con RL-6 «propuesta». La ruta de `Glosario.md` se contradice entre PL y PLAN | 1144 a 1155 | 03:15 | ninguna (la carta 019 prohíbe editarlas) | Nueva: «PL 0.4 y MR 0.3» antes de la 1144, o como nota en cada despacho |
| 5 | P-NODE.1: Node 22.23.5, esbuild, TS, @types/node y Bootstrap (EJ-N4.21). Sin `package.json` ni imagen fija | 1147 (cap. 39, U-N4.4, U-N4.9) | 05:00 | ninguna | Sonda con la imagen fija en el despacho |
| 6 | EJ-N6.11 (compose de ID-1, I4 e I5) | 1148 (U-N6.5); 1149 (U-N5.4, EJ-N5.8) | 06:45 | 1157, después | La 1148 lo construye y lo corre; la 1157 lo reusa |
| 7 | **Frena.** T-N12.3.5 (tanda 0 de G6, O4) y Ollama 0.40.11 con qwen3.5:4b medido en CPU. Sólo hay 0.32.0-rc0, del vecino | 1152 (U-N11.4, EJ-N11.9 a .12) | 06:45 | ninguna: la 1154 va después de la 1152 | Nueva G6-0 con turno antes de la 1152 |
| 8 | **Frena.** El proveedor de EJ-N11.11 y las claves de Gemini y Claude. No hay ninguna variable cargada | 1152; 1154 (T-N12.3.4, EJ-N12.25) | 06:45 | quien pidió | Pregunta con fecha, también a Mi-Claudia |
| 9 | Imágenes de python:3.13.18 y node:26.14.0. Hay 3.12 y 22-alpine | 1152 | 06:45 | ninguna | Fijarlas en el despacho y traerlas |
| 10 | **Frena.** U-N5.8 (ola C) necesita U-N6.6 (1150) y EJ-N8.9 (1153), y la 1153 necesita T-N5.8.2. EJ-N5.13 prueba la regla que construye EJ-N9.5 (1150) | 1149; 1153 (tanda 3) | 08:00 | ninguna | Nueva G2-b después de la 1150: U-N5.8 y EJ-N5.13, antes de la tanda 3 de la 1153 |
| 11 | Para la 1149: Analyzers, coverlet y Appium sin versión; navegador 1.62.1 contra el paquete 1.62.0; Testcontainers dentro del contenedor [SIN VERIFICAR] | 1149 | 08:00 | 1149 | Sondas al abrir la fase |
| 12 | EJ-N6.15 (dónde vive y si corre: P-CENT.3) y el contraste de T-N6.6.1 sin EJ-N6.2 | 1150 (U-N6.6) | 09:15 | ninguna | Lo decide la mesa y avisa |
| 13 | **Frena.** QGIS 3.44.16 en contenedor, con imagen fija, y la forma de capturar EJ-N9.3 y EJ-N9.4. No hay ninguna imagen | 1150 (U-N9.2, U-N9.3) | 09:15 | ninguna | Sonda headless con turno; si falla, `.qgs` y SQL (TR-C-MAP §9.6) |
| 14 | La copia publicable de mapa-simple en `02-Mapa-Conceptual/`; el vocabulario de LC-00; EJ-N7.5 desde IDEA, que es privada | 1151; 1153 (T-N8.0.2) | 10:30 | 1160, después; V-COO | La 1151 copia el mapa; V-COO decide en el despacho |
| 15 | **Frena.** Emulador con KVM: i9dev no tiene `/dev/kvm` y la 1155 está asignada a i9dev | 1155 (EJ-N13.7, EJ-N13.9) | 10:30 | ninguna | Subfase en hpdev con emu-slot |
| 16 | El props de `07-Movil/` (Sqlite y WebAssembly 10.0.11) y `GITHUB_PACKAGES_*` | 1155 (EJ-N13.14) | 10:30 | ninguna | Sonda; feed local como en la 1185 |
| 17 | **Frena.** El asistente de código para las sesiones (Clarify): herramienta, versión, imagen y credencial | 1153 (EJ-N8.5, .7, .8) | 11:45 | ninguna | Decisión de la presidencia en el despacho |
| 18 | **Frena.** Los conocimientos MAUI y Blazor WASM de UICascaron con CDD (consulta 39) | 1180 | después de la 1163 | ninguna | Darlos de alta como fase de UICascaron y como dependencia de la 1180 |
| 19 | El umbral G4 (PP-2), sin practicante | revisión de 1144 a 1155 | 03:15 | quien pidió | Sigue como PROPUESTA hasta la preliminar |

## Descartados

- La cadena de código, `Ejemplos.sln` y `dotnet-tools.json`: los hace la 1213, en curso. Test.Sdk y Adapter ya están en el props raíz, todavía sin commit.
- La lámina 1188: la decisión 665 la deja frenando sólo a la 1163.
- P-CENT.2, P-CENT.4 y P-CENT.5: el trazado define qué pasa sin respuesta.
- El frontmatter, `03-Metodos-Y-Marcos/`, Rutas, Estoy-Aca, Preguntas, Anexos, README y `00-Temario/`: son contenido propio de la fase que los escribe o de la 1160/1163, y nadie los necesita antes.

## Lo que existe (verificado)

- `RG/global.json` (SDK 10.0.403) y `Directory.Packages.props` (EF Core 10.0.12, Npgsql 10.0.3).
- U-N6.1 a U-N6.3, con EJ-N6.3 y EJ-N6.6 (1143).
- PL 0.3 con el molde del piloto; MR 0.2; `Visibilidad-Fuentes.md`; las diez láminas como pizarra.
- Las imágenes `postgis/postgis:18-3.7`, `dotnet/sdk:10.0.403`, `playwright:v1.62.1-noble` y `fc-demo-build`. Docker 29.10.1 y Compose 5.8.1.
- `Caso-De-Estudio.md` 0.1, en curso (1212).
