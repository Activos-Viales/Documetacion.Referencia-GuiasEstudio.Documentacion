# U-N3.1 · Escritura (fase 1146, cap. 25)

Fecha: 2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1146). Voces: V-NET con V-WEB, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`):** apertura 2.954; T-N3.1.1 11.969; T-N3.1.2 23.927; T-N3.1.3 18.484; T-N3.1.4 9.104; T-N3.1.5 23.587; total 90.025 (`TR` §3: 30.000, SIN MEDIR → 3,0×). Lo que sube: el código escrito a mano, completo (M4: contrato, controlador y `Program.cs`; Response, `TramoDto`, consulta, consulta proyectada y controlador). No se recortó (M13).

**Lo que `PL` 0.4 no resolvió:**
- Remisiones a capítulos de N1, N2 y N4: con la guía en cuatro documentos son otro documento. Se marcaron `<!-- etapa 6 -->`, como a otra guía (`TR` §10, PL 9).
- El rótulo «Parte 3 · Las dos puertas» (`TR` §2) no va en el archivo: lo pone la etapa 6.
- Un tema sin ejemplo propio que usa el de otro (T-N3.1.1, T-N3.1.4): «Ejemplos: ninguno propio; usa …» en la cabecera.

**V-NOV marcó y quedó:** GUID (definido en T-N3.1.2); serialización y enum como número (T-N3.1.1, medido en T-N3.1.5); 400 frente a 422 (árbol mermaid y tabla de quién decide); `!` y `??` (comentarios del código); «¿por qué 422 y no 409?» (declarado como decisión del ejemplo); Command y caso de uso, por prerrequisito.

**Decisiones técnicas que se avisan:**
1. **EJ-N3.1, re-rotulado A CONSTRUIR** (compuerta `DET:L167`; aviso del ejecutor: `Guides/RestAPI/` sin versionar en LD `19fa5b9`). La sección no depende de él. Choca con G2 (AC sin `SALIDA.md`): **pendiente de la presidencia**, construir o retirar.
2. **EJ-N3.7 (`AuthEndpoints.cs`) no se cita** en T-N3.1.4, por la misma compuerta. La forma mínima se muestra con `GET /capas` de EJ-N3.3, compilado y probado (paso 3); el par entero, con `TMIN:L216-L276`, sintético y sin correr.
3. **`REST` (sin versionar) no se cita.** T-N3.1.1 se apoya en RFC 9110 y en Fielding, cap. 5, abiertos el 2026-12-09.
4. **Spring:** una sola frase, verificada (`@RestController`, Spring 7.1.0). React no se usa.
5. **EJ-N3.2:** se cita el código en `1f02f40` (remoto público) y la salida en `RG/…/SALIDA.md`, sin revisión: la carpeta está sin commit.
6. **Sin medir:** la carrera del 23505 y la fila de la tabla de T-N3.1.4 «400 automático en Minimal APIs», como SIN VERIFICAR. La de la ruta inexistente con una progresiva inválida (trampa de T-N3.1.3) sale de `Cadena.revision-3` y se dice que no se capturó.
7. **El `type` del 422 apunta a la RFC 4918:** es lo medido, y se explica.

**Fuentes web abiertas (2026-12-09):** tres páginas de Microsoft Learn (vista 10.0), RFC 9110, RFC 9457, Fielding cap. 5 y Spring 7.1.0; citas literales en las partes 2 y 7.

**R5, consultas:** «ASP.NET Core ApiController automatic 400»; «RFC 9110 422 Unprocessable Content»; «RFC 9457 problem details».

**G1 y G2, de la mesa:** siete partes en los cinco temas; siete filas (juntadas con M8); tres mermaid. Queda abierto lo de EJ-N3.1 (decisión 1).
