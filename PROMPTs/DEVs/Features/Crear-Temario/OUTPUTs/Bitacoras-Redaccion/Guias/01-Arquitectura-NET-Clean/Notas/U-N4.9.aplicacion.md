# U-N4.9 · Aplicación (fase 1146, cap. 28)

2026-12-09 · aplicador (carta 019 §2.5). De los 12 hallazgos, se aplicaron 10, dos quedaron parciales y no se rechazó ninguno.

**Largo (`wc -m`, total / sin código):** apertura 7.789 / 7.233; T-N4.9.1 43.486 / 22.023; T-N4.9.2 25.008 / 14.690; T-N4.9.3 35.330 / 13.557. Capítulo: 111.613 (antes, 101.220). El aumento viene de cuatro bloques M4, copiados de `RG/` con un script.

**Hallazgos**
1. Aplicado. L187 nombra la excepción de `ReconnectModal.razor.css`, y T-N4.9.3 explica el hueco de `HojaTests` como lectura del código. **Pendiente de corrida.**
2. Aplicado. Rige el W3C: abrir por activación y cerrar con Escape y al salir el foco. Las citas se cotejaron hoy. Se ajustaron el resumen, la respuesta y las partes 5 y 6, los puntos clave y la lista. El texto dice que EJ-N4.19 todavía abre por foco. **Pendiente de corrida.** La errata a `ART` T-N4.9.1 y a `ENM-E` E1 le toca a la presidencia.
3. Aplicado. Quedan SIN VERIFICAR, con la cita literal de Learn (cotejada hoy), en la apertura, en T-N4.9.2 §2 y en su lista.
4. Aplicado. Las páginas de error de EJ-N4.19 sí llevan el cascarón.
5. Parcial. Van completos los dos `.csproj` (el de pruebas, con NUnit3TestAdapter 5.0.0), `_Imports.razor` y `Fuentes.cs`. `DatosDeEjemplo.cs` y `Formato.cs` quedan nombrados con su ruta, y `Program.cs`, `Routes.razor` y `ReconnectModal` se declaran de la plantilla (README). La fuente de bUnit, NUnit y Mvc.Testing, y el efecto de `BlazorDisableThrowNavigationException`, van SIN VERIFICAR.
6. Aplicado. Se usa la pregunta de `ART`, con los vecinos «menú lateral» y «layout».
7. Aplicado, por la vía de las cuatro condiciones, una sin prueba. Se cambió en §2, §3 y §6, en los puntos clave y en la lista. **Pendiente de corrida:** la cuarta prueba.
8. Aplicado: `<!-- etapa 6 -->` en U-N3.3 (6), U-N3.1, T-N3.1.5 y U-N6.5.
9. Aplicado.
10. Aplicado: «seis rutas», y E4 en las cabeceras de T-N4.9.1 y T-N4.9.3.
11. Aplicado. L83 se partió en tres. Abrí MDN (10/11/2026) y la cita es literal. Salió lo de «sistema operativo o navegador», que no tenía fuente.
12. Parcial. La DoD 4 queda acotada a «integrada», y el arranque desde cero, en U-N6.5. La revisión de `RG/` espera el commit.

**V-NOV:** se definieron `WebApplicationFactory` y AngleSharp.

**Pendiente de corrida (presidencia), en EJ-N4.19:**
- `Navegacion.razor`: sin apertura por foco, que cierre con `focusout`, y su prueba;
- `HojaTests`: los `*.razor.css` (salvo la reconexión), los colores con nombre y la prueba del foco (`:focus-visible` presente y ningún `outline: none|0`).

Después se reinsertan los tres bloques y se quitan «todavía» y «pendiente» de T-N4.9.1 y T-N4.9.3.
