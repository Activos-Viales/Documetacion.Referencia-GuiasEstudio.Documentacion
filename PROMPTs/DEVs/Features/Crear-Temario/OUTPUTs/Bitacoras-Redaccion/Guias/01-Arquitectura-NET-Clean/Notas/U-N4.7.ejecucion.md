# U-N4.7 · ejecución (fase 1147, cap. 40)

2026-12-09. Ejecutor (carta 019 §2.2). Partí de EJ-N4.10 (U-N4.2, terminado). Corrí sobre copias. Sin commit.

| Ejemplo | Estado | Salida | Turnos |
| --- | --- | --- | --- |
| EJ-N4.14 (AC) | construido y corrido: copia de EJ-N4.10 (prefijo EJ-N4.14, RootNamespace sin prefijo, `.slnx`) + `aria-describedby` por campo + pruebas `Accesibilidad/` + `ACCESIBILIDAD.md` + `USABILIDAD/` (Guion, Registro, Revision-Heuristica) | `RG/Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/SALIDA.md` (8 pasos, 2 fallas) | 1075 base + 1077 SDK (08:11–08:14); antes 1060, 1067/1072; 1080 `Ejemplos.sln` |

En `Ejemplos/README.md` y en `Ejemplos.sln` (12 proyectos, bajo 01-Clean). Volumen `guias-n414-pg` borrado. Cómputo ≈ 10 min.

**Lo medido, para la escritura**
- 194 en verde con base y API (72 del panel: 14 de accesibilidad, 10 sin API y 4 contra la API).
- A11Y-ALTA-2 (3.3.1): el 422 real deja `#codigo aria-invalid="true"` y asocia «Por ejemplo, RN99990040. | La ruta RN1234 no existe.». `aria-invalid` lo pone Blazor; el `aria-describedby` lo agrega el ejemplo.
- Falla 1 (sin `aria-describedby` en Código): 3 de 14 fallan; `FlujoDelAltaTests` sigue 15/15: se ve igual y falla el requisito.
- Falla 2 (`tabindex="-1"` en «Cargar otro tramo»): 1 de 3 falla; la prueba del flujo que lo cliquea sigue verde.
- La barra tiene un `div` con `onclick` (el fondo del cajón): excepción escrita, con su equivalente de teclado probado.

**Decisiones técnicas que se avisan**
1. La comprobación de 2.1.1 mira sólo eventos del puntero (F54). La primera versión marcaba los `onkeydown` de contenedor de la barra (Escape) y daba falso positivo (turno 1060).
2. Sin clase en los contenedores `…-error`: `HojaTests` rechazó `form__error` (corrida 1067/1072); quedó sólo el `id`.
3. Prueba con usuario: guion y planilla vacía; no se condujo ninguna sesión, ni hay tasa medida. Umbrales del guion (2 min, 10 min) son decisión del guion, dicho en el texto. Sin escala de gravedad (no verificada): columna «¿impidió completar?».
4. Revisión heurística hecha por el ejecutor, con evidencia de pasos medidos de EJ-N4.10 y de esta carpeta; hallazgos H1–H4.
5. El alta del bacheo (PA:L309) no está en la copia (es de EJ-N4.11); dicho en el README.
6. `FLU-ALTA-TRAMO.md` copiado con una nota: sus pasos remiten a la SALIDA de EJ-N4.10.

**Fuentes abiertas (2026-12-09):** w3.org/WAI/WCAG22/Understanding/keyboard.html y …/error-identification.html (ARIA21 no figura entre las técnicas suficientes de 3.3.1: no se cita); nngroup.com/articles/ten-usability-heuristics/ (24/4/1994, revisado 30/1/2024).

**SIN VERIFICAR:** navegador (Tab, foco, lector de pantalla); digest de PostGIS; SUS.

Sin BLOQUEO.
