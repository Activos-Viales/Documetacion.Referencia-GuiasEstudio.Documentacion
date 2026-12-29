# U-N7.3: notas del aplicador (fase 1151, 2026-12-09)

Sólo `U-N7.3.md`, con Edit. Sin contenedores. `verificar.sh` (igual al de `SALIDA.md`) se corrió con bash en el host.

**Verificado antes de aplicar.** `ART:L1001` y EJ-N7.6 paso 4. `FPT:L566-L567` y `L1476`: el criterio de cierre es el del compromiso. `PA:L239`; `PC:L159`, `L162`; HC-1 y HC-4 en el caso; `MR` §9; `ART:L431`. `AA` «User Stories» (`curl` 200): «not equivalent and do not admit a one-to-one mapping». Spec Kit `v1.4.9`, `templates/spec-template.md` (200): «**Given** [initial state], **When** [action], **Then** [expected outcome]».

| H | Decisión | Qué se hizo |
| --- | --- | --- |
| 1 | aplicado | La pregunta de `ART`; la respuesta, en plural; la pista remite a capacidad, período y los «qué no es». |
| 2 | aplicado | T-N7.3.4 p. 2: párrafo de la excepción (objetivos 2 y 5 → HC-8, HC-9.1, HC-9.3), con el campo «Épica». Ajustadas las casillas de T-N7.3.3 y T-N7.3.4 y el antipatrón. **Plantilla, a la presidencia:** sus líneas 62 y 66 tienen las mismas dos casillas sin excepción. |
| 3 | aplicado | Una línea en la falla B: fuera del repo, el paso 8 da 0 (medido; también vale para la A). **Pendiente (presidencia):** `SALIDA.md` de EJ-N7.7, «los otros pasos no cambian». |
| 4 | aplicado | Párrafo «marca, pero no juzga», con remisión a la revisión del compañero. Sin salida pegada: mi corrida con «gestionar tramos» no está en `SALIDA.md`. **Pendiente de registro (presidencia).** |
| 5 | aplicado | Se cita como criterio de cierre del compromiso; «uno por regla» queda como criterio de esta guía. |
| 6 | aplicado | Una línea en «Para quién»: el paso 3 de EJ-N7.6. |
| 7 | aplicado | Remisión a `MR` §9 en el primer uso; «60 h del compromiso». «Núcleo», a los comentarios (L50 y T-N7.3.2). |
| 8 | aplicado | Una frase con las dos definiciones del Plan y la cita de `AA`; «pasos y alternativas», criterio de esta guía. |
| 9 | aplicado | Versiones una vez (p. 1 de T-N7.3.3). Windows: Git Bash (como U-N6.1) o WSL, SIN VERIFICAR. |
| 10 | aplicado | «el caso feliz y un rechazo». |
| 11 | aplicado | Se quita la ausencia; queda criterio de esta guía. |
| 12 | en parte | Partidas las filas E1/E2 (T-N7.3.1 y T-N7.3.2). Mermaid con ÉP-2 a ÉP-4. «dividir». Fecha de `CE1`. Marca de etapa 6 en la ruta del caso. «Misma forma»: ancla Spec Kit y fuente en la p. 7. **Rechazado:** E4 en las cabeceras; las cabeceras copian la fila de `TR` §3 («E7; E1 y E2 en T-N7.3.3 y T-N7.3.4»). Va a la presidencia para `TR`. |

**Pendiente de corrida (presidencia):** render del mermaid de T-N7.3.1; corrección de `SALIDA.md` de EJ-N7.7 (H3) y registro de la corrida de H4.

**Caracteres finales** (`wc -m`; antes entre paréntesis): apertura 3.385 (3.114) · T-N7.3.1 12.545 (12.305) · T-N7.3.2 11.625 (11.491) · T-N7.3.3 21.369 (19.751) · T-N7.3.4 13.478 (11.935). Total 62.402 (58.596): +6,5 %. Sólo se quitó la ausencia de H11 y la pregunta vieja de H1. Todo dentro de 11.000–26.000; ninguna sección pasa de 30.000.
