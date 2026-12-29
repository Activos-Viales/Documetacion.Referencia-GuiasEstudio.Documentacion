Método: ejecutor del capítulo (carta 019 §2.2; despacho 1149)
Fecha-hora: 2026-12-09T11:50-03:00
Quién: ejecutor de U-N5.7 (fase 1149)

# U-N5.7 · Ejecución

| Ejemplo | Estado | Dónde | SALIDA.md |
|---|---|---|---|
| EJ-N5.10 (T-N5.7.2) | AC, construido y corrido | `EJ02/EJ-N5.10-Usabilidad-Defectos/` | misma carpeta (14:44:10–14:45:02 UTC) |
| EJ-N5.14 (T-N5.7.3) | Er, **corrido** | `EJ02/EJ-N5.14-Prueba-De-Arquitectura/` (sólo `README.md` y `SALIDA.md`; sin código) | `LE@1f02f40`; `Arquitectura/` en `83f4bf1`; 7/7 en verde |
| EJ-N5.6 (T-N5.7.1) | E, no se corre | `LD/…/60-Desarrollo/Test-Plan.md` y `Test-Cases.md`, último cambio `82b2fe1`; HEAD `19fa5b9b4edd` | — |

**EJ-N5.10.** Parte de EJ-N4.14 (se remite, no se copia) y de EJ-N5.9 (lee `criterios.psv` y `matriz.psv` por ruta relativa). Trae `Guion-De-Usabilidad.md` (la tarea del Plan en dos partes), `sesiones.psv`, `defectos.psv` (13 campos), la herramienta `src/EJ-N5.10.Registro` (revisa el registro y escribe el registro legible y el informe) y 14 pruebas. Datos ILUSTRATIVOS; sólo DEF-004 sale de una corrida (falla C de EJ-N5.9). Resultado: 14/14; tarea 0 de 1 (tramo 1 de 1, bacheo 0 de 1); abiertos 0 crít., 1 mayor, 1 menor. Fallas: A, criterio HC-5.5, rc 1; B, cerrado sin TC-502, rc 1; A en la carpeta pone en rojo la prueba del registro.

**EJ-N5.14.** Copia con `git archive 1f02f40`, clon intacto, copia borrada. Falla 1: `using …Infrastructure.Persistence;` en `Application/Localidades/LocalidadService.cs`: compila con 0 avisos, `Application_SinInfrastructure` en rojo. Falla 2 (la mutación que registra la prueba): `using Microsoft.Extensions.AI;` en `Domain/Catalogos.cs`: compila, 2 en rojo. Vuelta al original: 7/7.

**Turnos** (prioritario, i9dev, 2 CPU / 4 GB, todos terminados):
- 1239: primera corrida de EJ-N5.10 (14:39). La falla A daba un mensaje redundante; lo corregí y volví a correr. Su salida no se usa.
- 1241: la corrida buena de EJ-N5.10; en cola al pedirla, activa antes de 14:44:10.
- 1244: EJ-N5.14; en cola al pedirla, activa antes de 14:47:02.
Total ≈ 0,05 h. SDK `sha256:212fe4cb…efe61e`; Docker 29.10.1.

**Catálogo:** EJ-N5.10 entra en `Ejemplos.sln` (`dotnet sln add` sobre una copia; sólo se agregan líneas) y en `Ejemplos/README.md`. EJ-N5.14 sólo en el README: no tiene proyecto.

**Al terminar:** `docker ps -a --filter name=guias-g2a-n51` y los volúmenes `guias-g2a-n51*`: nada. No quedó nada mío encendido.

**Para la escritura:**
1. Hoy ningún panel tiene las dos altas (`grep` de `@page "/tramos/nuevo"` y `"/bacheos/nuevo"` en `Ejemplos/` e `Integracion/`: el bacheo sólo está en EJ-N4.11). El guion hace la sesión en dos partes.
2. La escala crítico, mayor y menor toma sus nombres de `TPL:L173-L174`; las definiciones son criterio del ejemplo.
3. ADR 0003 del laboratorio («Lo que el compilador no impide lo impide `ArquitecturaTests`») es la cita para T-N5.7.3. Contraste: en el caso las capas son proyectos, y una referencia sin ciclo compila igual (EJ-N1.11, falla 3).
