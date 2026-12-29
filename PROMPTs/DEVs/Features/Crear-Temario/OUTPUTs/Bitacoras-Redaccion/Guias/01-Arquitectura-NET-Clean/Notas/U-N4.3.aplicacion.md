# U-N4.3 · Aplicación (fase 1147, cap. 35)

2026-12-09. Aplicador (019 §2.5). 11 hallazgos y G4: 8 aplicados, 1 sin cambios (se conserva), 1 en parte, 1 derivado a la presidencia. Sin corridas. `MS-FV` reabierta hoy: las dos citas nuevas son literales.

1. **Aplicado, pendiente de corrida.** EJ-N4.5: «sin salida registrada, pendiente de corrida» en la cabecera de T-N4.3.1, en su parte 4 (con comentario: carpeta con README y SALIDA) y en la parte 4 de T-N4.3.2.
2. **Sin cambios.** Se conserva el comentario «pendiente de la presidencia» del 422 (`dato` frente a `errors`). Cuando decida, se alinean T-N4.3.1 (parte 2) y el anexo de T-N4.3.3.
3. **Aplicado.** La baja física es del ejemplo (`ART:L896`, «baja con guarda que nombra el tramo»), y la matriz (§6) no la fija: una línea en la apertura, otra en T-N4.3.3 (parte 2) y la fila E1 de T-N4.3.5. **Para la presidencia:** una fila de baja en la versión 0.3 del caso.
4. **Aplicado en parte.** La apertura cita la fila entera de `PA:L206` (verificada) y dice que HC-6 no tiene pantalla aquí: la API de la guía no la publica (T-N3.2.3) y el formulario sería el de la modificación del tramo. **Para la presidencia:** HC-6 no tiene lugar en ningún U-N4.x.
5. **Aplicado.**
   - a) «Se borra cuando cambia el campo»: SIN VERIFICAR, porque ninguna de las 6 pruebas lo mide.
   - b) `NotifyValidationStateChanged`: va con su cita en la parte 4 y una fila en la parte 6 de T-N4.3.1.
   - c) La región viva fuera del `@if`: una fila en la parte 6 de T-N4.3.1 (`role="alert"`) y otra en la de T-N4.3.5 (`role="status"`, criterio de esta guía). `MS-FV` entra en las fuentes de T-N4.3.5.
   - b) y c) quedan **pendientes de corrida** en EJ-N4.11 y EJ-N4.20.
6. **Pendiente de corrida.** El digest de `postgis/postgis:18-3.7` (`docker image inspect`): marcado en la apertura, con un comentario.
7. **Aplicado.** T-N4.3.2, parte 4: `table-wrap` con `overflow-x: auto` (`panel.css:L172`). La pantalla angosta queda SIN VERIFICAR.
8. **Aplicado.** «sin código», anclado a `AbmDeTramos.razor:L89`, va SIN VERIFICAR.
9. **Aplicado.** «1,234 m² (en el JSON, `1.234`)» y «100.000 m² (`100000`)». El comentario del código (L1434) no se toca: coincide con `RG/`.
10. **Aplicado.** E5 de T-N4.3.1 y de T-N4.3.5: `[T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->`, con U-N4.8 como contexto.
11. **Para la presidencia:** errata `ART:L867` («ordenado por nombre» → «ordenado por código»). Ya aclarado en T-N4.3.4.

**G4 (PROPUESTA).** Las PI son de `ART`: no se cambian. La propuesta de T-N4.3.1 entra como primera pregunta guía. Las de T-N4.3.2 y T-N4.3.3 ya están cubiertas por sus preguntas guía (L1221 y L2112). **Para la presidencia:** las tres, como propuesta para `ART` 2.1.x.

**Caracteres finales (`wc -m`, antes → ahora):**
- apertura: 7.598 → 8.605;
- T-N4.3.1: 31.041 → 32.451;
- T-N4.3.2: 42.060 → 42.488;
- T-N4.3.3: 47.143 → 47.313;
- T-N4.3.4: 19.167 (sin cambios);
- T-N4.3.5: 21.748 → 22.703;
- archivo: 168.757 → 172.727.
