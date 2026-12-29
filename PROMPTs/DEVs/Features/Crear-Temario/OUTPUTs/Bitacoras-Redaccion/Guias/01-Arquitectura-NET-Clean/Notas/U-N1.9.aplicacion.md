# U-N1.9 · Aplicación (fase 1144, caps. 2 y 10)

2026-12-09 · aplicador (carta 019 §2.5; despacho 1144). Doce hallazgos: 11 aplicados y 1 aplicado en el texto, pendiente de corrida. Sin rechazos.

| # | Qué se hizo |
| --- | --- |
| 1 | T-N1.9.3: párrafo «Los puertos»: la interfaz vive con quien pregunta (Domain o Application, criterio de T-N1.5.2), la implementación responde «¿Con qué se guarda?». T-N1.9.4: las tres filas de los puertos con «¿Qué quiere hacer el usuario?» más «puerto de quien pregunta», y una frase de remisión |
| 2 | **Pendiente de corrida** (presidencia): espera con `pg_isready -h localhost` antes de `dotnet test`, rotulada SIN VERIFICAR; se dice que la corrida registrada abrió la red desde el SDK |
| 3 | EJ-N1.18: sale «comprobado con `grep`»; «revisión de un compañero: pendiente» en la parte 4 y en las dos cabeceras; la existencia de las clases, SIN VERIFICAR |
| 4 | Origen: la 1.ª, 4.ª, 5.ª y 6.ª en `ARQ` §7.1, la 2.ª con otra redacción, la 3.ª resume `MS` (cotejado en `19fa5b9`, L2113-L2124) |
| 5 | L370 y L816: las reglas se nombran (cambian de dueño cuatro: destino, código vacío, rango, decimales) |
| 6 | Frase «criterio de esta guía»: alta en el handler, siempre en la entidad, las dos sin base |
| 7 | Diagrama con las seis referencias de los `.csproj` (EJ-N1.13 y EJ-N3.3, leídos hoy); Infrastructure ve Domain a través de Application |
| 8 | «En el escenario E-A» cortado con […] |
| 9 | Glosas: SDD, puerto de red (frente al de Clean), `ModelState.IsValid`; sin doble paréntesis; «dice que el autor…» |
| 10 | `lab.sh` L136-L154 (`19fa5b9`) con URL, en la parte 4 y en la 7 |
| 11 | «reproduciendo los pasos 5 y 7, o leyéndolos allí» |
| 12 | URL `blob/<rev>/…` por archivo en las cuatro partes 7 y en el «Dónde» de EJ-N1.19; rutas cotejadas en `19fa5b9` y `203ebd7`, las dos en `origin/main` |

**Fuera de la lista.** La cita del punto 2 de la definición de terminado no era literal: repuesta en L12 y en T-N1.9.4 según `Final-Plan-Trabajo.md` (Anexo B, L1557): «Su regla de negocio está implementada en la capa de aplicación, con pruebas unitarias». El Plan no se suma a las fuentes de la parte 7, que listan sólo públicas (carta 019 §5).

**G4 (PROPUESTA).** Aplicada: «un solo motivo para cambiar» se nombra como principio de responsabilidad única (Martin), rotulado criterio de esta guía, cita SIN VERIFICAR.

**Para la presidencia.** `RG/03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` §3 y §4 repiten las preguntas fuera de las seis (hallazgo 1); no es mi archivo. EJ-N1.18 sigue sin `SALIDA.md` (revisión de un compañero). El hallazgo 2 pide correr la secuencia tal como está escrita.

**Caracteres finales (`wc -m`, por ancla).** Apertura 8.333 · T-N1.9.1 17.935 · T-N1.9.2 21.494 · encabezado del cierre 186 · T-N1.9.3 13.910 · T-N1.9.4 17.182. Total 79.040 (antes 73.809).

Sin BLOQUEO.
