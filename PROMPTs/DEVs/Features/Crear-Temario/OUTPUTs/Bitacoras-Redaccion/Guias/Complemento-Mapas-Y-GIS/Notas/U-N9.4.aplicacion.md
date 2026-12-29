Método: aplicador del capítulo (carta 019 §2.5; despacho 1150; carta 026 §3), fase 1150, tanda 3
Fecha: 2026-12-09 · Quién: aplicador de U-N9.4

# U-N9.4 · aplicación

**Caracteres (`wc -m`), antes → después:** apertura 5.092 → 5.581; T-N9.4.1 26.262 → 28.115; T-N9.4.6 22.351 → 22.731; T-N9.4.7 26.714 → 28.347; T-N9.4.2 20.142 → 20.142; T-N9.4.4 9.836 → 9.967; T-N9.4.3 25.410 → 25.652; T-N9.4.5 14.584 → 14.918; bloque EJ-N9.I 679 → 679 (intacto, pendiente de EJ-N9.I, decisión 4); total 151.070 → 156.132 (+3,4 %). Quitado: el párrafo «En C1» de T-N9.4.4.

**Alarma (026, l. 13):** T-N9.4.1 y T-N9.4.7 sobre 26.000 y bajo 30.000: el `diff` de `tsconfig.pruebas.json` (h. 5) y las órdenes del paso 3 (h. 2). T-N9.4.4 bajo 11.000, como en la escritura.

## Hallazgos

1. **Aplicado.** Respuesta y párrafo de T-N9.4.7 con las tres citas literales de RFC 7946 (§4 y Apéndice B.1), abiertas hoy: lo quitado es declarar otro SRC; otro, sólo por acuerdo previo. Ajustados criterio, punto clave y fuentes.
2. **Aplicado en el capítulo; pendiente de corrida (presidencia).** El paso 3 da las órdenes; `head`, `npm test` y `cmp` están en `SALIDA.md`; `dotnet run` y las copias, SIN VERIFICAR. **Presidencia, en `RG/`:** capturar esas órdenes; corregir `SALIDA.md` L32 (dice `.capa-invertida.geojson` «en lugar del fixture»; la corrida pisó `fixture/capa.geojson`), L128 (`"tipo":rc: 0`) y L54 (repite «el miembro `crs` has been removed»).
3. **Aplicado.** La historia de la prueba sale; queda lo que trae el bundle, con las dos citas (líneas en comentario: `dist/` no se versiona).
4. **Aplicado.** «Deja de valer si» y «Pruebas que la sostienen», en el orden de U-N1.7; `estado: aceptada`; ILUSTRATIVO en comentario; tabla del anexo ajustada.
5. **Aplicado.** `diff -u` contra EJ-N4.21 con sus rutas. `tsconfig.json`, `.npmrc` y `.gitignore`: `diff` sin diferencias.
6. **Aplicado.** «Para quién»: C1 a C5 en una línea, remitidos al marco §3; CTX-EXISTENTE no aplica.
7. **Aplicado.** Sale el de T-N9.4.4; T-N9.4.6, T-N9.4.7 y T-N9.4.5 dicen dónde está la diferencia.
8. **Aplicado.** Glosados en su primer uso: anfitrión, digest, bundle, acuse, capa de interop, callback; sumados a los términos de T-N9.4.1.
9. **Aplicado.** «según el Plan» en la respuesta y en la alternativa del ADR. Las condiciones de Google siguen sin abrir.
10. **Aplicado.** «el único dato llamado estado es el del bacheo» (`Detectado`/`Arreglado`); el ancla del caso va en comentario.
11. **Aplicado.** Salvedad de bUnit en T-N9.4.3 parte 1 y en la lista; el diagrama, rotulado «lo que arma EJ-N9.I».
12. **Diferido, no rechazado.** `RG/…/Mapas/` sin commit (`git status`: `??`). La presidencia agrega la revisión en «Dónde».

**V-NOV (Chromium):** aplicado. Orden de `playwright-core` y cita de su README («no-browser flavor», abierta hoy).

G4: sin cambios (PROPUESTA). Nada corrido.
