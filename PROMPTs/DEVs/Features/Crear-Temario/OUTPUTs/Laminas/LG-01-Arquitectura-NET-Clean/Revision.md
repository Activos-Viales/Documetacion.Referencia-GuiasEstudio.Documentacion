Método: revisión de la pizarra (carta 018, §3), fase 1187
Fecha-hora: 2026-12-08
Quién: revisor de LG-01

# Revisión de LG-01 2.0 · pizarra

**Qué se miró.** `LG-01-pantalla.png` entero (cuatro tiras) y recortes a escala real en `recortes/rev-*.png`; el molde, `LC/insumos/mapa-simple-referencia.png`; `LG-01.def.json`; `LEEME.md`; el trazado (§2 a §4 y §6); `ART`.

**Verificador.** `verificar_lg01.py`, con nueve términos privados en la variable: verde en los once controles. El SVG se regenera igual byte a byte. La pantalla, renderizada otra vez con la regla 5 (4,2 s), da 0 píxeles distintos.

**Lo que está bien.**
- **Cobertura:** los 160 ids de la §2 (37 unidades y 123 temas) están en la definición. Se contrastó aparte, con `grep`.
- **El molde:** cada paso tiene su pregunta, la caja mono, el ejemplo y su marca.
- **Las cifras tienen ancla en `ART`:** 14-11-2028 (L644), 10.0.3 (L730), RPL-1.5 (L675), 992 px (L859) y 409/422 (L819).
- **Las citas «…»** salen todas de `ART` o del trazado, salvo la de H10.
- **Nada privado:** se buscó con `grep` en la definición, el SVG, el LEEME y los generadores.
- **El rótulo** es exacto.
- **D6 se verificó.** <https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-lifetimes>, consultada el 2026-12-08, dice: «a *scoped* lifetime indicates that services are created once per client request (connection)», «AddDbContext […] registers `DbContext` types with a scoped lifetime by default» y «A service with a *transient* lifetime is created each time it's requested». La URL de `MS-DIN` hoy lleva a `/overview`, que ya no trae los ciclos de vida: hay que citar ésta.

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Corrección |
| --- | --- | --- | --- | --- |
| H1 | P2 | 17 de las 41 cajas centrales se titulan sólo con el id. En el molde, la caja nombra el artefacto («Product Backlog»). El novato lee «EJ-N2.11» y no sabe qué es | `art.t` de los pasos 3, 11, 16, 18 a 22, 24, 25, 27, 31, 32, 35, 37, 38 y 41 | Sumar un nombre corto en castellano, que sale del trazado §3 o de `ART` (paso 22: «EJ-N2.11 fecha, autor y baja»). No es el nombre de la carpeta, así que D3 no se toca |
| H2 | P2 | V2 dice «se realimenta». Pero `ART:L471` dice que el ciclo U-N2.5 ↔ U-N3.6 «Se corta en tres pasos»: es un ciclo de dependencias que se cortó, no una realimentación. La vuelta 32 → 22 es donde se completa la prueba de autor | `ART:L471`, `L717`; `recortes/rev-pasos21-33-V2.png` | Que V2 diga «vuelve» («la prueba de autor de U-N2.5 se completa acá»). **D5, V1: se acepta.** Es el lazo real de modelo → migración (T-N2.3.1, `ART:L733`) y queda como el único «se realimenta» |
| H3 | P2 | En 23.512 px, el novato pierde el hilo. Los estratos no dicen qué pasos caen en cada capa, y el hilo de nueve preguntas del concepto (§6) desapareció | Trazado §6, tabla y boceto («Panel ← 8», «Infra ← 6», «← 3, 4»); `recortes/rev-cabecera-estratos.png` | En cada estrato, el rango de pasos («Infrastructure · pasos 14 a 24»). En la espina, las nueve preguntas de §6 como mojones chicos («3 de 9 · ¿Qué es verdad del tramo…?») en el paso de su artefacto. No es texto nuevo |
| H4 | P2 | El control 11 da verde aunque `LG01_PRIVADOS` esté vacía: «privados por variable: 0 términos». Una lámina que nombre un producto privado pasaría. El LEEME muestra la variable como «…» | `verificar_lg01.py:L213`; corrida sin la variable: rc 0 | Rojo si la variable está vacía, o leer los términos de un archivo fuera del repo. En el LEEME, de dónde salen |
| H5 | P3 | El PNG de impresión mide 3.600 × 35.268 px y pasa el límite de alto de `magick` (32.000): «Image height exceeds user limit». No se puede recortar con la regla 5, y nadie lo miró | `magick identify LG-01.png`; `magick -list resource` | Exportar la impresión en tres PNG, una por parte y al mismo ancho, o declararlo en el LEEME como límite conocido |
| H6 | P3 | Las capas dicen «Panel ·», «WebAPI ·» y «Domain ·»: el «·» queda colgado, porque el rótulo baja a otro renglón. Es el H4 de la 1.1, que sigue sin corregirse | `estratos` en la definición; trazado §6, textos 12 a 16 | Nombre y rótulo en un renglón, tal cual el trazado («Domain · lo que es verdad del tramo»), o sacar el «·» |
| H7 | P3 | Falta una remisión del trazado §4: «Guía 5: T-N8.2.1 (la constitución, cuando la metodología dice «con C»)» | Trazado L330; las 23 etiquetas de la definición | Sumar «→ guía 5, T-N8.2.1» en el paso 26, junto a U-N8.1 |
| H8 | P3 | Hay jerga interna sin explicar. «AC» en el paso 41 («existentes · y AC»). «Ficha de hueco» y «A CONSTRUIR en I5» en el cierre de la parte 3. Siglas sin expandir: ABM, BEM, CLI, LTS, MVVM y SDD | `bandas/2/pasos/16/art/ej`; `bandas/2/cierre`; `recortes/rev-paso41-pie.png` | «AC» → «A CONSTRUIR». Decir qué es I5 o sacarlo. Sumar las seis siglas al pie |
| H9 | P3 | La leyenda no explica «vuelve» (V3), los recuadros de «qué no es» ni las ramas | Pie, leyenda | Dos renglones más en la leyenda |
| H10 | P3 | En el paso 40, «será accesible» va entre comillas como si fuera una cita. No está en `ART` (`L885` cita sólo «indistinguible de no haber escrito nada») | `bandas/2/pasos/15/mb/malo` | Sacar las comillas o marcarlo ILUSTRATIVO |

## ¿Un novato que la recorre de arriba abajo entiende de qué se trata la guía entera?

**Sí, en lo grueso.** Arriba tiene el arco, la pregunta y el stack. Después, tres partes con sus cuentas, y cada paso con su pregunta, sus temas, un ejemplo vial y lo que no es. Lo que le cuesta:
- en 17 cajas, no sabe qué artefacto deja el paso (H1);
- a lo largo de 41 pasos, pierde en qué capa está y qué pregunta grande responde (H3).

Con H1 y H3 aplicados, la pizarra cumple el pedido. Lo demás es de pulido.
