# G6-EMB · Revisión del texto y la cohesión (etiqueta: rev-texto)

Mar 15/12/2026, 21:00-21:40. No escribí ni corregí nada. Capítulo final: `06-Capa-IA/U-N12.4.md` (981 líneas); `RG` en `construccion/2.2`, `47cf7ac`, status vacío. `AIL` leída con `git show 9572a63:…`, sin cambiar de rama.

## Veredicto: CONFORME CON OBSERVACIONES
P0: 0 · P1: 2 · P2: 9. Las fuentes dicen lo que los temas citan; los dos P1 son de garantía frente a conducta, y se arreglan con redacción.

## Qué se abrió
- **`AIL` en `9572a63`: 50 comprobaciones** de las siete partes de los dos temas: 31 frases entre « », literales en la línea citada (la guía omite las marcas [REF-n]), y 19 datos (1024, 0,259, los 6 pares, el digest, L1700-L1708, L1759, L1786, L1795). Las secciones (§0.4 a §14.6) y el ancla `c8-8` (L1752) coinciden. Todas van.
- **Anthropic, bajada hoy, letra por letra:** las dos frases de L535 y L762, y «you should assess a variety of embeddings vendors to find the best fit for your specific use case». En `Capa-IA.md` y en las dos definiciones de lámina, «recomienda» junto a Voyage AI: 0. Voyage AI, siempre SIN VERIFICAR (pide clave); su página presenta Python y TypeScript.
- **RRF:** Cormack (PDF): «where k = 60 was fixed…» y «a permutation on 1..|D|». Qdrant: «set to 2 by default» y «zero-based rank positions»; su fórmula con peso 1 da 1/(k + r), así que 3/2 va. `PostgresSqlBuilder.cs` L681 y L691 (`RrfConstant = 60`), idéntico en `7e5a53ff76` y en el commit del nuspec de 1.0.2 (mismo md5). Cuentas rehechas: 1/61, 1/63 + 1/62, 62/61, 0.032266 y 0.032796, H12/12 = 0,259, y las tres p (0,125, 0,289 y 0,453). «No es promediar puntajes» está en L750, en el temario, en la LG-06 y en el póster.
- **Versiones:** nuget (10.8.2 del 2026-08-07; los dos nuspec piden 10.8.2; 1.0.1 y 1.0.2 existen), Microsoft Learn (las dos citas y sus fechas), bge-m3 (1024). El digest de la imagen, PostgreSQL 18.7, Ollama 0.40.11 y `ac6da0dfba84` salen de `SALIDA.md` L7-L11 y L234.
- **El ejemplo:** las anclas de código (`RegistroDeFragmento.cs` L14-L35 y L55-L61, `RaizDeBusqueda.cs` L65-L66, `FusionRrf.cs` L10-L40 y L28, `ListaPorTerminos.cs` L7-L17, `BuscadorEnAlmacen.cs` L160-L162) y unas 25 cifras contra `SALIDA.md` (tabla de L266-L271, L276-L281, L284-L285, L291, L213-L214). Ningún número de calidad fuera de la corrida; «una sola corrida» está dicho en L756, L900 y L913.

## P1
- **P1-1 · «Vacío cuando nada contesta» es conducta, no garantía.** `U-N12.4.md` L728 lo pone entre lo que «el código garantiza»; L754 responde «vacío» a «cuando nada del corpus contesta», y L923 lo pregunta igual. La garantía es otra: sin evidencia, vacío. En la única corrida con modelo, las no respondibles dieron «0 de 6 vacíos correctos» (L911; `SALIDA.md` L296). Dirección: en L728 y L754, «vacío cuando ningún fragmento tiene evidencia»; y en L756, que si una no respondible queda sin evidencia se mide (T-N12.6.1), con el 0 de 6.
- **P1-2 · La salida pegada contradice el caso que la sección usa.** L784 dice que «¿Qué dice el manual sobre la fisura FL-3?» «la gana la lista por términos». En L880-L883 (`SALIDA.md` L66-L69), para esa pregunta: términos FL-1 y FL-3 empatados en 5.45, coseno FL-3 primero, fusión FL-1 primero; «relevantes FL-3: puesto en términos 2, coseno 1, fusión 2». Nadie lo comenta. Dirección: un «qué mirar» debajo del recorte (L887) que explique el doble empate (1/61 + 1/62 en los dos; lo decide el id, como dice L846) o cambiar la pregunta del recorte; y bajar el «la gana» de L784.

