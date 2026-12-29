# U-N7.2 · ejecución (fase 1151, 2026-12-09)

Sin contenedores y sin turno: los dos AC son documentos (despacho, decisiones 2 y 6). Verificados en el host con `grep`, `awk`, `sha256sum` y Python 3. `docker ps --filter name=guias-`: 0, no queda nada encendido.

| Ejemplo | Estado | Carpeta en `RG/Ejemplos/03-Tradicional/` | `SALIDA.md` |
| --- | --- | --- | --- |
| EJ-N7.6 (AC) | construido | `EJ-N7.6-Descenso-Vial/` (`README.md`, `Descenso-Vial.md`, 19.836 car.) | 15 secciones; 6 campos × 10 pasos en prosa y tabla para 9 a 12; HC-1 a HC-8 coinciden con CDE; 26 de 36 «…» literales en su fuente, y las 10 restantes son rótulos o ejemplos malos rotulados; 0 anclas de bitácora; `sha256` c1d6e05f… |
| EJ-N7.5 (AC chico) | construido | `EJ-N7.5-Idea-Y-Descubrimiento/` (`README.md`, `Idea-Inicial.md`, 5.629 car.) | 6 secciones; 12 «Quiero…» y 12 filas de destino; HC-1 a HC-9 coinciden con CDE; 0 anclas de bitácora; `sha256` cbfc0f9e… |
| EJ-N7.2 (E) | no es mío | `LD/…/Scrum-Guide/Estudio-Guide.md` @ `82b2fe1` (HEAD de LD `19fa5b9`) | Lo registra el ejecutor de U-N7.1 (despacho). EJ-N7.6 cita su «Paso 1 — Formalizar la Visión del producto» |

Los dos van al final del catálogo de `Ejemplos/README.md` (dos filas agregadas al final, sin tocar las demás).

**Para la mesa de escritura (pasos que usa cada tema):**
- T-N7.2.1 → EJ-N7.6 paso 1 (el SAER con la cita corta del Plan §2.1, decisión 3; malo/bueno problema-solución) y EJ-N7.5 §1.
- T-N7.2.2 → paso 2: el objetivo del sistema (Plan §2.2) y una visión con la plantilla de `EG` (redacción del ejemplo).
- T-N7.2.3 → paso 3: el objetivo general (Plan §2.2), las dos citas de `SG` y la tabla de los 7 objetivos con su parte de 60 h. Así se responde la pregunta guía «¿qué queda fuera de las 60 h?».
- U-N7.3 usa el paso 4 (épicas) y los pasos 5 y 6; U-N7.5 usa el paso 14 (Anexo B, los seis puntos sin llenar: no se predice el estado).

**Decisiones técnicas que se avisan:**
1. **Una épica por objetivo funcional del Plan (1, 3, 4 y 6),** con HC-1 a HC-6 bajo ÉP-1 «Red vial e inventario», y HC-7 y HC-8 sin épica. Primero había partido el objetivo 1 en dos épicas; lo alineé con la tabla de épicas que ya tenía EJ-N7.7, para que el lector no vea dos versiones.
2. **El Plan se cita por sección** (§2.1, Tarea 4, Anexo B…), nunca con `PC:L`/`PA:L` (carta 026, l. 9). En `SALIDA.md` va como «copia local, que no está en este repositorio», sin ruta.
3. **EJ-N7.5 es propio:** sale de CDE §1, §3 y §8 y del Plan (Tarea 1, Tarea 4). La idea privada no se nombra ni se copia; los pedidos los redacté yo y son ILUSTRATIVOS.
4. **Los Encuentros** van sin comillas (la tabla del Plan §2.5); el «no en fechas» es literal del Anexo I.

**SIN VERIFICAR:** que las anclas de los índices abran su sección en el visor; se comprueba al publicar (1165).
