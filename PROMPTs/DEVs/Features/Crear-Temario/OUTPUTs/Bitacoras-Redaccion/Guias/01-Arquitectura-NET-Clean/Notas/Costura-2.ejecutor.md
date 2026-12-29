Método: ejecutor (carta 035 §1.1), fase 1324 · 2026-12-09, corridas de 11:14 a 11:17

# Costura 2 · ejecutor

Se corrió sobre `RG/`, con `sdk:10.0.403` y `postgis:18-3.7`. Turnos: **1225**, la base `guias-1324-pg` (unos 7 min en cola), y **1226**, el SDK, los dos cerrados. `docker ps --filter name=guias-`: vacío.

| Pendiente | Estado |
| --- | --- |
| U-N3.1, alta sana por `curl` (L388) | Hecho. EJ-N3.3, paso 11: **201** con `Location` y después **200** (antes, zona y ruta con `psql`); orden y salida en el capítulo |
| U-N3.1, `[Required]` en el código (L777) | Hecho. EJ-N3.3, paso 12: **400** `The Codigo field is required.` en los 2 casos. **Confirma** el texto |
| U-N3.1, `rn9999` sin normalizar (L1315) | Hecho. EJ-N3.16, paso 12: `[]` con 200 para `rn9999` y ` RN9999 `. **Confirma** |
| U-N3.1, tramo sin código contra la compuerta | No hecho (opcional): sigue SIN VERIFICAR |
| U-N3.2 H4, sin `ProducesResponseType` (L61, L298) | Hecho. EJ-N3.6, paso 11: **[200, 401]** en las 3 operaciones. **Precisa** el texto: el alta (`IActionResult`) da un 200 sin cuerpo, no el 201. `SALIDA.md` L48 corregida |
| U-N3.2 H6b, el `null` (L530, L898) | Hecho. Paso 12, prueba borrada al terminar: **400** para `superficie` y para `progresivaOrigenKm` |
| U-N3.2 H3, el `required` en la firma (L1271) | Hecho como variante que no queda (paso 13): **rojo**: 6 líneas sólo en el generado (`codigo` del alta y los 5 campos de `TramoResponse`) y 2 sólo en el contrato (el bacheo) |
| U-N3.2 H12, `ClockSkew` por omisión | Hecho. Paso 14: **401** igual. El token vencido hace menos de 5 min queda SIN VERIFICAR |
| EJ-N1.20, el paso 2 otra vez | Hecho: el diff da 0 y las cuentas 21/64/35/100, iguales |
| EJ-N1.20, la orden del paso 7 | Hecho: `unset ConnectionStrings__Tramos` en `SALIDA.md` y en U-N3.1 |
| EJ-N1.20, la orden de la espera | No hecho: era «si se decide» |
| U-N4.4 L359, EJ-N4.13 | Hecho. `Ripio` y `Tierra` → `NoPavimentada`, en `RG/` y en la copia del capítulo (igual a `RG/`). 0 avisos, 9 en verde y el mismo paso 5; frase corregida (paso 17) |

**Archivos.** En `RG/`: las `SALIDA.md` de EJ-N3.3, EJ-N3.16, EJ-N3.6 (pasos 11 a 15), EJ-N1.20 (los pasos 2 y 7, otra vez) y EJ-N4.13 (paso 17), y `AltaDeTramo.razor` de EJ-N4.13. Capítulos: U-N3.1, U-N3.2 y U-N4.4. En U-N3.1 y U-N3.2 no queda ningún «pendiente de corrida». Los hashes de lo que toqué siguen como «revisión pendiente» hasta el commit.

**Avisos.**
- El comentario de `TramosController` (EJ-N3.6 L12-14, copiado en U-N3.2 L219) dice «sólo ve el tipo que devuelve la acción (200)». En el alta no hay tipo y aparece igual un 200. Es código copiado y no lo toqué: lo aclara el párrafo de L298.
- El paso 3 de EJ-N3.6 sigue en verde sin los atributos: su prueba no compara los códigos. El paso 4 no se corrió sin ellos.
- «Por omisión» → «de respaldo» (Costura.G6) no es de esta carta.
- **Falta mía:** la carga de la base la hice con `docker exec`, dentro del contenedor del turno 1225. La carta no lo nombra.
