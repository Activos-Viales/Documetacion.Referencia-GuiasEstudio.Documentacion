Método: revisor de costura, sin cómputo (carta 027 §2.2; despacho 1234), grupo G5 · 2026-12-09

# Costura G5 · revisión (U-N2.8, U-N2.4, U-N2.5, U-N2.6)

**Veredicto: CONFORME.**

**Correcciones (Edit, sólo esas líneas):**
- U-N2.4 L83 (EJ-N2.I H1): «(A CONSTRUIR: se construye en la ola 3)» pasa a «([T-N2.6.2](#t-n2-6-2), parte 4)».
- U-N2.4 L590: la pista decía que el `UpdateData` del nombre «no se corrió». Ahora dice «se midió en el paso 15». El ejecutor alineó L276 y L612, pero no esta.
- U-N2.8 L76: el «Dónde» de EJ-N2.16 suma el digest («Qué se corrió»), como los otros tres capítulos (lista 1214).

**Cotejo:**
- Cada pendiente de G5 está hecho o tiene su motivo. H8 en el paso 14; el cambio de nombre en EJ-N2.9, paso 15. `ExecuteUpdate`: 85 con base y 65 sin base, igual en README, apertura y `SALIDA.md`. El script de vuelta: paso 12, igual a U-N2.5 L286. `-T template0`, el digest, README L5 de EJ-N2.I y L55 de EJ-N2.12.
- Código igual a `RG/`: el extracto de `ExecuteUpdateAsync` (U-N2.5 L488-489). En U-N2.6, el guion 3 (L375-377 y L419) y la plantilla (L615). La cita de `template0` (L300) existe.
- `RG/` sin bitácora (`grep` en EJ-N2.9, .11, .12, .13, .16 y EJ-N2.I): 0.
- Remisiones: los ids de la guía existen; los de otras guías llevan `<!-- etapa 6 -->`; los EJ remitidos están en `RG/`.
- Nada de G5 encendido (`docker ps --filter name=guias-`: sólo g7 y g9) y ningún volumen `guias-ej-n2-12-*`.

**Queda, con motivo:**
- EJ-N2.I H12: el par «`/capas` da 200 y "levantó"» frente a «una consulta que lea la base» en la parte 6 de T-N2.6.2 no se sumó: es contenido nuevo, y el despacho dice «corrige y no agrega». Pasa a la presidencia o a la 1236.
- EJ-N2.I H5, opcional: queda fuera de la autorización (ver la nota del ejecutor).
- Para el commit (EJ-N2.I H6): «revisión pendiente» en U-N2.4 (L25, L245, L636, L824), U-N2.5 (L565, L753), U-N2.6 (L279, L646) y U-N2.8 (L76, L321, L503). También el `<!-- presidencia -->` de U-N2.6 L447 y el commit de EJ-N2.9 con el catálogo.
- U-N2.5 L91, «A CONSTRUIR» en E2: es el estado del escenario, no una marca de fase.

**Para G6 a G12:** la etiqueta de PostGIS se asignó por última vez a las 08:49:51 UTC del 9/12 (`LastTagTime`). Las corridas de G5 son posteriores. La nota del ejecutor dice «anterior a todas las corridas de la guía», pero EJ-N2.10 corrió a las 06:27 UTC. Para una corrida anterior a esa hora, el digest es SIN VERIFICAR: un nuevo `tag` cambia la hora aunque la imagen sea la misma.

**Para el barrido:** T-N2.6.2 mide 30.904 (alarma de la carta 026).
