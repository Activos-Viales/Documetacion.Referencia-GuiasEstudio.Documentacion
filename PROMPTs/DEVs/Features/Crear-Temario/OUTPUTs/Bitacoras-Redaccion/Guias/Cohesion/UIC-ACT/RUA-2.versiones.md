# RUA-2 · Grupo versiones (1918, completa la 1712)

Vie 18/12/2026, 13:15 a 13:25. Despacho: `RUA-1-Lectura.md` §7, sólo EJ-N13.3 («el recuento cambia: el incompatible pasa a 3.0.0»). Versión `v0.2.0` (`252f9ca`) con `git archive` del clon del workspace (intacto: `status` vacío). Rama de RG: `construccion/2.2`. **HECHO.**

## Turnos y nombres fijos (antes de correr)

- **Turno 2308** (`pedir_turno_perfil`, prioritario, i9dev, 2 CPU / 4 GB, 45 min, «1918 versiones: EJ-N13.3 paso 1…»): `contenedor.sh` con la publicación del guion. Cerrado «terminado».
- **Turno 2309** (`correr-con-turno.sh`, 2/4, 0,5 h): el recorrido. Cerrado por el script («terminado»).
- Volúmenes `guias-rua-versiones-nuget` y `-home`; contenedores `guias-rua-versiones-publicar` y `-recorrido` (`--rm`). Sin redes ni imágenes propias; `playwright-core` en carpeta propia (sin `fc-npm`). Sin `-d`. Carpeta `scratchpad/rua-versiones/` (quedan sólo los registros en `reg/`).
- Feed local: no hizo falta (el contenido se compila desde `Demo/src`, sólo `ProjectReference`).

## Puntos

| Punto | Estado |
|---|---|
| Publicación v1, v2 y `sl` | hecho, rc 0: «0 Advertencia(s) / 0 Errores» tres veces; `sl` (1.2.0 sin «Listo») es nueva en la 0.2.0 |
| Recuento | hecho, rc 0: «108 comprobaciones OK, 0 fallas» (antes 97) |
| Puente que activa | hecho: «OK    v1: Inicio muestra puente 2.0.0» y «OK    sobre JSON-RPC 2.0 con v=2.0.0 e id»; declaración `>=2.0.0 <3.0.0` |
| Incompatible 3.0.0 | hecho: «OK    Puente 3.0.0: el contenido dice que no es compatible» y «OK    Puente incompatible: NO avisa Listo (P2: rollback por marca)». Coincide con §7 y con el aviso |
| Rojo provocado | NO VA: el ejemplo no tiene uno (sale 1 sólo si falla una comprobación) |
| GitHub Packages | no probado (G7-1) |

Nada distinto de §7 ni del aviso.

## Versiones

SDK 10.0.400 en `fc-demo-build:f327f6144f9b` (id `46289915b34c`; huella de `v0.2.0` = `f327f6144f9b`, sólo usada). Playwright `v1.62.1-noble@sha256:dcc5531e…`, `playwright-core` 1.62.1. Plantilla: no aplica (el ejemplo corre el `Demo/` del framework, no una app de la plantilla).

## Archivos de RG que cambié

- `Ejemplos/07-Movil/EJ-N13.3-Contenido-Navegador/SALIDA.md`: §10 nueva al final, con su entrada en el índice, órdenes, «Diferencias entre la corrida y las órdenes del lector» (marcadores `<volumen>` y `<contenedor>` declarados) y la salida completa. Lo anterior, intacto (`diff`: 0 líneas quitadas). Grep de turno, host, scratchpad, usuario e IP en el archivo: 0.

Para la 1714 (no tocado): el `README.md` del ejemplo sigue con `v0.1.3`/97; las capturas se llaman ahora `contenido-navegador-NN-…` (28) y las de `capturas/` siguen siendo las de `v0.1.3`.

## Para UICascaron

Sigue de la 0.1.3 (§6 del ejemplo): `Developer-Guide.md:L406` dice «76 de 76 comprobaciones en E03» y `Demo/README.md:L163` «40 comprobaciones»; el recorrido de `v0.2.0` hace 108.

## Docker (prefijo `guias-rua-versiones`)

Antes: vacío. Tras las corridas: los dos volúmenes. Después de `docker volume rm`: vacío. `diff antes después`: vacía (rc 0).
