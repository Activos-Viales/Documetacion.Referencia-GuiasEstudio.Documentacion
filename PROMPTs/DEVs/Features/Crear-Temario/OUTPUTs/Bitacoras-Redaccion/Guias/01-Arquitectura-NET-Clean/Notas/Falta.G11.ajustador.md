# Falta: G11, ajustador (fase 1236)

U-N4.4, U-N4.5 y U-N4.6. Script en el área de trabajo de la sesión; diffs en `Notas/diffs/U-N4.{4,5,6}.1236.diff`. Antes de escribir se comprobó que los 83 bloques de código existentes quedaron iguales y en el mismo orden.

## Caracteres (`wc -m`)

| Capítulo | Antes | Después | Diferencia |
| --- | --- | --- | --- |
| U-N4.4 | 132.574 | 137.248 | +4.674 (+3,5 %) |
| U-N4.5 | 83.897 | 89.753 | +5.856 (+7,0 %) |
| U-N4.6 | 29.086 | 31.298 | +2.212 (+7,6 %) |

## Pistas

- **U-N4.4:** las 31 preguntas tienen pista (30 nuevas; T-N4.4.6 ya traía una). Respuesta incompleta en dos: T-N4.4.4, «punto de quiebre» (la prueba en navegador no se corrió; la pista lo dice: SIN VERIFICAR); T-N4.4.2, «Escribí la prueba» (el código de `DialogTests` no está en la guía; la pista remite al ejemplo y a T-N5.5.2).
- **U-N4.5:** 10 de 10.
- **U-N4.6:** 5 de 5.

Todas remiten a anclas que ya existen (`#t-n4-…`, `#u-n4-4`) y nombran la parte. Ninguna da la respuesta.

## Órdenes

- **Sumadas.** U-N4.4: publicar el puerto de EJ-N4.6 (paso 6). U-N4.5: fallas de los pasos 6 y 7 (`sed`, build, test); pasos 8, 9, 10 y 10.1 (base, siembra, API, panel e ingreso con `curl`); fallas de los pasos 11 y 12 (`sed`, build, relanzar). U-N4.6: abrir el contenedor y compilar; falla del paso 4 (copia, build, run, `curl`, `kill`, restauración).
- **Faltan en `SALIDA.md` de EJ-N4.12 (no se inventaron):** cómo se obtiene `<token>`, que el ingreso y los pasos 10.3 y 11 necesitan; la orden que para la API y el panel antes de relanzarlos (pasos 11 y 12); y la copia previa a `/tmp/*.orig`, de la que dependen `diff` y `cp` (pasos 6, 7, 11 y 12). Sin eso, el lector no puede deshacer las fallas sólo con la guía.

## Ajuste mecánico

- **Fuentes.** Queda completa sólo la primera mención del capítulo. U-N4.4: Lab-E2E.WebBlazor se acorta en 4 «Fuentes» y en un «Dónde» de EJ-N4.7, y la segunda mención de `MS-CSS` pasa a sigla; las dos formas cortas remiten a la sección que trae la cita completa. U-N4.5: la página de autorización repetida pierde la fecha y conserva el enlace; se define `DOC-UX`, que se usaba sin definir. U-N4.6: salen 3 fechas de las citas del texto.
- **Versión y entorno:** sin cambios. Las 22 menciones están en «Precondiciones», «Fuentes», la tabla de la parte 3 o «Qué se necesita», ya en forma corta.
- **«En C1»:** 8 párrafos, y todos dicen qué cambia con B o con C. Quedan.

## Siglas

- E, C, B/C e I se explican en «Para quién» y se remiten a `MR` §2, §3 y §5 con las anclas `#mr-…`. En U-N4.4, `MR` se enlaza la primera vez.
- Anclas de la bitácora pasadas a `<!-- etapa 6 -->`: U-N4.4 2, U-N4.5 7, U-N4.6 4. Con el criterio de U-N3.6, también las `PA:L…`. No queda ninguna visible.

## Para la presidencia

1. Las tres órdenes de EJ-N4.12 que faltan (arriba).
2. Lab-E2E.WebBlazor no tiene sigla: usé su nombre con remisión. Si otro grupo crea una, hay que unificarla.
3. El ahorro del ajuste mecánico no se midió por separado: el aumento es, casi entero, de pistas y órdenes.
