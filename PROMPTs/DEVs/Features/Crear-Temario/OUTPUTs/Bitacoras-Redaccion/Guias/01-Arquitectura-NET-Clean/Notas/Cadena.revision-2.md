# Cadena, revisión 2 (retrabajo de la 1202, carta 021 §2.3)

**Corrida:** turnos 963 (`postgis/postgis:18-3.7`, volumen `guias-rev2-pg` en `/var/lib/postgresql`, ya borrado) y 964 (`sdk:10.0.403`, en la red de la base), 2026-12-09 06:08:06–06:11:08 UTC. `RG/` en sólo lectura.
- 8 de 8 compilan, con 0 avisos y 0 errores. Pruebas **con base**, todas en verde e iguales a Cadena.1–5: 1.11 5, 1.12 16, 1.13 21, 2.7 56, 2.14 63, 2.15 13, 3.3 87 y 3.16 95. No hubo nada que corregir.
- `has-pending-model-changes` sin cambios en 2.7, 3.3 y 3.16. EF y Relational en 10.0.12 en todas.
- `Ejemplos.sln`: 0/0. Sin base, 283 en verde y 73 ignoradas (29 proyectos).

**§2.2:** H1, H3, H4, H7, H8, H9, H10 y H12 se cumplen.
- H3: todas las clases con base llevan `[Category("Base")]`, y ninguna prueba lee `ConnectionStrings__Tramos`.
- H9: no quedan props ni `.config/` anidados.
- H11 está limpio en `01-Clean/`, pero no afuera (hallazgos 1 y 2).

**§2.1:** el `diff` con prefijos normalizados da que 1.11 → 1.12 → 1.13 sólo suman archivos, y que 1.13 → 2.7 y 3.3 → 3.16 suman y tocan lo propio. La excepción es el hallazgo 3.

## Hallazgos

1. **P1 · H11 · `Complementos/Entorno/EJ-N6.6/SALIDA.md`:**
   - L1–3: «Método», y «Quién: ejecutor de U-N6.2 (fase 1143)»;
   - L23 a L511: los turnos 889 a 914, con las líneas del lanzador;
   - L277: «la presidencia al cerrar la fase 1143».

   También `EJ-N6.6/README.md:41` («cierre de la fase») y `EJ-N6.3/SALIDA.md:14` (turno 895) y `:38`. → Se borran la cabecera, los turnos y las líneas del lanzador, y la orden queda como `docker run …`. El turno va a las notas.
2. **P2 · H11 en `RG/`, fuera de `Ejemplos/`:**
   - `Directory.Packages.props`: P-ENM-D.1, P-ENM-A.3, P-NODE.1, K-N11.2, «piloto» y «etapa 0», en 21 líneas;
   - `.gitattributes:1`: «etapa 0; PLAN §5.4, ART T-N6.3.2»;
   - `Ejemplos/SALIDA-base-tecnica.md:9`, `:11`: «piloto».

   → La presidencia los limpia antes de la 1165. Las versiones y fuentes quedan.
3. **P2 · Forma (§2.1) · EJ-N2.14.** Copia un estado que no está en ninguna carpeta, EJ-N2.7 sin su segunda parte:
   - de 2.7 a 2.14 se pierden `DependencyInjection.cs`, `Migrations/`, `ConBase/`, `Migracion/`, `CK_Tramos_Superficie` y `Ruta.CambiarNombre`;
   - de 2.14 a 3.3 vuelven.

   Su README dice «zona, ruta, tramo… son los de EJ-N2.7», y la carpeta lo contradice. Además, la parte 1 de la SALIDA de 2.7 (43 pruebas) ya no se reproduce desde la carpeta, que hoy da 56. → Decide la presidencia:
   - (a) se mantiene el orden de TR §8, y los README de 2.14 y 3.3 dicen exacto qué falta y qué vuelve; la parte 1 de 2.7 nombra cómo obtener ese estado;
   - (b) 2.14 copia 2.7 completo, y 3.3 queda como «2.14 + controladores».
4. **P2 · `CDE` §4.3 (precisión 9,3), medido con una sonda en una copia de EJ-N3.16:**
   - un destino de `1000000` da **500**: 22003 *numeric field overflow*, en el registro de la base;
   - `12.3456` da **201** y se guarda `12.346`, sin aviso.

   El diccionario pone la validación en «Contrato; dominio», y ninguno valida la precisión. → `CDE` §8 (L314) pasa de SIN VERIFICAR a medido. La presidencia decide entre una regla (400 o 422, con corrida) y un límite en la parte 4 de T-N2.1.4 y T-N3.1.3.
5. **P3 · `CDE` §4.3, «Código»: obligatorio en el alta, «caso de uso».** Medido: el código vacío da **400** por el `[Required]` del contrato (`errors.Codigo`), y no llega al caso de uso. → La columna suma «contrato (400)».
6. **P3 · `CDE` §4, «los códigos se pasan a mayúsculas».** El alta con `rn99990070` da 201 y guarda `RN99990070`: se cumple. Pero `GET ?ruta=rn9999` y `?ruta=%20RN9999` dan `200 []`, porque `ConsultaDeTramos` no normaliza. → `CDE` acota la regla al alta, o la consulta normaliza (con corrida).
7. **P3 · `CDE` atrasado frente al código:**
   - §4 dice «`pavimentada` se rechaza (SIN VERIFICAR)», y ya está medido: 400 (Cadena.5);
   - `CodigoDeTramo.cs` y `Superficie.cs` dicen «ILUSTRATIVO hasta el diccionario v1» en las 6 carpetas, de 1.12 a 3.16.

   → Se actualizan `CDE` y los comentarios. La SALIDA no cambia.
8. **P3 · `EJ-N3.16/…/ContratoDelTramoTests.cs`.** La compuerta fija `"codigo: String"`, y `TramoResponse.Codigo` es `string?`. Un tramo incompleto (QGIS, `CDE` §4.3) daría `Null` y la pondría en rojo (deducido). → Va como límite en la parte 4 de T-N3.1.5, o se mide en ID-1.
9. **P3 · `Ejemplos/README.md`.** No avisa que `dotnet test Ejemplos.sln` con `ConnectionStrings__TramosPruebas` puesta corre en paralelo las pruebas con base de 2.7, 2.14, 3.3 y 3.16 sobre `tramos_pruebas`. Que choquen es SIN VERIFICAR (Cadena.5 no lo midió). De a un ejemplo, pasan. → Se avisa en el README: la solución, sin la variable; las pruebas con base, de a un ejemplo.
10. **P3 · TR §6, la lámina.** Sigue dibujando el panel, que salió de la cadena: en EJ-N1.11 se borró el proyecto `Panel` (Cadena.1, decisión 1). → La corrige su dueño. La 1144 sigue el código.

**Del host:** sólo `docker run` con turno y `docker volume rm guias-rev2-pg`, que es mío. Sin `docker ps`.