## P2
1. **Glosario** (`RG/Anexos/Glosario.md` L228): «*No es:* sumar las puntuaciones»; el capítulo dice «promediar puntajes» (L750). Y fija «(60)» en la definición, cuando L750 enseña que la constante se declara por motor.
2. **Forma:** «**Cómo se mide.**» (L776) es un bloque de la parte 2 que no abre con pregunta (§0.4; T-N12.4.3 lo hace en L352).
3. **Lista de T-N12.4.3** (L512): «Sin modelo de embeddings la búsqueda sigue por términos» no vale para EJ-N12.6 ni EJ-N12.7, y no remite a T-N12.4.5.
4. **Dos numeraciones de `AIL`:** L527 dice «los temas anteriores» citan `19fa5b9`; también los posteriores (U-N12.5 a U-N12.8). En esa revisión §8.8 es «Aplicación por escenario»: el «§8.11» de L514 y el de L558 son secciones distintas. Dirección: «los demás temas», y la marca «de la 1.3.0» como en el temario. En `ARTIFACTs/Tematrio…` L1245-L1246, «§8.3, L1694-L1711» y «L1713» son de la 1.3.0 y no lo dicen.
5. **L620:** «la 10.11.0 está publicada desde el 2026-10-14» es cierto, pero ese día ya estaban la 10.11.1 (2026-11-20) y la 11.1.0 (2026-12-08). Decirlo o sacar la frase.
6. **Orden incompleta:** L645 («… --network <red del compose>») no se puede copiar; la completa está en el README del ejemplo, L52-L53. Y `SALIDA.md` L10 dice «sin puerto publicado», contra `almacen/compose.yaml` L20-L21 y README L16.
7. **`00-Como-Leer.md` L123:** «sin él, EJ-N12.27 busca sólo por términos». Bajo «todo corre sin modelo», el camino sin modelo es `--guion`, con las dos listas; sólo términos es sin modelo y sin guion (README L26 y L34).
8. **Largo:** en `RG`, T-N12.4.4 mide 28.746 y T-N12.4.5, 32.892 (vecinos: 14.376 a 19.026). V7 VERDE (RG/BR = 1,0065); son alarma, no tope (D20).
9. **CHANGELOG:** no agrega nada que no se hizo; no nombra los tres paquetes de `Directory.Packages.props` ni que la LG-06 pasa a 2.3.

## Conforme
- **Coherencia:** el dato exacto (L740 y CON-10, bifurcada: T-N12.4.1 o T-N12.4.5), `Validar` con los ids fusionados (L791), el puerto `IBuscadorDeFragmentos` (L560), las variables `IA__` (L537, L900) y el cierre de L913 con T-N12.6.1.
- **Forma:** siete partes, ocho preguntas sin el término, «¿Cuándo no aplica?» al final (L675, L929), cabecera y marca como en L159 y L322.
- **Cohesión:** apertura y evaluación (L10, L18), cierre de T-N12.4.3 (L358), las tres filas (L496, L498, L500), ADR-05 (`U-N12.7.md` L886), §0.1 y §0.3, CON-9 y CON-10, y el temario: 98 unidades y 344 temas, contados en los dos archivos.
- **Láminas:** póster, proyección (texto de las seis hojas) y LG-06 2.3 («35 temas · 28 ejemplos»): cita literal, «nombra», 60, puesto desde 1; sin cifras de calidad.
- **Lo público:** V1 VERDE (0) y V2 VERDE (cinco clases en 0), sobre 5116 archivos; mi barrido de las líneas agregadas (3.304) sólo dio `127.0.0.1`, de bucle local.
- **Lo armado:** T-N12.4.4 y T-N12.4.5 enteros (61.613 caracteres sin comentarios) están idénticos en `Capa-IA.md`; además, 9 párrafos de la cohesión, iguales.

## No abierto
Docker Hub, la biblioteca de Ollama y el DOI (ya SIN VERIFICAR en `1573/Fuentes.md`); los PNG de las láminas (leí definiciones y SVG).

## Efecto lateral
Corrí `V7_largo.py` sin `--salida` y reescribió `armado/verificar/salida/V7.json` (sin rastrear; mismo VERDE). V1 y V2 fueron con `--salida` a mi carpeta temporal.

## Informe parcial
Hecho: los seis puntos. Falta: nada del encargo. Cabe en lo que queda.
