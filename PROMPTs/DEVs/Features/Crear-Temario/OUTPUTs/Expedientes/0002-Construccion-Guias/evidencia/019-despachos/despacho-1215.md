# Despacho de la fase 1215 (anexo de la carta 019)

- Pieza: 01-Arquitectura-NET-Clean. TR = BR/Guias/01-Arquitectura-NET-Clean/Trazado.md (TR-G1). Esta fase es la ola 3 de la guía 1 (TR §8). Casi todo lo que hace **completa secciones de capítulos ya escritos**, que dejaron la marca «se construye en la ola 3». Sólo U-N4.8 y H-1 son capítulos nuevos.
- **La unidad de trabajo es la pieza, no el capítulo.** Para cada pieza que no es un capítulo:
  - el ejecutor construye y corre el ejemplo;
  - la mesa de escritura reemplaza sólo el bloque marcado en el capítulo dueño, con Edit, sin tocar el resto;
  - la revisión lee ese bloque con su contexto;
  - el aplicador aplica sólo sobre ese bloque.

  Es una excepción a la carta 019 §1, regla 2: el capítulo dueño se edita, pero sólo en el bloque de la marca.
- Plantilla, caso dado, cadena, imágenes, paquetes, sin bitácora en RG/, P-ENM-D.2 y la revisión con G4 como lectura crítica: como en el despacho de la 1146 (019-despachos/despacho-1146.md), que leés entero.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Rigen sobre la carta 019 donde choquen. En esta fase pesan sobre todo la 10 (cada pregunta guía con su pista) y la 11 (cada paso que se manda reproducir, con su orden), y en los bloques que se completan, la 8: la marca «se construye en la ola 3» se reemplaza y no queda en el texto.

## Las piezas (TR §8, ola 3; cotejo con TR §3)

1. **«EJ-N1.20 en U-N3.1».**
   - EJ-N1.20 es el Program.cs del alta, comentado línea por línea (ART L1439), en RG/Ejemplos/01-Clean/EJ-N1.20-Program-Comentado/. Pide el cierre de U-N2.7 y U-N3.1.
   - Parte de una copia del Program.cs de EJ-N3.16, el último paso de la cadena, sin la identidad. Si se toma de la subcadena de identidad, se dice cuál.
   - El bloque marcado está en U-N3.1, «EJ-N1.20 (AC…)», en la parte 4. U-N1.10 lo cita hacia adelante (T-N1.10.x): la mesa verifica que la remisión por id siga siendo verdad.
2. **«EJ-N2.I en U-N2.6».**
   - EJ-N2.I es la integración parcial U-N2.2 a U-N2.6: migrar, sembrar y levantar desde cero en otra máquina (TR §3, cap. 23; ART §7, I5), en RG/Ejemplos/01-Clean/EJ-N2.I-Migrar-Sembrar-Levantar/.
   - La «otra máquina» es un contenedor nuevo con volumen nuevo, con turno.
   - El bloque marcado está en U-N2.6, «EJ-N2.I (AC: se construye en la ola 3)», y en la línea de ejemplos de su cabecera.
3. **«La prueba de autor en U-N2.5 y U-N3.6».**
   - Es la prueba de que un pedido con otro autor en el cuerpo guarda el autor de la identidad (ART §4.3.3, el corte U-N2.5 ↔ U-N3.6).
   - **Primero mirá EJ-N3.15** (RG/Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/, de la 1214): su README dice que el autor de cada alta sale de la sesión y nunca del cuerpo. Si una de sus pruebas ya manda otro autor en el cuerpo y muestra que se guarda el de la sesión, no se escribe código: la pieza cita esa prueba y su tramo de SALIDA.md. Si no está, se suma como prueba nueva en EJ-N3.15, con su corrida. EJ-N2.11 no se toca.
   - Los bloques marcados: U-N2.5 (la línea de estado de L21 y L42, y «Lo que falta: la prueba de autor con identidad», ~L459) y U-N3.6 («Lo que no mide este ejemplo», ~L680).
4. **«U-N4.8»** (cap. 41; opcional; E5 · C2). Es un capítulo entero y corto (TR §3: 8 mil caracteres).
   - T-N4.8.1 y T-N4.8.3 son alias de T-N13.3.1 y T-N13.8.1: sólo remiten a su dueña, por id (K-N13.1).
   - EJ-N4.15 y EJ-N4.16 son E\* y se citan.
   - EJ-N4.17 no se construye y se remite a EJ-N13.12 (TR §9). La errata va al expediente 0002.
5. **«H-1»:** la ficha de hueco (PL 0.4), A CONSTRUIR en I5 (ART §5.1.5), con su lugar al cierre de la parte 3 (TR §2).
6. **«La costura de U-N4.4 con EJ-N4.20».** EJ-N4.20 (el ABM de tramos) ya existe: lo construyó la 1147, con su SALIDA.md. U-N4.4 lo marca A CONSTRUIR en cuatro lugares (~L1783, L1819, L1845 y L1869; T-N4.4.3, .4.4 y .4.6). La mesa reemplaza esas marcas con lo que el ejemplo muestra (la fila con sus acciones, la baja en «⋮», los huecos inertes), con su tramo de salida. Lo que el ejemplo no muestre queda como criterio del material, SIN VERIFICAR (TR §3, ancla pública PLAN:L366).

**Cotejo de marcas (presidencia, 9/12 09:1x):** `grep -n -i "ola 3"` sobre los capítulos de la guía 1 da, además de las de arriba, sólo la de U-N2.4 L83, que nombra el escenario E4 y no es una marca. Ninguna otra fase dejó marcas para la ola 3.

**Orden y cómputo:** las seis piezas corren en paralelo; ninguna depende de otra. EJ-N2.I y la prueba de autor, si hace falta, corren con turno (carta 019 §2.2). Las imágenes son las del despacho de la 1146.
- **Al terminar no queda nada encendido.** Cada ejecutor, antes de su texto final, corre `docker ps --filter name=guias-` y frena lo que haya levantado (`docker stop`, `docker compose down`). Su nota lo dice en una línea. En i9dev hay contenedores `guias-ia-` de la 1219 y servidores ajenos: no son tuyos y no se tocan.
