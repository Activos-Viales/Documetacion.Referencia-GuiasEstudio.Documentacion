Método: aplicador del capítulo (carta 019 §2.5; despacho 1144), fase 1144 · 2026-12-09

# U-N1.5 (cap. 9) · aplicación

**Aplicados (12 de 12; ninguno rechazado):**
- **H1 (P2).** Se muestra `cp … /tmp/AltaDeTramoHandler.cs` antes del `sed`, y la reposición (`cp /tmp/…`) con el `dotnet test` de la solución después. **Pendiente de corrida (presidencia):** la `SALIDA.md` no muestra la copia previa. Va marcado en el texto con un comentario HTML.
- **H2 (P2).** Se quitó `883da15` de la parte 4 de T-N1.5.1 y queda `<!-- etapa 6 -->` para la revisión publicada (1165). Otros capítulos de la 1144 citan la misma revisión local (U-N1.6, U-N1.8): es para la presidencia.
- **H3 (P2).** `IConsultaDeRutas` pasa a ser «puerto de consulta», anclado en `ARQ` §4.4 L1187, y declarado en `Application` por criterio de esta guía. `L1039` (interfaz de servicio técnico) queda sólo para `IUnidadDeTrabajo`.
- **H4 (P2).** Salen las citas de la bitácora (`N1 §3`, `N1 §4` ×3, `NI` §5.1 y K-NI.1). La n.º 7 se ancla en `ARQ` §5.1 L1610 («traduce entre contrato y mensajes, y delega en los handlers»), no en §4.1 como sugería la revisión: §4.1 define el caso de uso y no dice nada del endpoint. Se sumó §5.1 a las fuentes de T-N1.5.1. La pregunta de la confirmación se ancla en `ARQ` §4.11.
- **H5 (P2).** El antipatrón de T-N1.5.3 nombra las dos defensas: la clave foránea y el índice único, que frena la carrera del mismo código.
- **H6 (P2).** Se define el agregado en T-N1.5.2, con `ARQ` §4.1, y T-N1.5.4 remite a esa definición. Se suman una frase para 422/500 (con remisión a U-N3.1) y otra para `Assert.ThrowsAsync` sin `await` y para `null!`/`error!`. En la apertura, «porción B» pasa a ser «la porción del bacheo».
- **H7 (P3).** C5 sale de la fila E2 de T-N1.5.4: el estado «detectado» va en la prosa de la columna 2.
- **H8 (P3).** Una línea de «qué no es» para la transacción de la base, que remite a U-N2.9 (`<!-- etapa 6 -->`).
- **H9 (P3).** La pregunta propia se mantiene, anclada en `ARQ` §4.11. **Para la presidencia (PL 0.5):** la forma «pregunta guía de la unidad dentro de una sección sin pregunta propia» no está en PL 0.4.
- **H10 (P3).** `L54`: queda U-N1.10 y sale `ARQ` L1109. `L335`: dice «una de las 8». `L405`: «uno por proyecto probado» se rotula como criterio de esta guía.
- **H11 (P3).** El cierre de la parte 2 de T-N1.5.4 dice que EJ-N1.16 usará la forma al sumar el bacheo como extensión.
- **H12 (P3).** Las cuatro «Fuentes» enlazan https://github.com/hdcm-dev/Lab-Documentos (público según `VIS`), con la fecha de consulta y la revisión que ya tenían.

**Caracteres finales (`wc -m`; corte en las anclas `t-n1-5-k`):**
- apertura 2.766;
- T-N1.5.1 16.458;
- T-N1.5.2 14.394;
- T-N1.5.3 20.530;
- T-N1.5.4 10.591;
- total 64.739, antes 62.588.

**Sin corridas en esta fase.** Lo único pendiente de corrida es H1.
