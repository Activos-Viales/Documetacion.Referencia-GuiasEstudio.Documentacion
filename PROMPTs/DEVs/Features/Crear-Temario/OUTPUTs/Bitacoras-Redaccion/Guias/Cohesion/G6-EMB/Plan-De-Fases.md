# G6-EMB · Plan de las fases 1571 a 1574

Sáb 2026-12-12; sale de `Diseno.md`, versión 2. `BR/` es la carpeta `Bitacoras-Redaccion/Guias/` (su ruta absoluta está en el pedido de abajo) y `RG/`, el repositorio de las guías. Estimados en miles de tokens: cargadas en 320, 260, 120 y 80 (780); se proponen **350, 300, 140 y 90 (880)**. Todo contenedor va con turno, en i9dev y con etiqueta fija. Sin claves.

## 1571 · Los temas y el ejemplo: 350
- **Hace:** primero, la prueba aislada del conector (`Diseno.md` §4); después, EJ-N12.27 con sus pruebas y su `SALIDA.md`; en paralelo, los dos temas y sus filas del temario.
- **Lee:** `Diseno.md` §2 a §4, `Fuentes.md`, `BR/06-Capa-IA/`, EJ-N12.25 y la guía de la capa de IA de Lab-Documentos en `9572a63` (el clon local está atrasado).
- **Escribe:** `BR/06-Capa-IA/U-N12.4.md`; en `RG/`, `00-Temario/README.md`, `Directory.Packages.props` y `Ejemplos/06-Capa-IA/EJ-N12.27-Almacen-Y-Busqueda-Hibrida/`.
- **Agentes (7):** probador del conector, constructor de la búsqueda en memoria, constructor del adaptador, corredor con `SALIDA.md`, dos redactores y un revisor de anclaje.
- **Motivo:** 320 más 30 por lo que sumó la refutación (dos fusiones, la evidencia, una colección por modelo). Frente a los 585 de una parte, pesa el conector, que nadie corrió.
- **Cómputo:** `mcr.microsoft.com/dotnet/sdk:10.0.403` (2 CPU, 4 GB), `pgvector/pgvector:0.8.7-pg18-bookworm` y `ollama/ollama:0.40.11` con `qwen3-embedding:0.6b` (639 MB); sólo CPU. Corre contra el modelo de embeddings una vez; sin chat. Red: NuGet, dos imágenes y un modelo.
- **Depende de:** la 1570 y la publicación (1165).

## 1572 · El póster: 300
- **Hace:** la mesa de la pieza `Knowledge-Laminas-Poster-Con-Metafora` ante el pedido de abajo. Salen LG-06E (A2), la LG-06 en 2.3 y la proyección.
- **Lee:** la pieza y `Tool-Prompt-Pedir-Lamina-O-Poster`, `Diseno.md` §5 y §6, los dos temas y `OUTPUTs/Laminas/LG-06-Capa-IA/`.
- **Escribe:** `BR/Cohesion/G6-EMB/Poster/` y la versión 2.3 en `OUTPUTs/Laminas/LG-06-Capa-IA/`. No escribe en `RG/`: instala la 1573.
- **Agentes (8):** presidencia, tres diseñadores a ciegas, jurado, compositor, revisor y quien aplica.
- **Motivo:** la referencia (lámina con presentación) es 300; la mesa es para el póster y las otras dos salidas derivan de él.
- **Cómputo:** Python e Inkscape, ya instalados; CPU liviana; sin modelo.
- **Depende de:** la 1571 (los nombres ya escritos) y la 1503.

## 1573 · La cohesión y el armado: 140
- **Hace:** `Diseno.md` §7; arma `Capa-IA.md`; instala la LG-06 2.3 y LG-06E; corre V1 a V9.
- **Lee:** `Diseno.md` §7 y §8, y lo de la 1571 y la 1572.
- **Escribe:** en `BR/`, la apertura de U-N12.4, las partes 2 y 7 de T-N12.4.3, `00-Como-Leer.md` y `Visibilidad-Fuentes.md`; en `RG/`, la guía armada, el glosario, las preguntas de consulta, `Ejemplos/README.md`, las láminas y `CHANGELOG.md`.
- **Agentes (4):** aplicador, armador, registrador y verificador.
- **Motivo:** 120 más 20 por el registro de fuentes, la ficha y la evaluación de la unidad.
- **Cómputo:** Python; sin modelo.
- **Depende de:** la 1571 y la 1572.

## 1574 · La revisión independiente: 90
- **Hace:** dos revisores que no escribieron: uno, el texto y la cohesión contra las fuentes; el otro, el ejemplo (corre las pruebas sin modelo) y el póster contra el inventario.
- **Lee:** lo anterior. **Escribe:** `BR/Cohesion/G6-EMB/Revision.md`.
- **Motivo:** de 35 a 45 por revisor. No incluye aplicar: un P0 o P1 se carga aparte.
- **Cómputo:** `mcr.microsoft.com/dotnet/sdk:10.0.403`; sin modelo.
- **Depende de:** la 1573.

## El pedido del póster, para pegar

```text
tema: Embeddings y búsqueda vectorial en .NET. El panorama de la guía 6 (Capa de IA), unidad U-N12.4 «¿Qué sabe el modelo? La escalera de conocimiento», temas T-N12.4.3 a T-N12.4.5. Id: LG-06E.
quien_lee: un desarrollador .NET que ya conectó su aplicación a un modelo de chat y nunca armó una recuperación. Conoce de memoria una API con su base de datos. Lo mira de pie o proyectado, sin la guía abierta.
inventario: /vm_ext/workspaces/workspace-dev/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/G6-EMB/Diseno.md, §6 (6.1 a 6.9, con nombres literales y cuentas), cotejado con los dos temas ya escritos.
formato: tres salidas. (1) Póster A2 apaisado, 7016 × 4961 px a 300 ppp, con PNG de pantalla de 2400 px. (2) La lámina de la guía 6, LG-06, en su versión 2.3: sólo crece su paso 5, sin mover lo aprobado (§5 del mismo Diseno.md). (3) Proyección de 1920 × 1080, cuerpo de 40 px o más, una idea por hoja, 6 hojas como máximo.
referencias: de contenido, no de dibujo: la figura 8.1 (ingesta y consulta) de Dot-Net-Integration-AI-Layer-Guide 1.3.0, del repositorio público Lab-Documentos; y la LG-06 vigente.
restricciones: publicación pública; nada privado; los proveedores con clave, SIN VERIFICAR; datos ILUSTRATIVOS; ninguna cifra de calidad; la cita de Anthropic, literal, con URL y fecha; dibujo por código, sin imágenes externas.
criterios_extra: «Los dos caminos». Mide si indexar y preguntar se ven como dos caminos que se juntan en el almacén, con el mismo modelo de embeddings en los dos. Un 5: quien mira señala dónde se encuentran el vector de la pregunta y el del fragmento. Un 2: una sola fila de flechas. Lo pasa un concepto malo que esconde la lista por términos: se lee junto con la cobertura del inventario.
destino: /vm_ext/workspaces/workspace-dev/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/G6-EMB/Poster/
aceptacion: están 6.1 a 6.9 con sus cuentas; los nombres de 6.5 y la fórmula de 6.6, literales; pasan los verificadores (el de la LG-06, con 35 temas); nada privado; y los criterios de la pieza, §6.
```
