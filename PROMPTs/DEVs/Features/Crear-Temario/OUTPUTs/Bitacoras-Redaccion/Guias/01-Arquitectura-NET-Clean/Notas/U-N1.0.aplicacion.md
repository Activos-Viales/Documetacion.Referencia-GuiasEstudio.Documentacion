Método: aplicador (carta 019 §2.5; despacho 1144), fase 1144 · 2026-12-09

# U-N1.0 · aplicación

**Caracteres finales (`wc -m`):** apertura 2.953; T-N1.0.1 15.083; T-N1.0.2 28.405; total 46.441 (antes 31.618).

## Hallazgos

1. **P1 inventario · aplicado.** `grep` en orden de lectura: EJ-N1.17, .21, .11, .14, .22, .12, .13, .15, más EJ-N1.2 y EJ-N1.3 (LD `19fa5b9`) y EJ-N1.7 (LE `59399ba`). Columna nueva: el código del tramo. Casi todo aparece primero en EJ-N1.17 (cap. 2); interfaz en EJ-N1.2 (cap. 4); `record` en EJ-N1.21 V1; enum, constructor privado, `sealed` y extensión escrita en EJ-N1.14 (cap. 6). Antipatrón: `async` aparece en el capítulo 2. Se suma una fila, el constructor primario (EJ-N1.17), fuera de la lista del temario.
2. **P1 T-N1.1.3 sin preguntas · aplicado.** Cuatro bloques al final de T-N1.0.2, parte 2.
3. **P2 `Contains` · aplicado.** Sale de la respuesta de LINQ y pasa a «qué no es», con la cita oficial. Queda SIN VERIFICAR, **pendiente de corrida**: a qué método enlaza `CodigoDeTramo.cs:L28`.
4. **P2 material AC sin `SALIDA.md` · pendiente de corrida.** La presidencia asigna el id y la carpeta, y corre las dos pruebas y el rojo.
5. **P2 POO · aplicado.** Bloque propio de herencia, con `override`, `sealed` y el constructor primario, y su «qué no es» (la interfaz). Fila nueva en el inventario.
6. **P2 U-N1.4 · no aplica aquí.** Es un aviso para el aplicador de U-N1.4: el inventario sí nombra los rasgos.
7. **P3 E2 · aplicado.** Medido en EJ-N2.14 `883da15`: no suma rasgos.
8. **P3 versiones · aplicado.** C# 14, con dos páginas oficiales; la sintaxis `extension`; NUnit 4.3.2 en nuget.org, publicada el 2024-12-28 (la vigente es la 5.0.0).
9. **P3 G4 · aplicado.** Reescritas las preguntas de la excepción (frente a un resultado, con `ResultadoDelAlta` de EJ-N1.21) y de `static` («dato o método»). `IsAsciiDigit` pasa a «qué no es». Un párrafo encadena las preguntas por artefacto.
10. **P3 escenarios · aplicado.** Encabezados: E1, E2, E3, E7 y E1, E2, E3. E3 tiene fila propia en T-N1.0.1. El C3 mal usado sale de E1 (I0 a I2 van al texto). «Línea B/C» en las dos partes.
11. **P3 sin ancla · aplicado.** `List<T>`: cita de *Generics*. `Assert.Throws`: cita de NUnit más el rojo real de `ThrowsAsync` (EJ-N1.13, paso 3). Nombre mal escrito del enum: SIN VERIFICAR, **pendiente de corrida**.

## Para la presidencia

- EJ-N1.14, .15, .17, .21 y .22 no tienen commit: sus líneas salen de la copia de trabajo. Después del commit de cierre, completar la revisión en los tres comentarios `<!-- presidencia: … -->`. EJ-N1.17, .21 y .22 no tienen `SALIDA.md` en la copia: se citan sólo líneas.
- Tres comentarios marcan «pendiente de corrida»: el material, `Contains` y el enum mal escrito.
- T-N1.1.3 (U-N1.1) dice «la de T-N1.0.1»: tiene que apuntar a T-N1.0.2, donde están ahora las preguntas. No se editó: es otro capítulo.
- Fuentes nuevas, abiertas hoy y citadas textualmente: 10 páginas (Microsoft Learn, NUnit, nuget.org).
