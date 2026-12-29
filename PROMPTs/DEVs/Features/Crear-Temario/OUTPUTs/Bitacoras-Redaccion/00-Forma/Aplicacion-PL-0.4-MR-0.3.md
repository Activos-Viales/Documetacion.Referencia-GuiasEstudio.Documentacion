# Aplicación: PL 0.4 y MR 0.3 (carta 022)

2026-12-09 · aplicador · sin cómputo. Fuentes: §10 de los nueve `TR`, carta 019 §5, `PLAN` §5.1, §5.3 y §5.4, `ART` 2.1.2. Molde M1 a M14 sin tocar: sólo se suma texto.

## PL 0.4

| Dónde | Cambio | Ancla |
| --- | --- | --- |
| §1 | `ART` 2.1.2; siglas `TR-…`, `ENM-F`; fuentes en la parte 7 | G1, G4, G6, MAP; 019 §5 |
| §2 | Archivos en `BR/Guias/<pieza>/`, complementos sin `nn`, notas; partes sin id como separador | G2 a G7, ENT, MAP; G1 PL 2, G5 PL-2 |
| §3 | Frontmatter por parte de la guía 1 (cierra lo abierto); `guia: complemento-*`; `sdk_validado` = todo entorno con salida capturada; `related` por commit | G1 PL 9; ENT 1, MAP 1; G1, G2, G4 a G7, ENT, MAP; G7 PL 2 |
| §4 | «De qué va» sólo en la guía 2; prerrequisito invertido; ejemplo base | G2 PL 1, 6; G4 PL 5 |
| §5.1 | Enlace a otra guía `[T-…](#t-…)<!-- etapa 6 -->`; Ext pendiente; marca partida, con condición, con ruta C, heredada; ejemplo de otra guía y en dos secciones | 019 §5; G7 PL 3; G2, G3, MAP, ENT, G5 PL-1, G1 PL 7; G2 PL 5, ENT 4 |
| §5.2 | Glosario en `RG/Anexos/Glosario.md`; sin pregunta propia; seis preguntas de marco; ejemplo sin código; corrida no determinista; parte 7 sin archivo, en dos temas, **Fuentes** | `PLAN` §5.3; G2 PL 3, G4 PL 3; G4 PL 2; MAP 4, G3; G5 PL-4; G6 PL 6, G7 PL 5, 019 §5 |
| §7, §8 | Plan de Trabajo sin anclas; sistema de referencia sin nombre; `ENM-F` F-1; fuentes en borrador; anexo que no enseña; sin «hogareño» | 019 §5; 022 §1.2; G4 PL 6; G7 PL 4; G1 PL 5; G6 PL 5 |
| §9, §10, §11 | Casillas; M8 por rango; formas especiales: capítulo partido, tema alias, bloque de aplicación, ficha de hueco | G2 PL 5; G5 PL-5, G6 PL 4; G1 PL 1, 3, 4; G3; G5 PL-6; ENT 6 |

**Elecciones entre dos pedidos.**
- **Ejemplo en dos secciones:** G4 pedía un campo «se presenta aquí / se usa aquí»; ENT, describirlo en la primera y remitir. Se elige ENT: no suma un campo a los seis del ejemplo.
- **Sección sin pregunta:** G2 pide remitir sin inventar; G4, decir qué pregunta usa. Las dos se cumplen con «Pregunta: la de T-…».
- **Ficha de hueco:** ENT la quiere sin ancla de tema y G1 no dice nada. Se elige `h-<n>`, que no es de tema, porque `ART` §4.5 e I5 la nombran.
- **«De qué va»:** sólo en la guía 2, porque el molde usa «Qué es».
- **Glosario:** rige `PLAN` y `PL` se alinea (022 §1.3). M9 no fijaba la ruta.

**No aplicado.** Los 2.000 caracteres del bloque sin id (G3): M13 no fija rangos.

## MR 0.3

| Dónde | Cambio | Ancla |
| --- | --- | --- |
| frontmatter | `doc_id: marco-de-referencia`, 0.3.0 | G1 MR 5 |
| §1 | Remite a `Caso-De-Estudio.md` (1212); IA por configuración; «el sistema de referencia» | 022 §1.2; G6 MR 4 |
| §2, §3, §4 | Guía 4 en E1, E2 y E7, y guía 6 en E4; CTX-EXISTENTE con 9 unidades; roles de Scrum | G4 MR 1, G6 MR 2; G6 MR 1; G3 |
| §5, §6, §7 | PdC-8 en U-N13.8 con EJ-N13.12 a 14; Research, Specify, Clarify, Build | G7 MR 5; G5 MR-2 |
| §8 | Filas de la 7 y de los complementos según `ART:L364-L366`; orden 1 a 7; RL-6 fijada (`ART:L434`); E11; E1 y E2 en el cuerpo, sin nota | G1 a G7, ENT, MAP; hallazgo 11 de `Caso.refutacion.md` |
| §9 | Diccionario v1, historia, matriz, cuenta de la aplicación, hallazgo, porción vertical, herramienta, asistente de inspección, geometría y progresiva, SRC, KML/KMZ, capa publicada, Encuentro, período, tarea n del Plan, contenedor nativo, contenido, OTA; remisión a `Anexos/Glosario.md` | G1 MR 4, G2 MR 1, G3, G4 MR 3, G5 MR-1, G7 MR 4, MAP 4 |
| §10 | `ART` 2.1.2, N13, `TR-…`; cita del Plan de Trabajo | G1 a G7, ENT 3, 4; 019 §5 |

**No aplicado.**
- **«Blazor Interactive Server» en C2 (G1 MR 3):** `ART` §2.2 dice «Blazor Server», y el cambio es de `ART`.
- **La guía 6 en la fila de Entorno (ENT MR 1):** `ART:L365` no la lista.
- **U-N4.10 en I6 (MAP MR 3):** pide una errata; `ART` §7 no la trae.
- **Las historias en `Caso-De-Estudio.md` (G2 MR 2):** ese archivo es de la 1212.
- **La tarjeta N9 de LC-00 (MAP):** queda fuera de `PL` y de `MR`.
