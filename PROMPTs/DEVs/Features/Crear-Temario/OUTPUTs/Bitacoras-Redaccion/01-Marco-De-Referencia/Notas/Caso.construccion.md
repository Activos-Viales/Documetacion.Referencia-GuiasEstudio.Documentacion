# Caso, construcción (carta 021 §1)

Escribí `CDE` 0.1. Voces: V-ACA, V-EDM, V-NOV y V-DOM. Sin cómputo.

**Anclas por pieza** (`RG/` = `RG/Ejemplos/01-Clean/`):
- Problema y actores: remite a `MR` §1, §4 y §9 (anclas `mr-…` existentes).
- Etapas: `MR` §5; `ART` §7; `ART` L1510 (sin horas).
- Historias: cierre del compromiso `PA:L205-L208`; nivel 2 `PA:L250`; trazabilidad `PA:L261`, autor fuera de capas `PA:L268`; HC-9 `PA:L205`, `NI` §6. Respuestas: `RG/EJ-N3.3…/SALIDA.md` pasos 4-12 (422 «RX12», 500 con `RN1234`); HC-2 criterio 6, carta 021 §2.2 (H4). HC-3: EJ-N3.16. HC-5/6: `Bacheo.cs` de EJ-N2.14.
- Diccionario: `Zona.cs`, `Ruta.cs`, `CodigoDeTramo.cs`, `Tramo.cs`, `Superficie.cs`, `Bacheo.cs`, `EstadoDeBacheo.cs`, las cuatro `*Configuration.cs`, `AltaDeTramoRequest.cs`; `TramoRepository.cs:30` (ruta del tramo). CK 23514 y 23001: Cadena.3 y 4. Datos de ejemplo: `EJ-N2.7…Demo/Program.cs:138-151, 216-229`; EJ-N2.14 `Program.cs:58`. Patrón común: `S:indexes/03_DOMINIO.md` L252 (sin nombrar el repo en `CDE`).
- Catálogo: seis tipos `PM:L88`, `PA:L109`; catálogo en T1 `PA:L123`; 17 tipos y naturaleza `S:indexes/03_DOMINIO.md` (tabla §3.3); bacheo inventario `NI` §1.2.
- Matriz: `PA:L245-L253`, `PA:L262`; `ART` U-N3.4, T-N3.4.2-3; zonas y rutas sólo consulta `PA:L124`.
- Abierto: código «único en la ruta» `PA:L265`; prefijos y zona `01`/`02` `S:indexes/03_DOMINIO.md` L51-L57.

**Decisiones de la constructora:**
1. Ids nuevos HC-1 a HC-9 (`grep -c 'HC-[0-9]'` en `ART`, `NI`, núcleos y `BR/`: 0).
2. Formatos congelados tal como valida el código, con la normalización (trim y mayúsculas). Los RN/RH/RI y los 10 caracteres coinciden con el sistema de referencia; los valores siguen ILUSTRATIVOS.
3. Trazabilidad, baja lógica y lado/condición/observaciones van en §4.5 sin nombre de columna: ningún código los tiene, y fijar nombres los obligaría a la 1145.
4. Naturaleza de alcantarilla y defensa: SIN VERIFICAR (no hay tipo homónimo en los 17). Códigos de tipo 1-6 ILUSTRATIVOS.
5. Catálogo: ninguna guía lo enseña a producir (`ART` U-N2.4 lo carga). Lo digo así.
6. Sin anclas, sin nombres de repos privados, sin fases ni turnos en `CDE` (carta 019 §5; 021 §2.2, H11). `grep` de `PA:|PC:|PM:|IDEA|SigmaVial|turno|fase `: 0.

**Para el refutador y la presidencia:**
- El repo del sistema de referencia (`S:`) no está en `VIS`; `CDE` no lo nombra. Si alguna guía lo cita, hay que medirlo.
- HC-2 criterio 6 y HC-5 criterio 4 describen la regla H4 (A CONSTRUIR); hoy el código da 500.
- `MR` §1 nombra SigmaVial y `IDEA` por sigla: fuera de mi rol, lo aviso.
- `MR` §9 todavía no tiene «diccionario», «historia» ni «matriz» (TR-G1 L473): `CDE` las define en sus secciones.
