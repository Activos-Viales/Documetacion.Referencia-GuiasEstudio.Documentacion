# Corridas 1398 · revisión de costura (2026-12-10)

**CONFORME**, con dos correcciones de forma. Sin cómputo.

**Comprobado.**
- Git: el último commit es `68cd7e2`, de la 1397. La rama es `construccion/escritura` e `id1-i5` sigue en `bb0be81`. No hubo switch, stash ni reset.
- `git status` de `RG/` muestra sólo lo de las notas. Lo ajeno está en BR.
- `Guias/` y `00-Temario/` no cambiaron. En `Integracion/` sólo cambió PdC-1, que sale con 1 en la falla provocada (§7.1).
- Las filas están hechas o quedan con su motivo, salvo G2-15 en BLOQUEO (turno 1535). Todas están marcadas.
- Cada SALIDA.md trae orden, salida y fecha, y lo que citan los capítulos coincide.
- Nadie tocó el 422. Las pruebas no se debilitaron.
- Las copias de los capítulos son iguales a `RG/`.
- Los dos temas nuevos tienen ancla, siete partes, SALIDA.md, revisión y aplicación.
- No hay secretos. No queda nada con `guias-` ni `ej-n5-8`, ni clones.

**Corregido.**
1. `guias-1398-g58` pasa a `guias-g58` en las SALIDA.md de EJ-N5.8 y EJ-N5.12. El cambio queda declarado en la misma salida (D26).
2. Se sumó la fila T-N11.3.4 en `Corridas-Pendientes.md`.

**RG/ para el commit:** `Ejemplos/01-Clean/{EJ-N2.18-Niveles-De-Aislamiento,EJ-N3.6-Contrato-OpenAPI,EJ-N3.9-Ingreso-Panel,EJ-N4.13-Biblioteca-Razor,EJ-N4.19-Cascaron-Panel,EJ-N4.20-ABM-Tramos}/ Ejemplos/02-Pruebas/{EJ-N5.3-E2E-Laboratorio,EJ-N5.8-PostGIS-Cuenta-App,EJ-N5.9-Matriz-Y-Aceptacion,EJ-N5.10-Usabilidad-Defectos,EJ-N5.11-E2E-Alta-Tramo,EJ-N5.12-Suites-En-CI}/ Ejemplos/04-Agentes/09-Prompt-Estructurado/ Ejemplos/07-Movil/{EJ-N13.1-Compilar,EJ-N13.10-Compuerta}/ Ejemplos/08-SDD-En-Equipo/EJ-N14.6-Reparto-E1-E2/ Ejemplos/Complementos/Entorno/{EJ-N6.6,EJ-N6.15}/ Ejemplos/Complementos/Mapas/{EJ-N9.5-Capa-Publicada,EJ-N9.8-Mapa-Sin-Conexion}/ Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/` (`add -A`: también los `ReconnectModal.*` borrados).

## Para el cierre
- **ART y TR:** EJ-N2.18 y EJ-N11.17. H-1 en `traces`, con `armar.py`.
- **GRANT:** el de origen (EJ-N5.8) no cambió. No se toca EJ-N2.11 ni ID-1.
- **Otros ejemplos:**
  - EJ-N9.8 y EJ-N6.6 nombran tramos distintos (`RN99990020` y `RN99990040`).
  - EJ-N4.4 y U-N4.1: el aviso con `inline`.
  - EJ-N4.11 no tiene `cp`.
  - EJ-N13.7 §4.
  - EJ-N1.1 usa `RN-0001-A`.
  - En EJ-N2.18, `README` y `Casos.cs` dicen lo mismo de `AsNoTracking`.
  - Glosario: «serialización».
- **Integracion:**
  - ID-1: `PGCTLTIMEOUT`.
  - PdC-1 va al commit y a la etiqueta.
- **g1a:**
  - EJ-N4.20 `Api` pasa 3 de 5.
  - U-N4.3 L29.
  - G1-C2.
  - NU1902/NU1903.
  - El menú «⋮».
- **g1b:**
  - U-N4.9 L23, L111, L809 y L1502.
  - NU1903 contra «0 avisos».
  - Los estados del aviso no se midieron.
- **g58:**
  - G2-15 se reintenta con i9dev descargado.
  - Error en `OneTimeTearDown`.
  - U-N5.4 L440.
- **g2b:**
  - Rearmado.
  - El hash del registro.
  - D3 y D4.
- **ent-g8:**
  - Carla revisa el #24.
  - U-N6.2 L642.
- **int:**
  - U-N6.5 L23.
  - `/tmp/pdc1-*.log`.
- **g7:**
  - La compuerta en rojo por NU1903.
  - `fc-nuget` y `dotnet new install` (UICascaron).
  - La caché de BuildKit.
- **tn294:** U-N2.9 L654.
- **tn1134:**
  - U-N8.0 L175.
  - `Comparacion.md`.
  - PyYAML en el host.
