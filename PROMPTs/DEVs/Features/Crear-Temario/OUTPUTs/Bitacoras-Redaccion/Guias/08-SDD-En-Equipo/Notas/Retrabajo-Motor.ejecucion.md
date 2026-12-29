Método: ejecutor de corridas del retrabajo 1390 (carta 019 §2.2; carta 039 §2.1)
Fecha-hora: 2026-12-10T01:20-03:00

# Retrabajo de la guía 8: corridas y arreglos en `RG/`

| Pendiente | Estado | rc y línea de salida |
| --- | --- | --- |
| Preparación (`lanzar.sh prioritario 2 4`) | hecho, al primer intento | turno 1491, i9dev; rc 0; «### salida del guion: 0» |
| EJ-N14.4, cinco sesiones R2 | hecho; `EJ-N14.4-Assess/` nueva | rc 0 en las 5; `decision.md`: «Verdict: needs-clarification» |
| EJ-N14.6 (b), seis sesiones | hecho; `numeracion/` y `SALIDA.md` §5 | rc 0 en las 6; secuencial: `001-registrar-tramo` y `001-registrar-bacheo-tramo` |
| EJ-N14.1: `cuenta.sh` L5 y `SALIDA.md` §1 | hecho (prosa; sin corrida) | `bash -n` rc 0 |
| EJ-N14.1: `README.md` | hecho | — |
| EJ-N14.3: `README.md` | hecho, con la lista de U-N14.3 L759 | — |
| EJ-N14.5: dos frases de `clasificacion.md` | hecho, con corrida (Python 3.13.5 del host) | rc 0; «pedidos: 3   faltas: 0» |
| EJ-N14.6 (a): `reparto.md` | hecho, con corrida: raya en el PR de E2 | rc 0; «resultado: 0 faltas, 3 avisos» |
| U-N14.3, U-N14.4, U-N14.5 y U-N14.7 | hecho | — |
| Frontmatter: `traces` (+EJ-N14.4) y `sdk_validado` | hecho | — |
| `IS` | no es mío (otro agente) | — |

**Lo que midieron las corridas.**
- **(b):** en modo secuencial, carpeta y rama dan `001` en los dos clones. Con `timestamp` sólo en la rama, las ramas difieren y las carpetas siguen en `001`; con los dos, todo difiere. La rama la crea el guion de la extensión y la carpeta, el agente. La hora del sello es la del reloj local: UTC en el contenedor y UTC−3 en el host.
- **EJ-N14.4:** evidencia `weak` y vuelta a `research`. Sin web: PCI, ASTM D6433, PAVER y HDM-4, de memoria, como lo declara el agente.
- **Sesiones:** cada una tuvo de 0 a 2 órdenes compuestas negadas, y el agente las rehízo. Se pasaron a texto como en la guía 5: rutas relativas y cortes a 400 caracteres.

**Para la presidencia.**
1. **U-N14.1 copia `cuenta.sh` entero (L115).** Cambió el comentario de la línea 5 y la copia del capítulo quedó vieja. No la toqué: el encargo excluye ese capítulo. La hace la 1163.
2. **El usuario del sistema en `RG/`:** las sesiones de assess traen un `ls -la` con el usuario local del sistema. Rige R2 y no lo redacté. Decidir antes de publicar.
3. **Las sesiones de `numeracion/`** nombran la carpeta temporal del agente (`/vm/claude-tmp/…`), dentro de las órdenes que corrió él.
4. **EJ-N14.5, `SALIDA.md` §4:** dice «como propuso quien lo pidió» (decisión 2). No es de esta lista.
5. **La 1163, U-N14.4:** L158 ahora dice que el ejemplo anota al tutor responsable.
6. **EJ-N14.4:** lleva la copia entera del repositorio de EJ-N8.5 sin `.git`, como EJ-N8.8.

**Al cerrar.** Borré `scratchpad/sdd-1350/` y no queda ninguna sesión mía abierta. El contenedor `guias-g8-1350-prep` corrió con `--rm`.

`docker ps --filter name=guias-` (01:2x): `guias-rm-n1226-nav`, `guias-1390-ej412`, `guias-rm-bloques-db-1`, `guias-rm-n59-pruebas-run-555257bcc35e`, `guias-id1-i5-panel-1`, `guias-id1-i5-api-1`, `guias-id1-i5-db-1` y `guias-rm-n59-db-1`. Son ajenos; ninguno es `guias-g8-`.
