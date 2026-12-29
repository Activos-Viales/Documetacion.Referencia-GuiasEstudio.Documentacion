# U-N4.4 · Costura con EJ-N4.20 · Escritura (fase 1215, pieza 6)

2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1215, pieza 6; carta 026 §3). Edit sólo en los bloques de la marca; no pisa `U-N4.4.escritura.md` (1146).

**Medida (`wc -m`, de `<a id="t-n4-4-6">` al final):** T-N4.4.6, 10.275 antes → 15.756 después (+5.481). Antes quedaba bajo el rango de 11.000 a 26.000 (carta 026 §3.13); ahora entra. El resto del capítulo, sin cambios (`diff`: L1783, L1805, L1819, L1845, L1869 y Fuentes).

**Lo que se reemplazó (las cuatro marcas, todas en T-N4.4.6):**
- Cabecera: EJ-N4.20 «ver la apertura de U-N4.3», como pide PL §5.1 para el mismo ejemplo en dos secciones.
- Parte 2, L1805: no era una de las cuatro, pero decía «se construye en EJ-N4.20; hasta entonces…». Ahora: el orden de la fila, mostrado; los huecos inertes y la primaria arriba y abajo, criterio SIN VERIFICAR (una sola vez, regla 8), con el motivo medido (todas las filas con sus cuatro acciones; «Guardar cambios» sólo en el pie, `AbmDeTramos.razor:L242`).
- Parte 3, E1: sin la marca.
- Parte 4: el bloque EJ-N4.20 con la fila (L97-L112), la prueba del orden (fragmento) y su salida (paso 4), la orden para correrla (literal de `SALIDA.md`, regla 11), la fila oculta en el HTML (paso 10), la guarda (paso 4), la baja rechazada por bacheos (paso 8) y «Dando de alta…» (paso 4).
- Puntos clave: sin la marca; los huecos inertes, «criterio de esta guía».
- Fuentes: suma `SALIDA.md` de EJ-N4.20, revisión `73a6603`.

**Decisiones técnicas (se avisan):**
1. La prueba va como fragmento y no el archivo entero (257 líneas, regla 1): el componente ya va entero en T-N4.3.2 y el resto del archivo es de U-N4.3.
2. La baja rechazada se usa para explicar por qué EJ-N4.20 no deja el hueco inerte: `TramoResponse` no publica si el tramo tiene bacheos, y la regla vive en el centro (T-N4.3.3). Que la API tendría que publicar el dato va como criterio de esta guía.
3. «editar» y «⋮» deshabilitados en curso: están en el código (L101, L106), sin prueba que lo mida: SIN VERIFICAR.
4. Revisión `73a6603`: el ejecutor la midió (`git rev-parse HEAD`; `git log -- <carpeta>` da el mismo commit).

**Lo que PL no resolvió:** cómo citar un tramo de una prueba cuando el archivo entero es de otro capítulo (decisión 1).

**V-NOV:** marcó «hueco inerte» (lo explica la parte 2) y `data-accion` y el formato `a:ver` (se explican antes de la salida). bUnit ya remite a T-N5.5.2 en la misma parte.

**Para la presidencia y la costura (1234), fuera del bloque, sin tocar:**
- El despacho nombra marcas en T-N4.4.3 y .4.4: no las hay; las cuatro están en T-N4.4.6 (también lo dice el ejecutor). Errata del despacho.
- Parte 5, L1850 («el hueco de la baja» en un tramo con bacheos): sin pista. Propuesta: «*Pista:* la parte 2, el segundo bloque, y la baja rechazada de EJ-N4.20 en la parte 4.»
- La apertura de U-N4.3 dice «revisión pendiente del commit»; la carpeta ya está en `73a6603`.
- L1791 sigue siendo verdad; no se tocó.
