# 1573 · Cohesión de la guía 6 (etiqueta: cohesion)

Mar 15/12/2026, 15:00-15:40. Repo: `construccion/2.2`, `eee92fb`, status vacío. Respaldos: `g6emb-respaldo/cohesion/`. Rutas: G6 = `Guias/06-Capa-IA/`.

## Anclaje
- P0: ninguno. P1: ya aplicado por la presidencia (`eee92fb`).
- P2-1, G6/U-N12.4.md:L558: la cita abre en «si el corpus…» y dice que es la de (e) (AIL L3047, leída en `9572a63`).
- P2-2, L620 y L898: el digest y la versión, en «Qué se corrió»; la corrida, en 3b.
- P2-3, `ARTIFACTs/Tematrio…`:L1246: el puesto desde 1, de Cormack (DOI) y `FusionRrf.cs` L28 (`var puesto = i + 1;`).
- P2-4, L630 y L856: se declara que la orden de `SALIDA.md` L31-L33 no corrió tal cual (copia a `/tmp/repo`, L12).

## Dentro de la guía 6
- U-N12.4.md:L14 «Qué deja» (cuatro ejemplos y la ficha en la evaluación, D50.4); L18 «Temas» con T-N12.4.4 y T-N12.4.5; L358, salto a T-N12.4.4.
- Parte 7 de T-N12.4.3, L496, L498 y L500: tres filas ampliadas; Consulta cubre además lo que promete L966 (constante, puesto, evidencia). L512: línea nueva de la lista.
- U-N12.7.md:L886: ADR-05 → T-N12.4.4.
- 00-Como-Leer.md §0.1, L36-L42: la LG-06E (existe el SVG), con rutas `LG-06E-pantalla.png`, `.png`, `.svg`, `.def.json`. §0.3: AIL 1.3.0 en `9572a63` (L125) y la línea de embeddings (L123).
- 00-Frontmatter.md:L19 y L26: traces con T-N12.4.4, T-N12.4.5 y EJ-N12.27; 35 temas (44 ids contra ART, sin faltas ni sobras). No hay cuentas escritas.
- Trazado.md:L138: sólo la cobertura (35 temas, 28 ejemplos, 9 AC).

## Glosario y preguntas
- Piezas/Anexos/Glosario.md: nueve entradas (almacén vectorial, búsqueda híbrida, búsqueda por términos, conector, fragmento, RRF, modelo de embeddings, RAG, similitud coseno), con su definición sacada de U-N12.4.
- Preguntas-De-Consulta.md: CON-9 y CON-10 (L81-L84, L121-L131); el título de §5 y el índice pasan a «CON-4 a CON-10».

## Pruebas
- `armar.py --seco`: 0 remisiones sin destino; el `armado.json` original se restauró.
- V2 y V3 VERDE sobre una copia. V1, ROJO sólo por las marcas `<!-- etapa 6 -->`, que el armado quita (590), y por un ancla anterior a esta fase (Preguntas L140).
- `verificar_lg06.py`: todo verde salvo el 11, que no corrió (LG06_PRIVADOS vacía).

## Rechazado y pendiente
- No se cambiaron `Ejemplos/README.md` ni `Directory.Packages.props` (están en el repo: los escribe el armado).
- **La LG-06E no la instala el armado:** `laminas_rg.py` L40 no tiene su fila y el póster no está en `OUTPUTs/Laminas/`. Si no se agrega, la cita de §0.1 queda rota.
- `Plan-De-Desarrollo.md` L477 dice «CON-4 a CON-8»: no lo toqué.

## Informe parcial
Hecho todo lo pedido. Lo pendiente es de la presidencia: instalar la LG-06E y correr V6, V9 y el control 11 después del armado.
