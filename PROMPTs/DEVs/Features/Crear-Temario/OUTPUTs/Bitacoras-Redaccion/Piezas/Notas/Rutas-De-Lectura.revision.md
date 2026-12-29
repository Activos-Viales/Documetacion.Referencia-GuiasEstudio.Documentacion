# Rutas-De-Lectura.md · revisión (fase 1160, unidad 2)

Fecha: 2026-12-09. Voces: revisor de la especialidad (didáctica y método, que no escribió), V-EDL, V-NOV. Sin cómputo. Umbral PROPUESTA (PP-2): no aprueba ni rechaza.

**Lo que contrasté.** `ART` §4.3.2 y §4.3.3 (L415-L500), con E3 y E11; `PM:L13-L16`; `PC:L50-L57` y la tabla de horas (`PC:L378-L391`); `PA:L382-L393`; `TR-C-ENT` L53-L58, `TR-MAP` L66-L68, `TR-G6` L44, `TR-G5` L62; los «Qué hay que saber antes» de U-N8.0 a U-N8.4; `MR` L155-L164; `VIS`; el Profile (L39-L85); carta 026 §3.

**Ids:** los 110 enlaces, con `grep '^#\{2,3\} <id>'` en `BR/Guias/*/U-*.md`: están todos menos H-1, que está en `G1/H-1.md` con `<a id="h-1">` (la orden del despacho no la ve porque no se llama `U-*`), y U-N13.8, bien marcada «sin escribir».

**Verificado sin hallazgo:** las horas y encuentros de §6.1 contra `PC`; el corte T-22/T-24 (`PM:L13-L14`); los hitos de §6.6 (C: 132 y 140 h, `PC:L57`); E3 en §8 paso 4 y E11 en §3 paso 6 y §4; las marcas PPS (cuatro valores en todas las guías; G4, G5 y G6 «sin fuente»; G7 «opcional»). **Ausencia** «el Plan no nombra SDD, agentes ni IA»: la repetí más ancha, en `FPT` y en `PA`, `PC`, `PM` (índices 00 a 05), con -w e -i: «SDD», «spec», «agente(s)», «IA», «inteligencia artificial», «LLM», «Copilot», «ChatGPT», «asistente». `FPT`: 0 en todas. En los índices, «agente» e «IA» salen sólo en líneas de procedencia del repo (`04:L19-L52`, `L139`; `00:L113`, `L148`), no del Plan. Sostiene la afirmación.

## Hallazgos

1. **P1 · L226 (§8, «Para quién»).** «como la de la prueba de concepto de relevamiento vial» remite a la PoC de `IDEA` (`DEV:L119`), que `VIS` L17 mide **privado**; carta 019 §5: «`IDEA` se traslada con un ejemplo propio». No nombra el repo, pero lo señala con artículo definido y el lector no puede abrirlo. **Dirección:** quitar la comparación («una aplicación de captura en campo que funciona sin señal») o remitir a lo propio (U-N13.1). La presidencia dice si cuenta como «nombrada» (P0).

2. **P2 · L127-L129 frente a L157 (§6.1 y §6.3).** §6.1 parte T5 en dos (17-24 «instalación y esqueleto», antes de T3; 33-36, integración), como `PC` L378-L391. §6.3 trae una sola fila «T5», después de T4, con U-N6.2 → U-N6.3. Quien sigue las horas instala a las 17 h y la ruta le da contenedores y entorno fijado después de las 32 h. Viene de `ART` §4.3.3. **Dirección:** una línea en §6.3 que diga qué se lee en 17-24 o que la fila cubre las dos partes; la fila de errata, a la presidencia.

3. **P2 · L115-L118 (§6.1).** Respuesta a la pregunta del escritor: sí. `PM:L15-L16` dice que «la vía PPS se cayó en favor de una nota *ad honorem*». `ART` L440 lo trae: «Si se arma sobre T-24 o sobre lo que siga a la nota *ad honorem*, se rehace…». El texto lo reduce a «otra versión del Plan» y afirma en presente que la PPS es la de los primeros lectores. La carta 019 §5 permite citar el Plan. **Dirección:** sumar la cláusula de `ART` L440, con ancla en `<!-- etapa 6: PM:L13-L16 -->`.

4. **P2 · L185-L186 (§6.5).** «Como mínimo: U-N8.0, T-N8.2.2 y T-N8.4.1» (de `TR-G5` L62, bien) no se cierra con lo que piden: U-N8.2 pide U-N8.1 y T-N8.0.5; T-N8.4.1 está en U-N8.4, que pide U-N8.3 y T-N5.8.2 (U-N8.4, «Qué hay que saber antes»). T-N5.8.2 no aparece en §6.5 y U-N5.8 no está en el recorrido esencial. **Dirección:** decir «con lo que cada uno pide antes», sumar T-N5.8.2 a la línea de U-N8.4 y no inventar horas.

5. **P3 · L145 (comentario `<!-- etapa 6 -->`).** Trae la ruta `BR/Piezas/Notas/Rutas-De-Lectura.escritura.md`, que llega a `RG/` con la 1163; el despacho: «En `RG/` no va nada de la bitácora». **Dirección:** dejar la búsqueda (términos y 0) y quitar la ruta de la nota.

6. **P3 · L155 y L158 (V-NOV).** Las filas T3 y T6–T7 llevan 26 y 24 enlaces en una celda, con flechas, punto y coma y paréntesis anidados. El novato se pierde al tercer «→». **Dirección:** romper esas dos filas en una lista numerada debajo de la tabla (sin cambiar el orden), o una fila por línea paralela.

7. **P3 · L87 (§3 paso 6).** `ART` L436: las remisiones de la guía 1 a N9 (T-N2.2.3 → T-N9.2.3; T-N4.10.2 → T-N9.4.6 y T-N9.4.7) «no lo vuelven un paso de esas rutas: se siguen por pregunta». El texto dice «El resto de ese complemento no lo necesitás». El lector de RL-1 se cruza esos enlaces en la guía 1. **Dirección:** media línea: «si la guía 1 te manda a Mapas, seguís el enlace como consulta (RL-5)».

## G1, G3, G4

- **G1 (forma de pieza):** índice, anclas del índice bien formadas (slug de GitHub), mermaid válido, ids de `ART` o de `TR-G5` 2.3. Sin frontmatter, como pieza.
- **G3:** fuera de los puntos 2 a 4, las rutas coinciden con `ART` §4.3.2-§4.3.3 y con los trazados.
- **G4 (lectura crítica):** el «¿Qué ruta me toca?» con mermaid y tabla funciona. El riesgo es §6 (14.470 caracteres, el 57 %), que es para el practicante y no para el lector general (punto 6).

**Largo:** 25.496 (`wc -m`), por debajo de 30.000; la regla 13 no se traslada. Sin alarma.
