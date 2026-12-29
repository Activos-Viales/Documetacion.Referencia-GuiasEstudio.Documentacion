# LG-06E · Concepto 3 «Dos servicios, una trocha» (ángulo 3)

2026-12-15 13:26 · concepto-3 · propuesta. Fuentes: Carta §1-§2, U-N12.4 (L320-L976), LG-06 vigente.

## 1. Metáfora

**Un ramal ferroviario con dos servicios.** El **tren de carga** («Ingesta · al arrancar o por lote», fig. 8.1) deja los vectores en la playa; el **de pasajeros** («Consulta · por pedido») pasa en cada pregunta. Se cruzan en un **andén de enlace** sobre **la misma trocha**. El ramal nace del último peldaño de la escalera de la LG-06 y, juntado, sigue bajando como ella. (Llevé el descenso al ferrocarril: el encuentro es un lugar.)

- **Quién lee:** dev .NET con datos de caminos (fisura, calzada); «al arrancar» y «por pedido» son su ciclo: el horario de la línea.
- **Ley física (recurso 4): trocha = dimensión que fija el modelo.** Sólo comparte andén la misma trocha: «el mismo modelo indexa y consulta» (L482); cambiar de modelo «obliga a reindexar» (L544) = tender otra vía; la dimensión se comprueba al arrancar = control de trocha.
- **La usina** de embeddings cuelga entre los dos servicios y electrifica las dos vías del vector. Caída, la vía de coseno se apaga y la de términos, sin catenaria, sigue: «Sin modelo de embeddings, sólo términos.» (L945).
- **Estructura:** 17 tipos, 17 figuras; cada relación se cita: permiso antes de las dos vías (L767), evidencia antes del empalme (L749), encuentro (fig. 8.1).
- **Avisos (recurso 19):** «la carga corre al arrancar o por lote; los pasajeros, en cada pedido»; «el andén puede ser la memoria: no hace falta una base» (Δ5).

## 2. Composición (7016 × 4961, margen 90; medidas a confirmar)

Z0 título (y 90-470), con «¿Qué sabe el modelo? La escalera de conocimiento» y T-N12.4.3-5. Z1 izquierda (x 90-1510): la escalera de la LG-06 en diagonal, «Estoy acá» en «RAG con citas (fragmentos)». Z2 centro (x 1560-5300): las dos líneas, usina, andén, escalera de salida. Z3 derecha (x 5360-6926): fichas. Z4 pie (y 4300-4871): leyenda.

**Jerarquía:** 1) un ojal: la escalera se abre en dos líneas y se junta en un andén; 2) el andén, con los dos vectores enfrentados y «la misma trocha 1024»; 3) las vías de términos y coseno fundidas en el empalme. **30 s:** «dos caminos, al arrancar y en cada pedido, que se encuentran donde viven los vectores con el mismo modelo; y dos listas que se funden por puesto».

## 3. Correspondencias

| Tipo | Figura |
| --- | --- |
| modelo | usina (rectángulo con rayo) |
| cita | placa esmaltada con URL y fecha |
| camino | línea: carga en doble riel, pasajeros en trazo lleno |
| paso | estación: círculo + cartel verde con la pregunta |
| lugar | vía de la playa |
| encuentro | andén: anillo fino sobre las dos líneas |
| criterio | lámpara de la señal de la aguja |
| nombre .NET | chapa gris monoespaciada (recurso 20) |
| fórmula | tablero del empalme |
| garantía | candado sólido G1-G7 |
| lo de después | tramo fino «después: no está en el ejemplo» |
| medición | planilla del inspector, a trazos, por el borde (recurso 11) |
| carril aparte | línea gris sin enlace |
| lo que corre | sello «corre» |
| SIN VERIFICAR | franjas de obra |
| ejemplo | boleto en la vía que lo encuentra |
| «qué no es» | placa gris tachada |

**Previstos** (parada < estación < enlace; vía < haz): lista más = 3.ª vía del haz (R-VIA); lugar nuevo = 5.ª vía (R-ANDEN); otro proveedor = 3.ª acometida; reordenador = estación en obra tras el empalme (R-COL); a medias = franjas. Mínimas: estación = círculo + nombre; vía 700 × 140.

## 4. Inventario

| § | Ubicación |
| --- | --- |
| 6.1 | Usina embeddings «da los vectores»: acometidas Ollama `qwen3-embedding:0.6b` (corre) y «Voyage AI» con franjas (SIN VERIFICAR); placa: «Anthropic does not offer its own embedding model.» + «One embeddings provider with a wide variety of models and capabilities is Voyage AI by MongoDB.», URL, «consultada el 2026-12-14», verbo «nombra». Usina de chat «redacta», al pie. «un modelo por función»; tachada: pedirle los vectores al de chat |
| 6.2 | Carga (4): fuente → fragmentos con id, por título con tope → vector de cada fragmento → almacén (= andén). Pasajeros (6): pregunta → permiso antes → lista por términos y lista por coseno (haz; coseno vectoriza la pregunta en la usina, Δ8) → evidencia → fusión por puesto → los k primeros con su fuente |
| 6.3 | Playa de 4 vías: «memoria, a mano» (`BuscadorEnMemoria`, la del ejemplo); `InMemory` «sólo para prototipos», otro patrón; «la base que la aplicación ya tiene, con su conector»; «un motor dedicado» (Δ4). «Dónde deja de alcanzar»: franjas |
| 6.4 | Lámparas de la aguja: Origen · Tamaño · Instancias · Híbrida · Permisos; Origen encendida → memoria (L701) |
| 6.5 | 14 chapas: 1 y 13 en la usina; 2-4 sobre las vías 2-4, nunca sobre la 1; 5-7 en la ficha «el registro» del andén (7 según Δ1); 8 en coseno, «permiso en el `Filter`»; 9 a trazos en el empalme, «sólo si el conector la trae» (Δ2); 10-11 en vías 2 y 3; 12 en el embarque, «no conoce el almacén»; 14 en la palanca, `memoria` · `pgvector` |
| 6.6 | Tablero: «1/(60 + puesto), con el puesto desde 1», «60 = la constante de RRF» (Δ6); tachada «No es promediar puntajes.» |
| 6.7 | Candados: G1 usina, G2 playa, G3 trocha, G4 permiso, G5 evidencia, G6 términos, G7 validación con «No sé» de desvío previsto; ficha Z3 con los 7 literales |
| 6.8 | 1 tramo fino: contexto «`[Fuente: <id>]`» → chat; 2 planilla: «tasa de acierto en k», «rango recíproco medio», contra el azar y palabras compartidas, sin cifras; 3 línea gris en «dato consultado»: «El dato exacto se consulta»; 4 sellos y franjas |
| 6.9 | Boletos ILUSTRATIVOS: «¿Qué dice el manual sobre la fisura FL-3?» en términos; «grietas a lo largo de la calzada» en coseno |

