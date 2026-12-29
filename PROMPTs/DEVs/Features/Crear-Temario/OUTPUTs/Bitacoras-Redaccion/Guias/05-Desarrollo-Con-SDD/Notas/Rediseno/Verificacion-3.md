Método: verificación del árbol (carta 032 §2.2, fase 1246)
Fecha-hora: 2026-12-09T11:02-03:00
Quién: verificador

# Verificación 3: LG-05E 1.2, el árbol del proyecto

**Veredicto: OBSERVADA**, por una sola cosa: faltan siete archivos que `specify init` deja en `.specify/`. Lo dibujado está bien. No edité la hoja ni la LG-05.

| Punto | Da | Cómo lo medí |
| --- | --- | --- |
| Nombres | Pasa | Clon propio de `v1.4.9` (`37ab63b`). Las 187 cadenas de las 49 piezas y 27 partes están a 5 líneas o menos de su cita; leí cada pasaje. No falta ningún título `##` de las plantillas |
| Completo | **No pasa** | Faltan `integration.json`, `integrations/` (`claude.manifest.json` y `speckit.manifest.json`), `.gitignore`, `memory/.constitution-template.json`, `scripts/bash/markdown_sections.py` y `workflows/workflow-registry.json`: 0 veces en la definición y en el SVG. Los lista `tests/integrations/test_integration_base_skills.py:472-528` («Every file produced by specify init»: 30; el árbol trae 23). Los escriben `shared_infra.py:124`, `:607` y `:721`, `command_init.py:787`, `:797` y `:892`, y `presets/_manager.py:138` |
| Etiquetas | Pasa | Pieza por pieza contra `TR5` §6, de SK-0 a SK-9; SK-7, en la nota |
| Guía 1 | Pasa | `EJ-N1.11-Esqueleto.slnx`: seis proyectos en `src/` y cuatro en `tests/`, con ILUSTRATIVO |
| Infraestructura propia | Pasa | SVG: 0 máquinas, sesiones, rutas e IP |
| Hoja | Pasa | Verificador verde en 16; legible a 1:1; LG-05, del 8/12 |

**Qué corregir.** Sumar los siete, o un renglón que los nombre. La hoja dice «de punta a punta» y `scripts/bash/` muestra seis de siete; la nota dice «los 6».

## Notas

1. El control 16d compara con las carpetas del clon, no con lo que init deja: por eso da verde (R2).
2. No corrí `specify init`: leí código y tests. El inventario es el de las integraciones de skills; los tests de Claude confirman tres (`test_integration_claude.py:228-229` y `:1092`).
3. El LEEME nombra «los manifiestos» como no dibujados; la hoja no.
