# LG-MAP 2.0 · Aplicación de la revisión (carta 018 §3)

Fecha: 2026-12-08 · Aplicador (carta 018 §3) · Aplicación 1.1 en `version-1.1/Aplicacion.md`.

Todo se corrigió en `LG-MAP.def.json`; el generador y el verificador no cambiaron. Cada hallazgo se cotejó con `ART` §5.8.2 (L1342-L1378) y el trazado (§3, §4 y §5).

| H | Decisión | Qué se hizo y por qué |
| --- | --- | --- |
| H1 | Aplicado | La cabecera de cada paso suma «se evalúa:» con la columna «Evaluación» de `ART` (L1346-L1350): DoD 1; la ficha del tramo sintético; las pruebas 4, 5, 6, 9 y 11 del Anexo B; las pruebas 7 y 3; el informe Leaflet frente a Mapsui. Las cajas «Lo que se evalúa» de los pasos 2 y 5 quedan. |
| H2 | Aplicado | Nueva línea en la cabecera, «Cómo se trabaja cada capítulo»: las pruebas del Anexo B como criterios de aceptación de la historia (→ guía 3, U-N7.3) o como criterios de la spec (→ guía 5, N8). Sale de `ART` L1378 y del trazado §4, fila «Historia y spec». Las letras B y C no se copian porque el novato no las puede resolver. |
| H3 | Aplicado | La nota «Leaflet y el fondo OSM» suma «El fondo entra con la compuerta de la guía 1, U-N4.10, y queda A MEDIR en el piloto». Nueva nota del paso 4, «Preguntas para cerrar el paso», con las dos preguntas guía de `ART` L1378. D1 del `LEEME.md` se corrigió. |
| H4 | Aplicado | T-N9.5.1: «Política de OSM citada por el documento de la idea, SIN VERIFICAR · no es el GPS…» (`ART` L1374). |
| H5 | Aplicado | Las dos cajas dicen «Ficha de capa (plantilla PROPUESTA)», con «se llena en T-N9.2.1» y «se completa en T-N9.3.3» (trazado §5). Se quitaron EJ-N9.2 y EJ-N9.5, que son ejemplos (§3). Las marcas del pie suman PROPUESTA y SIN VERIFICAR. Se corrigió D4. |
| H6 | Aplicado en parte | Las siglas suman DoD, estudio de factibilidad, MIT, Etapa 2, bundle JS, costura y EJ-N9.I. «La idea» pasa a «el documento de la idea». **Rechazado:** T1–T3, porque «T3» no aparece en la lámina (`grep` en el SVG: 0); «en lo conceptual» se lee sin la sigla. |
| H7 | Aplicado en parte | La primera caja del paso 1 ya no repite la pregunta del recuadro de apertura: queda sólo el artefacto. El verificador sigue encontrando el elemento 2 en la caja de la apertura. **No aplicado:** rellenar la mitad baja de la columna derecha del paso 1. La maquetación es automática, y llenarla pediría contenido que `ART` no da para U-N9.1. |
| H8 | Aplicado | Las remisiones van sin glosa. Sólo las dos de U-N1.7 del paso 3 la conservan, porque se distinguen por ella. Se quitó del paso 2 «→ guía 3, T-N7.3.2», que ya está en el paso 1 y en «Lo leen». Quedan 17. |

## Verificación y render

- `python3 Generadores/lgmap.py` y luego `LGMAP_PRIVADOS='<9 términos>' python3 Generadores/verificar_lgmap.py`: **VERDE en los 11 controles**. Los números: 5 unidades y 23 temas, 15 elementos de la §6, 99 formas, 381 renglones, 90 trazos y 27 flechas.
- Render con la regla 5: `LG-MAP-pantalla.png` de 2.400 × 6.020, en 2,94 s, y `LG-MAP.png` de 3.600 × 9.030, en 4,88 s. Sin «BLOQUEO: render».
- Se miró con Read en 5 recortes (`recortes-aplicacion/a0` a `a4`). Todo lo nuevo se lee y nada se pisa. El cuerpo sigue en 22 px.
- `LEEME.md`: se actualizaron las zonas, las cuentas (11 notas y 17 remisiones), D1, D2, D4 y D10, y se sumó la fila 2.0 de la aplicación al «Control de cambios».

## ¿Un novato entiende la guía entera?

Sí. Ahora ve cómo se lo evalúa en cada paso y cómo se trabaja cada capítulo. También puede resolver en el pie los términos que lo trababan.