**Carteles (literales):** vector L334, usina L530, andén L538, aguja L546, haz L733, permiso L767, evidencia L749, empalme L739, términos L755, k primeros L340, validación L346, planilla L352. «Fuente» y «fragmentos con id» no tienen pregunta: no se inventa. **Afuera:** cifras de calidad, lo «fuera del inventario» (salvo `BuscadorEnMemoria`, en 6.3.1), `english`.

## 5. Lenguaje gráfico

Fondo `#FAF8F3`, tinta `#1F2328`; carga `#8A5A00`, pasajeros y usina de embeddings `#1D3F6E`, chat `#6A3D9A` rayada, cartel y candado `#2D6A4F`, franjas `#E3A33B`, chapas `#ECECEC` en DejaVu Mono. Segundo canal en todo par; gris medido en el PNG. **Letra:** 11 pt × 300 / 72 = 45,8 → 46 px; T0 180 · T1 120 · T2 84 · T3 64 · T4 54 · T5 46. **Convención del oficio:** «All line segments were put to the angles of 45 or 90 degrees», «There is not a single place on London’s giant map where a station name intersects a line», «the black rings of the transfer stations are noticeably thinner than the lines» (Birman, https://www.smashingmagazine.com/2017/07/transportation-map-design/, abierta el 2026-12-15). 

## 6. Boceto

```text
 LG-06E · Embeddings y búsqueda vectorial en .NET        │ Z3
 [dato consultado]─gris─ El dato exacto se consulta     │ G1..G7
   [contexto fijo]                                       │ planilla ┆
     [prefijo estable]                                   │ corre / ▨
       [RAG con citas] ◄ Estoy acá                       │ [R-COL]
        ╱                ╲
 CARGA ═ al arrancar   PASAJEROS ━ por pedido
 ◉ fuente              ◉ pregunta   (boletos)
 ◉ fragmentos con id   ◉ permiso antes [G4]
 ◉ vector ◄─[USINA · el mismo modelo]─► ┄┄ términos / ━━ coseno
 ┌── ANDÉN · la misma trocha 1024 [G3] ── aguja ●○○○○ ───┐
 │ memoria, a mano │ InMemory │ base │ motor │ [R-ANDEN]  │
 │   vector del fragmento ►◄ vector de la pregunta        │
 └─────────────────────────────────────────────────────────┘
          ◉ evidencia [G5]   [R-VIA]
             ◉ fusión por puesto · 1/(60 + puesto)
                ◉ los k primeros con su fuente ┄► planilla
                  ┊ después: contexto → [USINA chat] → cita / «No sé» → U-N12.5
 leyenda · 14 nombres de .NET · ILUSTRATIVO · fecha
```

## 7. Riesgos

Preguntas de 60-130 caracteres: 3-4 renglones a 54 px; si no entran, T5 condensada, nunca bajo 46. El andén es lo más denso. Términos y coseno se separan por patrón. En la pantalla de 2400, 46 px son ~16: con zoom.

## 8. Reserva

R-VIA (entre permiso y empalme), R-ANDEN (a la derecha de la playa), R-COL (pie de Z3, reubicable), un renglón en la leyenda; el % lo mide el compositor.

## 9. Proyección (6 hojas, cuerpo 44, mínimo 40)

1 «Estoy acá» en la escalera. 2 Dos usinas y la cita. 3 Dos servicios, un andén, la misma trocha. 4 La playa y la aguja: Origen → memoria. 5 Dos vías, un empalme: boletos y 1/(60 + puesto). 6 Candados y planilla, «No sé», → U-N12.5.

## 10. LG-06 2.3

Sin cambios (Diseño §5); remisión «→ LG-06E».

## 11. Recursos

1 (§1) · 2 (§3) · 3 andén (§2) · 4 trocha (§1) · 5 dos servicios (§2) · 6 acometidas (6.1) · 7 líneas (§6) · 8 estaciones (6.2) · 9 carteles (§4) · 11 planilla (6.8) · 14 escalera (Z1) · 15 tachadas (6.1, 6.6) · 16 franjas · 17 (§4) · 19 avisos (§1) · 20 chapas (6.5) · 21 fichas (Z3) · 22 (§4) · 23 (§5) · 24 (Z1)
