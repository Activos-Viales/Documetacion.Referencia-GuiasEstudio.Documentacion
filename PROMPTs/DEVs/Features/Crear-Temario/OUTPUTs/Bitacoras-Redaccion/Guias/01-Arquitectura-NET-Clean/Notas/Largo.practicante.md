# Largo — lector practicante (fase 1235, 9/12)

Leí enteros `U-N1.10.md` (132.901), `U-N2.5.md` (61.932), `U-N4.9.md` (111.613) y `MOD` (11.815). Total de los tres: 306.446. Medido con `wc -m`, `sed -n`, `grep` y un recuento por parte (`#### 1` a `7`). Son 3 de 27 y no son una muestra al azar: no extrapolo.

## 1. Lo que enseña (no tocar)
- Las fallas provocadas y cómo leer el error: U-N1.10 L1552-1584; U-N2.5 L438-447 y L653-661; U-N4.9 L1047-1059 y L1688-1713.
- Un mismo ejemplo que crece (EJ-N1.21, v1 a v3) y las tablas que comparan (U-N1.10 L383-394, L900-905).
- El «Qué no es» de cada definición y los avisos ⚠ (U-N2.5 L290, L449).

## 2. Contra la vara
Las partes 6 y 7 pesan menos que en `MOD` (11,8 % sin «Fuentes» contra 16,5 %). Crecen tres cosas:
- la parte 4: `MOD` 36 %; U-N2.5 46 %; U-N4.9 53 %;
- las aperturas: `MOD` 1.228; aquí 8.061, 6.234 y 7.791;
- las secciones con cinco definiciones (`MOD` tiene tres): T-N1.10.3, T-N2.5.1 (41.774) y T-N4.9.1 (43.486).

## 3. Sobra sin que aprenda menos: ≈ 33.300 (10,9 %)

| Causa (ejemplo) | Medido | Quitable |
| --- | --- | --- |
| Bloque «Fuentes» al cierre de cada sección; `MOD` no lo trae y las URL ya están en línea (U-N1.10 L321, L1316) | 11.118 | ≈ 8.500, con una lista por capítulo (estimado) |
| Habla del proceso: 65 oraciones con SIN VERIFICAR (34 veces), «pendiente de corrida», A CONSTRUIR, «no se midió» (U-N4.9 L23 y L788 dicen lo mismo; U-N2.5 L459-463, L651) | 7.736 (piso) | ≈ 4.600: una vez, en la apertura (estimado, 60 %) |
| Línea «Marca PPS · Escenarios · Ejemplos» (`MOD`: 61 por sección; U-N2.5 L4: 461) | 3.837 | ≈ 2.800 |
| 54 colas «consultada el…» y comentarios HTML | 3.410 | 3.400 |
| Código repetido en el capítulo: `Tramos.cs` de EJ-N1.22 y de la v3 repiten el de la v1 (U-N1.10 L1423 y L1066 contra L152); el anexo repite la parte 4 (L849 = L235) | 5.292 (líneas ≥ 25 repetidas) | 5.292, con «igual que la v1, salvo…» |
| Código que no escribo ni leo: `.csproj`, `_Imports`, `Fuentes.cs`, el CSS del cajón dos veces (U-N4.9 L115, L136, L468, L1554, L1063); preparación de pruebas sin `using` ni ayudantes (U-N2.5 L294-366) | 7.521 | ≈ 6.900 |
| Procedencia de los ejemplos de laboratorio: qué versiona, qué quiso el autor (U-N1.10 L267, L692, L1234, L1251) | 3.560 | ≈ 1.800 (estimado) |

## 4. Quitaría aunque aprenda algo menos: ≈ 21.900 (7,1 %)
- **U-N4.9, archivos enteros.** `panel.css` (10.694, L1306): dejar tokens, cajón y foco, y remitir a `RG/`: −8.700. `NavegacionTests` y `CascaronTests` (10.708, L505 y L884): dejar dos pruebas de cada uno: −7.200. bUnit es de la guía 2 (L15: «aquí alcanza con esa frase»). Pierdo teclear el ejemplo desde el texto: sólo vale si `RG/` está publicado, y roza M4.
- **U-N1.10, parte 3.** Ocho tablas «Aplicación por escenario» casi iguales (8.802; filas «No aplica»: 1.724): una por capítulo y, en cada sección, la fila que cambia: −6.000. Toca el molde.

## 5. Total
≈ 55.000 de 306.446 (18 %): 33.300 sin pérdida y 21.900 con algo de pérdida. El 82 % restante me enseña. El largo no es relleno: es ejemplo entero y secciones que cargan cinco conceptos.

## 6. Lo que falta
- **Respuestas.** De 59 preguntas guía, 46 no tienen respuesta ni pista. Solo, no puedo corregirme.
- **Cómo se corre U-N2.5.** Cero líneas con `docker run`, `dotnet test` o `dotnet ef database`, y pide reproducir los pasos 3, 7 y 8 (L10).
- **Órdenes de la v3 en U-N1.10.** L1032 nombra `dotnet new` en prosa; `MOD` da las órdenes (L61).
- **U-N4.9 enseña a teclear un menú que el texto dice que está mal** (L71, L702) y nunca muestra el panel: sus 22 SIN VERIFICAR son de navegador. Pide una corrida y una captura, no una poda.
- **Base previa.** HTTP y HTML/CSS «se dan por sabidos» (U-N1.10 L17; U-N4.9 L14): falta un párrafo o un enlace.
- **Glosario.** E1-E7, C1-C5, `PC:L178`, `ART` §5.1 aparecen sin explicar (U-N4.9: 8 veces).
- **Secciones partidas.** T-N2.5.1 y T-N4.9.1 no se estudian de una sentada: partirlas ayuda más que acortarlas.

## 7. No medí
- Las citas literales en inglés que repiten la paráfrasis.
- Si malo/bueno, antipatrones, puntos clave, campo/pregunta y lista se repiten entre sí (partes 6 y 7: 36.189).
- Los otros 24 capítulos.

Confianza: media en §3 (causas medidas; la fracción quitable es estimada en tres filas); baja a media en §4, que depende de `RG/` y del molde.
