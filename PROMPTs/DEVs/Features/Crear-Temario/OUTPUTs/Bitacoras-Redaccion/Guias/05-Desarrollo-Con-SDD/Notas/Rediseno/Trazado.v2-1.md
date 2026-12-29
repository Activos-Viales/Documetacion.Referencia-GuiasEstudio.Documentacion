Método: ajuste del trazado (carta 029 §2.2, fase 1244)
Fecha-hora: 2026-12-09T10:2x-03:00
Quién: ajustador del trazado

# Trazado de la guía 5 · ajuste 2.1

Sólo edité `TR5` (de 38.457 a 46.371 caracteres) y esta nota. No toqué la lámina, `INPUTs/` ni `RN8`. Sin ids nuevos: 25 en `RN8` §2 y 25 en `TR5`.

## Qué cambió

| Pedido | Dónde | Cómo quedó |
| --- | --- | --- |
| Tabla SDLC ↔ SDD | §3, después de «B frente a C» | Siete filas: los dos rótulos del esquema, el paso de Spec Kit y la diferencia. Vive en T-N8.1.1. La fila «Testing / QA ↔ Validación contra Spec» choca, y manda Spec Kit. |
| Converge | §2, §3, §5 y §6 | No corre pruebas: contrasta y agrega tareas. Cita literal del campo `description` de `converge.md`; `grep -ci test` da 0 |
| Las partes | §2 y §6 | La parte 1, de SK-0 a SK-8; la parte 2, desde SK-9. El índice de §2 ya cortaba ahí |
| La versión | §6, §8 y §9.1 | `uv tool install specify-cli --from git+…@v1.4.9` (`docs/installation.md:31`); se confirma con `specify version` (`:158`) |
| Control de cambios | Al final | Fila 2.1. §6 y §9.3, cruce 3, dan por resuelto lo que corrige la hoja 1.1 |

## Fuentes que abrí (9/12/2026)

- **La imagen**, convertida a PNG fuera del repo: los siete pares de la carta. La última caja dice sólo «Cambios iniciados».
- **La página del video** y oEmbed: «El fin del Vibe Coding: Crea software robusto con este método», canal MoureDev by Brais Moure, 27/8/2026, 2 h 3 min.
- **Spec Kit `v1.4.9`**, de GitHub: `docs/installation.md`, `templates/commands/converge.md` y `README.md`.

## Para el verificador

- No vi el video: el minuto del esquema y la herramienta del curso quedan SIN VERIFICAR (§9.1, punto 10).
- La hoja 1.1 que vi a las 10:15 coincide en las partes, en T-N8.1.1 y en la fuente. Sus rótulos van en castellano («Pruebas y QA»); `TR5` copia los de la imagen («Testing / QA»).
- Búsqueda que habría encontrado la fuente: «curso spec-driven development español SDLC clásico frente a SDD».
