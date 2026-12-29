# U-N2.6 · EJ-N2.I · Escritura (fase 1215, pieza 2)

2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1215, pieza 2; carta 026 §3). Edit sólo en los dos lugares de la marca; no pisa `U-N2.6.escritura.md` (1145).

**Medida (`wc -m`):** T-N2.6.2, 18.923 antes → 29.389 después (+10.466; el bloque, 10.996). El capítulo, 43.098 → 53.564. `diff`: sólo L284 (cabecera) y L432 (bloque, ahora L432-L566). Queda sobre el rango de 11.000 a 26.000 (regla 13) y bajo 30.000. Motivo: las órdenes de las tres computadoras, literales del `README.md` (regla 11, unos 2.600) y los tramos de salida de la falla, la migración y la restauración (M5). No hay definiciones nuevas.

**Lo reemplazado:**
- Cabecera: «AC, integración parcial, con `SALIDA.md`».
- Parte 4: el bloque con sus seis campos, el alcance real (T-N2.2.1, U-N2.3, U-N2.4 y U-N2.6; sin U-N2.5, la geometría ni las cuentas por vía), las órdenes, la falla provocada (2.3), migrar y sembrar (2.4 a 2.6), la restauración con su historial (3.1 y 3.2) y «Lo que EJ-N2.I no muestra». La marca «ola 3» ya no está (`grep`: 0).

**Decisiones técnicas (se avisan):**
1. El comentario de cohesión sigue, con el alcance medido: ART §7 (I5) dice U-N2.2 a U-N2.4, TR-G1 §3 dice U-N2.2 a U-N2.6, y lo construido no tiene U-N2.5. `ART` sale del texto (regla 9); I5 se remite al marco.
2. Los guiones no van completos (no los escribe el lector, como en EJ-N2.12): van las órdenes del `README.md` y las principales del guion 2.
3. Lo que se dice de las cuentas se limita a lo medido: todo entra como `postgres` y `pg_restore --exit-on-error` dio 0; dueños y permisos no se compararon, y el texto remite a EJ-N2.12.
4. «/capas no toca la base» se ancla en `Program.cs` (constantes); «el arranque no se conecta», en `SALIDA.md`.
5. Las versiones del SDK y de PostGIS, en forma corta (regla 6), remiten a la apertura; los digests, a `SALIDA.md`.

**Lo que PL no resolvió:** cómo mostrar un ejemplo que se corre en tres contenedores con guiones: se tomó la forma de EJ-N2.12 (órdenes de afuera, órdenes de adentro, tramos por paso).

**V-NOV:** marcó «digest» (no se define: queda en `SALIDA.md`), `3D000` (se lee con el mensaje que lo sigue), la línea `fail:` antes de `CREATE DATABASE` (explicada) y por qué `/capas` da 200 (explicado).

**Para la presidencia y la costura (1234), fuera del bloque, sin tocar:**
- Fuentes (parte 7) no nombra la carpeta de EJ-N2.I; propuesta: «Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.I-Migrar-Sembrar-Levantar/` (`README.md`, guiones 1 a 3, `SALIDA.md`, pasos 1.1 a 3.2, 2026-12-09)».
- La carpeta está sin versionar (`git status`: `??`): falta la revisión en «Dónde».
- Parte 5: las cinco preguntas, sin pista (regla 10). La de cierre («¿Cuándo no aplica?») puede apuntar a EJ-N2.I, pasos 2.6 y 3.2.
- Apertura L24: el digest de PostGIS que falta en EJ-N2.12 lo leyó EJ-N2.I el mismo día, con la misma etiqueta (`sha256:d15ce495…3f21269`). Sirve como dato, pero no reemplaza la corrida pendiente de EJ-N2.12.
