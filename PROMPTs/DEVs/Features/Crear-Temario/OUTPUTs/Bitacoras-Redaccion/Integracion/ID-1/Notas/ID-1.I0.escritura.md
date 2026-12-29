# ID-1 · I0, escritor del caso (V-COO, V-NOV; 1156, 9/12)

**Qué escribí.** En `RG/Integracion/ID-1-Compromiso-Desde-Cero/README.md`, al final, `## Los incrementos` y `### I0`: estado y etiqueta, qué demuestra, qué junta (tabla por id) y el terminado de `NI` §4.2 punto por punto. Sólo agregado (`git diff --stat`: 52 inserciones). Sin cómputo: ningún contenedor, ningún turno.

**Medida.** La sección: 7.699 caracteres (`wc -m`). Fuera del rango 11.000–26.000 de la carta 026 §3, línea 13. Motivo: es la sección de un incremento sin código en el README de una integración, no un capítulo.

**Decisiones (se avisan).**
1. `CDE` y `MR` todavía no están en `RG/`. Se nombran por sección, y el enlace va en un comentario `<!-- etapa 6: … -->` con el destino que declara la carta 021 y las anclas reales (`cde-etapas`, `mr-incrementos`). No hay enlaces rotos.
2. Las unidades van por `ART` §7 y `MR` §5, que corrigen la fila I0 de `NI` §4.2 (le faltan U-N1.0 y la partición de U-N1.7). La tabla nombra la unidad o el tema que enseña cada pieza.
3. **Etiqueta de I0: ninguna.** I0 no agrega archivos, y `MR` §6 dice que ID-1 «Crece de I1 a I5». EJ-N6.2 no se nombra (`PV/` es privado). EJ-N6.1 va con su repo público y la revisión `19fa5b9` (`VIS`: público).
4. El terminado cita el Plan por su anexo (E, «Entregables», y B, definición de terminado, cita literal de `FPT:L1564`), sin `PA:L…`. En la sección no quedan fases, turnos, K-, P-, D8, `PC:`, `ART` ni `NI` (lo comprobé con `grep -E`: 0).

**Ausencias (carta 019 §6).** Las seis filas «Ninguno» se limitan a las piezas de I0, que leí. Además, busqué con `grep -rli` en `RG/Ejemplos` y `RG/Integracion` (`*.md`):
- «minuta»: 0;
- «fuentes de datos»: 0;
- «proceso actual» y «consulta rápida»: 0;
- «convenciones»: 2. Abrí el de EJ-N2.7, que habla de las convenciones de EF y no de las del equipo; el de `04-Agentes/Comparacion.md` no lo abrí;
- «métricas»: sólo EJ-N7.5, donde un pedido «no es una historia»;
- «informe preliminar»: sólo EJ-N7.10, que lo ubica en el plan a las 32 h.
Por eso el texto dice «Modelo en I0: Ninguno» y no «no existe».

**Cifras:** de cada `SALIDA.md` (EJ-N1.15 pasos 2, 4 y 5; EJ-N7.6 verif. 5; EJ-N7.8 rc 0; EJ-N7.10 filas 2 a 5; EJ-N9.1 §2; EJ-N9.2 pasos 2 y 3).

**Para las notas de `MR` (no lo toqué).** El último párrafo de `MR` §5 dice que las dos diferencias de I1 e I2 «siguen abiertas (`ART` §7, deuda D8)». Con `ID-1.D8.md` pasa a remitir a la errata 2.1.3. En `CDE` no encontré nada que cambiar: la fila I0 de §2 («Ninguna: las escribe»; «Todas, como documento») coincide con la sección.

**Para la presidencia.** A las 15:32, mientras escribía, la carpeta ya tenía cambios del constructor de I1: `compose.yaml`, `.env.example`, `pruebas/probar.sh`, `ID-1-…slnx` y `pruebas/compilar.sh`. No los toqué. El commit `id1-i1` del etiquetador va a llevar también la sección de I0, porque I0 no tiene etiqueta propia.
