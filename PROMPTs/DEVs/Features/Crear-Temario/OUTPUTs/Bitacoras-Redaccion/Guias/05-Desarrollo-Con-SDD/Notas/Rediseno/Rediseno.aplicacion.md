Método: aplicación de la refutación a `Rediseno-N8.md` (carta 028 §3.5, fase 1237)
Fecha-hora: 2026-12-09T09:54-03:00
Quién: aplicador

# Aplicación de la refutación

Los 12 hallazgos se aplican; ninguno se rechaza, y tres van con ajuste (7, 10 y 5). Comprobé por mi cuenta, en el mismo clon de Spec Kit `v1.4.9` (`37ab63b`), las citas de 1, 2, 6, 11 y 12 (el flujo `speckit` corre specify, plan, tasks e implement, con dos compuertas); y en `ART` y `PA` L239, las de 3, 4, 5 y 7. No abrí la web.

| N.º | Qué hice en `Rediseno-N8.md` |
| --- | --- |
| 1 | §3.2 con la cita de `tasks.md:148`: las pruebas se piden en SK-2, o TDD en SK-6. Que alcance con la constitución queda SIN VERIFICAR (EJ-N8.9, §10) |
| 2 | T-N8.4.4 «no ejecuta pruebas»; §3.4 y la fila «Verificación» de §5: verificar es correr las pruebas y llenar la matriz |
| 3 | §0 y §2: U-N8.0 se evalúa sobre EJ-N8.18; DoD 1 y 4 quedan como exigencia del Plan, fuera del ciclo (T-N8.4.3) |
| 4 | §2: T-N8.0.5 esencial, T-N8.0.6 opcional; los 19 siguen «sin fuente en el Plan» (`ART` L497) |
| 5 | Hueco declarado en §1, §2 y §8, y fila en la errata. **Ajuste:** si es tema nuevo (T-N11.3.4, libre) o parte de T-N11.3.1 lo decide la cohesión |
| 6 | EJ-N8.5 con la versión fijada y `--here --force --integration <clave>`; T-N8.0.5 pide Python 3.11+, `uv` y la clave |
| 7 | Foco «C · E1» en U-N8.0; E7 sólo en EJ-N8.10 y EJ-N8.12. **Ajuste:** E7 estaba en cuatro unidades, no en cinco (U-N8.3 no lo traía) |
| 8 | T-N8.4.2 pasa a «Deriva: el cambio entra por la spec»; el modo que no escribe, SIN VERIFICAR |
| 9 | EJ-N8.18 cubre T-N8.0.3, 0.5 y 0.6; EJ-N8.16 suma la página del ciclo (T-N8.1.3); EJ-N8.8, el checklist; EJ-N8.7, con SK-3 |
| 10 | **Ajuste:** sin ejemplo nuevo; la variante es la parte b de EJ-N8.17, sobre la pantalla del alta de un tramo, que corre el ejecutor |
| 11 | Fila rotulada «inferencia»; «no los nombran `README.md`, F1 ni F2» y la «Parallel Team Strategy»; una sola remisión (§4); «quien mantiene el proyecto» |
| 12 | Cita literal del flujo, sin converge; `checklists/requirements.md` no es SK-5; la matriz se ancla en la cobertura de analyze; T-N8.0.3 sin «porción» |

## Lo demás

- **§9 pasó a puntero.** Las filas viven en `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §1: diez, las ocho del rediseño (cuatro ampliadas) y dos nuevas (focos y ruta PPS; el prompt estructurado en la guía 4).
- **Tope excedido.** `Rediseno-N8.md` mide 15.152 caracteres contra 14.000. Los arreglos suman unos 1.900 y el puntero devolvió unos 1.300; bajar más era recortar temario, y no lo hice.
- **Para la presidencia.** La fila de la guía 4 toca una guía en construcción. El retrazador lee `REF` junto con el rediseño: las rutas con línea quedaron allí.
- **Sin verificar por nadie:** las citas de Kiro, BMAD, `BB` y F5 a F12, y lo de §10.
