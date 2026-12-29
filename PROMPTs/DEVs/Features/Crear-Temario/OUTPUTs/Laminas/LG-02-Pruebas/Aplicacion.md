# LG-02 2.0 · pizarra · aplicación (carta 018 §3, aplicador)

Fecha: 2026-12-08. Se aplicó `Revision.md` (9 hallazgos) sobre `LG-02.def.json` y, para H7, sobre `Generadores/lg02.py`. La aplicación de la 1.1 está en `version-1.1/Aplicacion.md`.

## Hallazgos

| # | Decisión | Qué se hizo y por qué |
| --- | --- | --- |
| H1 | Aplicado | El informe de aceptación (A6c, U-N5.6) pasa al final del paso 7, después del registro de defectos, con «se escribe al cerrar el compromiso». La nota «Qué no es la aceptación» del paso 6 lo anuncia. Es el orden del trazado §6 (L172). No se usó la flecha de vuelta que proponía la revisión: el carril está ocupado por la vuelta del paso 8, y la flecha central habría cruzado la caja |
| H2 | Aplicado | Confirmado en `FPT:L1663-L1670` («incompleto de forma automática —y ninguna cuenta cambia ese estado a mano—») y en `ART` T-N9.3.4 (reglas en la base: fuera de la provincia, tramo incompleto). El ejemplo del paso 1 dice: unitaria en Domain si la regla corre en la aplicación; si el alta entra por QGIS, la misma regla se prueba en la base (paso 4). Rótulo: EJ-N5.7, que es el de la afirmación (trazado §3, L75 y L88). La marca del paso 2 suma lo mismo |
| H3 | Aplicado como pregunta abierta | `ART` no dice si la «capa de aplicación» del Plan incluye Domain: una glosa propia sería inventada. El punto 2 queda con el texto del Plan entre comillas, y la nota N6b lo marca como pregunta abierta para la guía |
| H4 | Aplicado | Glosas en el lugar: DAL (nota del paso 1), PostGIS (T-N5.4.1, con «→ guía 1, U-N2.2»), «del Plan de Trabajo» (T-N5.4.2, la rama B y la tabla del pie), compromiso (T-N5.6.4, `ART:L131`), C2 (T-N5.5.3, `ART:L175`), SDD (rama C), spec (nota N8, de T-N8.1.1), `TC-` y `RF-` (plantilla del caso). «tarea 8» queda como tarea del Plan de Trabajo |
| H5 | Aplicado | El paso 4 tiene dos ejemplos: EJ-N5.8 (fecha, autor y suplantación, ILUSTRATIVO, de U-N5.4 y U-N3.6) y EJ-N5.13, marcado complementario, con la cita literal de N9 §6 que trae el trazado §4 (L118) y su «Fuente:» |
| H6 | Aplicado | La plantilla del caso suma «poscondiciones» (trazado §5, L134) |
| H7 | Aplicado en el generador | Con más de un ítem por columna, cada uno lleva viñeta, sangría y una separación de 8 px. Afecta sólo a MB5 |
| H8 | Aplicado | El paso 3 suma «→ guía 5, U-N8.3» y «→ guía 6, U-N12.6» (trazado §4, L126-L127). Son sólo etiquetas |
| H9 | Aplicado | Las líneas L1555-L1567, L1607-L1619 y L1663-L1670 son de `FPT`, comprobado con `sed -n`. Las fuentes del `LEEME.md` y de la definición dicen ahora `FPT`, con el resumen en `PA:L239`, que es la cita de `ART` para T-N5.6.3 |

Ninguno se rechazó.

## Verificación y render

- `python3 Generadores/lg02.py`: 2400 × 8444 px, 91 cajas, 508 renglones y 51 trazos.
- `verificar_lg02.py`: verde en los once controles, con 15 términos privados en `LG02_PRIVADOS` (hosts, nombres de servicios propios y personas). La lista no se escribe. Por eso, la prueba aislada del `LEEME.md` ya no nombra el término privado que usó.
- Render con la regla 5: pantalla, 2400 × 8444 en 1,7 s; impresión, 3600 × 12666 en 3,0 s.
- Se miraron los recortes `recortes/apl20-paso1-der.png`, `apl20-paso4.png`, `apl20-paso5-der.png`, `apl20-pasos6-7.png` y `apl20-paso8-pie.png`. No hay texto cortado ni superpuesto. Las viñetas de MB5 se leen separadas, y la flecha central baja del registro de defectos al informe y de ahí al pipeline.

## Lo que queda

- **La pregunta abierta de H3:** si el punto 2 del terminado incluye Domain. La responde quien escriba T-N5.6.3, o quien pidió.
- **El orden informe → pipeline:** la flecha central lleva del informe de aceptación al paso 8. El pipeline corre en cada integración, no después de la aceptación. La vuelta «se realimenta» lo muestra, pero quien pidió puede querer una nota.
- **El `LEEME.md`** suma la fila 2.0 al control de cambios, y las decisiones D3, D7, D12 y D13.
