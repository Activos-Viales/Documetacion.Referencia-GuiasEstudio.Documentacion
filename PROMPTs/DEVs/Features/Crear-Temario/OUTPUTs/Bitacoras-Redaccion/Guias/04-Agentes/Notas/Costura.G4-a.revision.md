Método: revisor de costura (carta 039 §2.2; despacho 1328), fase 1328, grupo G4-a, sin cómputo
Fecha: 2026-12-09 21:0x · Capítulos: U-N11.1 a U-N11.4

# Costura G4-a · revisión

**Veredicto: CONFORME**, con correcciones de forma en `RG/`, que van abajo.

**Remisiones.** No edité nada. Todas las anclas `#t-n11-…` y `#u-n11-…` existen. Las `#mr-…` van al marco con `<!-- etapa 6 -->`. EJ-N11.1, EJ-N11.2, EJ-N12.13 y EJ-N12.14 son «E» externos.

**Pendientes, contra la lista y la nota del ejecutor:**
- U-N11.1 H1 y H11: hechos. Las líneas L284-290, L352-353 y L358-373 son idénticas a `EJ-N12.8/SALIDA.md`.
- U-N11.2 H3: hecho.
  - L107-120 es idéntico a `EJ-N12.11/SALIDA.md`.
  - Las 16 líneas de L519-535 están en `EJ-N12.12/SALIDA.md`; es un tramo recortado con «[…]».
  - L93-100 coincide salvo una línea en blanco.
- U-N11.3 H4: hecho. El árbol de L90-103 coincide con la carpeta. Los «68 caracteres», «PASA (0 errores)» y rc 0 de L418 están en `SALIDA.md`.
- U-N11.4 H1 y H11: hechos. L156-160, L567-569 y L580-721 son idénticos a `RG/`.
- U-N11.4 H4: no se hizo, porque no hay modelo (carta 039).
- U-N11.2 H12 es de la presidencia.

**Marcas de otra fase.** Fase, despacho, presidencia, «pendiente de corrida» y «A CONSTRUIR» aparecen sólo dentro de `<!-- etapa 6 … -->`. Los 9 SIN VERIFICAR que quedan son legítimos y ninguno está en la lista.

**El código contra `RG/`.** Corrí un script sobre todos los bloques: 45 son idénticos a un archivo. Los demás son:
- mermaid;
- plantillas ILUSTRATIVAS;
- código de Lab-Documentos, que no se copia;
- fragmentos con «…» cuyas líneas están todas en `RG/` (U-N11.1 L147-149; U-N11.4 L887-891 y L1324-1328).

**La bitácora en `RG/`.** El `grep` encontró números de turno y el host i9dev, contra la carta 019 §1.5 («Tampoco se nombran hosts ni servidores propios»). En `HEAD` hay 0 casos. **Corregido:**
- L7 de las tres `08-Lab-Documentos/*/SALIDA.md` y L100 de `07-Skill-Del-Caso/SALIDA.md`:
  - «Turno 14xx (i9dev, 2 CPU, 4 GB), cerrado «terminado»» pasa a «El contenedor, con 2 CPU y 4 GB»;
  - «la espera del turno» pasa a «la espera para correr».
- `EJ-N12.8/SALIDA.md` L63: sale «turno 1211».
- `EJ-N12.11` L59 y `EJ-N12.12` L74: la consola está antes, así que «abajo» pasa a «arriba».

Después de corregir, el `grep` de hosts, turnos, fase, presidencia, carta y despacho en `Ejemplos/04-Agentes/` da 0.

**Para el barrido y el cierre.**
- El «0» de G4-b (20:41) es anterior a estas `SALIDA.md`.
- `Ejemplos/README.md` no indexa `08-Lab-Documentos/`.
- El README de EJ-N11.8 conserva el SIN VERIFICAR de `|` y `>`, que no está en la lista.

**Encendido.** Sólo quedan `guias-id1-4b-*`, del grupo INT. De G4-a no queda nada.
