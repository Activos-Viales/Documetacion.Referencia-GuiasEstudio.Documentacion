# U-N4.7 · Aplicación (fase 1147, cap. 40)

2026-12-09. Aplicador (019 §2.5). Citas nuevas releídas hoy en la página o en el archivo (R3).

**Caracteres (`wc -m`):** apertura 6.162; T-N4.7.1 14.804; T-N4.7.2 21.403; T-N4.7.3 10.594; T-N4.7.4 52.153; total 105.116 (antes 99.722). T-N4.7.4 sigue por encima de 30.000 (M4; 019 §5: no se recorta).

| H | Qué se hizo |
| --- | --- |
| 1 | Aplicado en la prosa: parte 2 acotada a los controles, con cita de MDN (`MDN-TABINDEX`, abierta hoy) y «qué no es» del foco programático; antipatrón y punto clave ajustados; párrafo «Lo que esta versión mira de más» tras `Requisitos.cs`. `ACCESIBILIDAD.md` (punto 2) y `SoloConTeclado` quedan como corrieron. **Pendiente de corrida:** la condición acotada en `Requisitos.cs` y el punto 2 nuevo en `RG/`; la falla 2 sigue valiendo |
| 2 | Aplicado en L163, L427 y L443: `PA:L309` pide la prueba de una tarea; la tasa como aceptación es de `DOC-UX:L125` (ambas releídas) |
| 3 | Aplicado: L8 con lo que toma T-N5.7.2 (`ART:L937`, `ART:L473`); consigna del bacheo con HC-5 (RN99990020, km 3,25, 1,80 m²), sin botones; éxito por el acuse citado de `SALIDA.md` de EJ-N4.11 (paso 10), y aviso de que la semilla ya trae un bacheo en el km 3,25 (paso 7); L25 y la fila E2 remiten a la consigna. `Guion.md` de `RG/` no se toca |
| 4 | Aplicado: las dos líneas del «Ya existe…» pegadas desde `SALIDA.md`, paso 3 |
| 5 | Aplicado: las órdenes son las del lector (`README.md`); `SALIDA.md` corrió en el SDK con `--network container:tramos-pg` y `--no-build` (verificado) |
| 6 | Aplicado: «la edición vigente de la versión 2.2 es del 12 de diciembre de 2024» |
| 7 | Aplicado: cita completa de `DOC-UX:L409` |
| 8 | Aplicado con ancla: `grep -i accesib` en `FPT` da 4 casos (L135, L203, L991, L1980), los cuatro de acceso; WCAG, 0 |
| 9 | Aplicado en el comentario de `DelPuntero` («Enter o Espacio en un botón; Enter en un enlace»), con cita de la APG (`APG-ENLACE`, abierta hoy). **Presidencia:** llevar el mismo comentario a `Requisitos.cs` en `RG/` (no cambia el comportamiento; sin corrida) |
| 10 | Aplicado en el texto, tras las pruebas sin API: la del 400 no mira «ningún otro» ni el aviso; lo cubre la prueba contra la API. **Pendiente de corrida:** sumar las dos aserciones |
| 11 | Aplicado: renglón que ordena la parte 4 de T-N4.7.4. El largo se señala; no se recortó |
| 12 | Sin cambio en el texto (no usa el digest). **Pendiente de corrida:** `docker image inspect --format '{{index .RepoDigests 0}}' postgis/postgis:18-3.7` |

**Fuentes nuevas:** MDN *tabindex* (modificada 17/4/2026) y APG *Link Pattern*, en la parte 7 de T-N4.7.4; `SALIDA.md` de EJ-N4.11, en la de T-N4.7.2.

**R5:** «MDN tabindex negative value focus programmatically» → MDN *tabindex*; «ARIA APG link pattern keyboard interaction» → APG *Link Pattern*.

**Abierto para la presidencia:** las corridas de H1, H10 y H12, y el comentario de H9 en `RG/`. Sin BLOQUEO.
