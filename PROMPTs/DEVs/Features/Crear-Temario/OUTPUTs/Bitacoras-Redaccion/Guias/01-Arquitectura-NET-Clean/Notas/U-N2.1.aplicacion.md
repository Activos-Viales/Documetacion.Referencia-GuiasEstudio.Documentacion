# U-N2.1 · Aplicación (fase 1145, caps. 14 y 16)

2026-12-09. Revisé los 12 hallazgos contra `ARQ` (L1717, L1727, L2238–L2240), `SALIDA.md` de EJ-N2.7 (pasos 2, 12 y 19), `Caso-De-Estudio.md` §4 y §8, el código de EJ-N2.7 y la página *Indexes* de Microsoft Learn, abierta otra vez. Apliqué los 12. No rechacé ninguno.

## Hallazgos

1. **Aplicado.** La cita va rotulada como criterio de esta guía, con L1727 textual, en T-N2.1.1 y T-N2.1.2; L1727 se suma a las Fuentes de T-N2.1.2.
2. **Aplicado como SIN VERIFICAR** en la fila E3, en la pregunta guía y en el punto clave. La parte 4 dice ahora que también falta verificar qué excepción ve el llamador. **Pendiente de corrida (presidencia):** una prueba con base que inserte `RX12` por SQL, lea y capture la excepción real.
3. **Aplicado.** Se suma `IX_Tramos_RutaCodigo` al extracto. El texto dice «los otros dos» (`IX_Rutas_ZonaId`, `IX_Zonas_Nombre`), cuatro en total, con la cita del índice sobre cada foránea.
4. **Aplicado.** El par malo ya no dice «10 y 10», y el bueno nombra las dos constantes que sí se usan. Un párrafo dice que `TramoConfiguration` no las usa (`HasMaxLength(10)`, `HasPrecision(9, 3)`) y que es la mejora pendiente. **Nota a la cadena:** una constante pública de largo en `CodigoDeTramo` y la precisión tomada de `Tramo.DecimalesDeLaProgresiva`.
5. **Aplicado.** La respuesta suma el tipo y el largo. La tabla tiene la columna «Dónde más se valida (§4)», y para las progresivas dice «la base: SIN VERIFICAR (§8)», con el rango y los decimales en el dominio.
6. **Aplicado.** La segunda pregunta de T-N2.1.3 remite a T-N1.5.2 y dice qué agrega la sección. El puerto se presenta como el de EJ-N1.13, sin cambios, y lo escrito a mano es el adaptador.
7. **Aplicado.** `ARQ`, `ARQ:L…` y `LAB/` se explican en su primer uso (T-N2.1.1, parte 2). Las cuatro Fuentes llevan el enlace, la ruta, la versión 2.5.0, `19fa5b9` para la guía, `203ebd7` para las capturas y la fecha.
8. **Aplicado.** El `grep` es el de `SALIDA.md`. **Para la presidencia:** el paso 1 de `SALIDA.md` no muestra cómo se creó `/tmp/huella-antes`, y la guía escribe `sha256sum … > /tmp/huella-antes`.
9. **Aplicado.** Dice «67 en verde con la base levantada (36, 8, 21 y 2), 7 contra PostgreSQL».
10. **Aplicado.** El aviso ⚠ dice ahora que la segunda instrucción lo pide y que sin ella la primera sobra.
11. **Aplicado.** El ancla dice L2238–L2240. En la celda C3 de T-N2.1.1 va la explicación (I0 esquema, I2 configuración, `ART` §7), y en la de T-N2.1.2, «—».
12. **Aplicado.** En «Qué se necesita» de T-N2.1.3 y de T-N2.1.5 hay una línea: la salida con PostgreSQL se lee aquí y se reproduce después de T-N2.2.1 y T-N2.3.1.

## Caracteres finales (`wc -m`)

| Bloque | Caracteres |
| --- | --- |
| Apertura | 5.163 |
| T-N2.1.4 | 19.401 |
| T-N2.1.1 | 17.891 |
| T-N2.1.2 | 11.798 |
| Continuación (cabecera) | 523 |
| T-N2.1.3 | 13.496 |
| T-N2.1.5 | 11.094 |
| Total | 79.366 (antes: 74.575) |

Sin BLOQUEO.
