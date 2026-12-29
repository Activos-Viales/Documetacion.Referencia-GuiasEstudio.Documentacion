# ID-2C · 001 (id2c-i2) · Ejecución (constructor de C, 1158, punto 3)

9/12 20:45 a 21:12. Rige la decisión 2 (b): copia declarada de EJ-N8.9, E1 no se corre.

## Qué se hizo

- **Repo de trabajo (d. 5):** el de i1. Saqué del índice todo salvo `ID-2C-Con-SDD.slnx` y extraje `RG@a9d26fc:Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1` con `git archive`, sin `README.md`, `SALIDA.md`, `sesiones/` ni `matriz/`. Contra i1: 77 archivos nuevos, 12 cambiados, ninguno borrado. Commit `566a44b`, autor Claude.
- **Solución:** `ID-2C-Con-SDD.slnx` suma la carpeta `/specs/001-alta-tramo/` con sus 9 archivos; los 10 proyectos no cambian.
- **Copia en `RG/`:** `C-Con-SDD/` reemplazada por `git archive HEAD` (150 archivos, sin `.git`; `diff -rq`: igual), más `SALIDA-I2.md`. `SALIDA-I1.md` queda.
- **Cotejos sin cómputo:** `diff -rq` contra `a9d26fc` y contra la carpeta de hoy: igual. Proyectos iguales a `EJ-N1.11-Esqueleto.slnx`. Matriz por nombres: 28 criterios, 0 vacíos, con la clase pedida.
- **Secretos, hosts, rutas** (`grep` de tokens, claves privadas, hosts, IP, `/vm_ext`, `/home`): nada. Los valores de desarrollo van rotulados. Sin `.env`.

## Corrida: BLOQUEO, turno 1476

- Pedido a las 20:46:30 (prioritario, 2/4, tarea 189), para compilar `ID-2C-Con-SDD.slnx` y correr las 118 pruebas con PostGIS (compose `-p guias-id2c`, sin puertos publicados).
- **Quedó en cola 20 min** («techo libre 2.3 CPU / 0 GB; carga 21.76 de 24 hilos») (espera de §7). A las 21:06:38 lo cancelé: `infra.turno` 1476 = `cancelado`. **No corrí nada:** ningún contenedor se levantó.
- `SALIDA-I2.md` lo dice, toma el verde de EJ-N8.9 §9 (118 de 118, mismos archivos) y lo marca como deducción, no como corrida.
- **Para la presidencia:** el guion se repite tal cual: `scratchpad/id2c-i2-scripts/correr-i2.sh` (pide su turno; `down -v` y `cerrar_turno` al salir). PdC-6 levanta esta carpeta: si corre, cierra el punto.

## Tiempos, vueltas y defectos (de las notas de la 1153, d. 2)

- **Tiempos de E1 en C** (`Cadena-1` a `Cadena-3`): specify 88 s; clarify 142 + 116 s; plan 395 s; checklist ∥ tasks 85 ∥ 337 s; analyze 209 + 312 s, y 365 s de decisiones; implement 1.340 s (246 vueltas); converge 1, 117 s; implement 2, 147 s; converge 2, 83 s. El cambio de E2: 201 + 109 + 245 + 67 s.
- **Vueltas de converge:** 3 (2 en E1, 1 tras el cambio de E2).
- **Defectos:** SK-2 inventó 4 reglas (SK-3 las corrigió); analyze no convergió (23 y 24 hallazgos); `CS0234` en el 1.er build; T081 (lo vio converge, ninguna prueba); M12 (CA-2.8 en verde).
- **Esta copia:** ~27 min de reloj, 20 de ellos en cola. Defectos propios: 0.

## Al terminar

- `docker ps -a --filter name=guias-id2` y `docker volume ls --filter name=guias-id2`: 0 y 0.
- Sin `bin/` ni `obj/` (no hubo build). **El repo de trabajo queda** para i3 (d. 5: lo borra el último constructor de C).
- Sin commit ni etiqueta en `RG/`. `id2c-i2` es del etiquetador; con la corrida en BLOQUEO, si se etiqueta lo decide la presidencia.
