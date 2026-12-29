# PdC-9 · Preparado (etiqueta preparar)
Inicio 2026-12-22 11:23:07 · Fin 2026-12-22 11:26:41. Sin contenedores. Salidas en notas/salidas/.

## Comprobado
- Clon en /vm/wt/pdc9/repo, push a SIN-PUSH; detached en id1-i5 = e06c32b (01, 03).
- Etiquetas id1-i1..i5 = fd95a76, 09991a8, f8b1f82, 987e043, e06c32b: coinciden (02). SALIDA por etiqueta como dice §1 (11).
- D2: README de id1-i3 e id1-i4 dice «I0, I1 e I2, construidos y corridos», sin secciones de I3/I4 (05).
- D3: README de id1-i5 dice «falla por un defecto propio» (l.5) y «todavía describe I2» (l.22); igual al de origin/main (05, 06).
- D1: en id1-i5 la prueba toma el id de Location (SistemaDesdeCeroTests.cs l.131-154); HC-9 «no aceptada» por HC-9.1 parcial (10, 13).
- Fuentes de §2 y §3: las 3 ADR («aceptada para los ejemplos»), CODEOWNERS de plantilla, PdC-1, ID-3 sistema/README y SALIDA, marco §5 con I6/I7, SALIDA-I5 §3 (04, 12). INSTALACION §8 existe en id1-i5 (07).
- viales.env: 600 y las 9 variables de .env.example (08).

## Órdenes preparadas
/vm/wt/pdc9/notas/ordenes.sh (sin correr): 0) turno 2660 = activo o BLOQUEO; 1) sin imagen tramos-*:ETIQUETA_ID1; A) PdC-1: INTEGRACION_EXTRA="-f limites-integracion.yaml" desde-cero.sh /vm/wt/pdc9/repo id1-i5 /vm/wt/pdc9/cero viales.env -f limites.yaml (esperado rc 0); B) INSTALACION §8 con -p guias-pdc9, limites.yaml al final, COMPOSE_PROJECT_NAME=guias-pdc9 para probar.sh y puertos leídos del archivo sin imprimirlos; probar.sh 96/96; down -v; base nueva; aceptación con limites-integracion.yaml después de integracion.yaml, informe en /vm/wt/pdc9/informe (rc 1 por 4 criterios, 0 en rojo); down -v y borrar imágenes sin -f. A y B en serie, nunca a la vez (SALIDA-I5 §6: dos probar.sh a la vez dieron 95/96).

## Firma: ítems cumplidos sin contenedores
- [x] Ítem 3, D2 y D3 (05, 06).
- [x] Ítem 4, grep de claves en TRASPASO.md: sólo POSTGRES_PASSWORD (nombre) y la propia línea de la firma (09).
- [x] Ítem 5, cada ADR de §2 y cada fuente de §3 abiertas (04, 12).
- [ ] Ítems 1 y 2: piden contenedores (turno 2660).

## Preguntas: 8 (notas/preguntas.md)
2 datos inexactos o viejos (3: 309 = 304 en verde + 5 ignoradas; 4: la corrida citada no es sobre e06c32b, que cambia probar.sh después); 6 faltas de una línea (rutas desde la raíz, ruta del marco, puertos, COMPOSE_PROJECT_NAME, PdC-1 sin aceptación, base unhealthy). 7 resueltas leyendo o probando, 1 sin resolver (4). Unos 23 min.
