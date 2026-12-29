# U-N1.1 (cap. 3) · Ejecución — fase 1144

| Ejemplo | Tipo (TR §3, despacho) | Estado | Salida | Turno |
|---|---|---|---|---|
| EJ-N1.1 | E, del piloto | completo, con la falla provocada | `RG/Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` (molde M3; carpeta la que nombra T-N1.1.2, «Dónde») | corrida 1: turno 880 (fase 1141, piloto); corrida 2: turno 970, i9dev, prioritario 2/4, 0,25 h, cerrado «terminado», ~13 s |

Fuentes E de contraste: `LAB/capturas/L02`, `L03`, `L04-*`, `L05-*` en `LD/` (público, `VIS`), `git rev-parse HEAD` = 19fa5b9b4edd788e3c94485f5fa160e2df16af5d (main); último cambio de las seis capturas: 203ebd7 (2026-09-20), SDK 10.0.400.

**Qué se hizo.**
- Se copió `PI/EJ-N1.1-SALIDA.md` a `RG/` como `SALIDA.md`, sin la bitácora (turno, sesión, host, carta, `PI/`, `ART`, sondas P-ENM-D.1 y NU1605): la salida y el guion de sus pasos 0 y 1, literales, quedan como «corrida 1». La orden se escribe como `docker run` del lector.
- **Decisión técnica (se avisa):** la salida del piloto traía la falla provocada en BLOQUEO parcial (paso 1.10 con la carpeta) y la repetición de la presidencia (turno 884) es de otro armado (`Tramos.App`), resumida con flechas, no completa. Para que la `SALIDA.md` tenga la falla con los nombres de la guía, se corrió una vez más el mismo guion (corrida 2, 2026-12-09 05:43 -03), con la trampa (1.10a, carpeta: rc 0, no quita) y la falla (1.10b, ruta del `.csproj`: removed; build rc 1). Es la corrida que sigue la guía. El resumen de `Tramos.App` no pasó a `RG/`: sigue en `PI/`.
- Imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, digest `sha256:212fe4cb…e61e`, igual en las dos corridas. Sin volúmenes, sin base, `RG/` montado sólo para leer.

**Para quien escribe (U-N1.1, T-N1.1.2):**
- Con los nombres de la guía el error es `error CS0246: The type or namespace name 'Viales' could not be found (are you missing a using directive or an assembly reference?)`, en `Program.cs(1,7)`, build rc 1. MOD cita `'Tramos'` y «turno 884»: con el texto de la guía corresponde `'Viales'` y la `SALIDA.md` de `RG/`.
- La trampa quedó medida tres veces (10.0.400 en L05; 10.0.403 en las corridas 1 y 2).
- El «Dónde» de MOD dice «(A CONSTRUIR)»: la carpeta ya tiene `SALIDA.md`.
- La corrida 2 no imprime el `.slnx` ni los `.cs`: la corrida 1 sí, en la misma `SALIDA.md`.
- Salida de 12,5 km: el contenedor escribe `12.5`.
