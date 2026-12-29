Método: mesa de escritura (carta 019 §2.3; despacho 1148; carta 026 §3)
Fecha-hora: 2026-12-09
Quién: escritura de U-N6.5 (con H-2); voces V-OPS, V-EDM, V-ACA, V-NOV

# U-N6.5 · escritura

**Caracteres (`wc -m`):** apertura 7.553 · T-N6.5.1 34.237 · T-N6.5.2 20.451 · T-N6.5.3 17.910 · T-N6.5.4 20.500 · H-2 2.633 · total 103.284.

**Alarma (026, l. 13):** T-N6.5.1 pasa de 30.000. Motivo: M4 y l. 1 y 3: `compose.yaml`, `.env.example`, `20-cuentas.sh`, `30-esquema.sh`, `generar-esquema.sh` y `THIRD-PARTY-NOTICES.md` (la fila de PostGIS, carta 019 §5) van enteros. Cuatro definiciones. No se recortó. Las otras tres, dentro de 11.000 a 26.000.

**Lo que `PL` no resolvió:**
- `INSTALACION.md` entero dentro de un cerco `~~~markdown`, porque trae cercos ``` adentro.
- H-2 con título del índice de `TR` §2 más «(ficha de hueco)»; forma de `PL` §11.4 y de H-1 (guía 1), con «Qué no es».
- Términos de apoyo para el glosario (no lo edito): servicio, interpolación, healthcheck, socket de Unix, `exec`, respaldo probado.

**V-NOV marcó:**
- «socket», «interpolar», «`-T`», «`exec`», «digest», «BOM»: se definen en su primer uso.
- «¿Por qué 18180 si la plantilla dice 8080?»: las órdenes van con 8080 y cada salida dice que la corrida usó 18180.
- «`$ENVF` y `$RESP` no los conozco» (T-N6.5.3): se definen antes del paso 1.

**Decisiones técnicas (se avisan):**
1. La 3.ª corrida (500 durante 2 min y la «Exception» del arranque) va en el texto como SIN VERIFICAR, junto a la afirmación que limita: la falla no siempre se ve igual.
2. Que el ejemplo de la página de Compose (`pg_isready` sin `-h`) pueda dar «sano» durante la inicialización: inferencia de la documentación de la imagen, SIN VERIFICAR. Corrida propuesta: chequeo sin `-h` con el volumen vacío.
3. `pg_restore --clean` como otra vía: citado, SIN VERIFICAR.
4. HC-9 y la cláusula de E4 (`PA:L205`): la primera parte no trae la modificación del tramo ni la consulta de zona (EJ-N3.16 no tiene esas rutas) ni siembra los tramos de ejemplo. Va en «Lo que esta primera parte no muestra»; es del cierre de ID-1 (1157).
5. Según `FPT:L779-L780`, la guía de instalación es una parte del manual técnico. `INSTALACION.md` §1 dice «no es el manual técnico (cómo está hecho el sistema)»: es compatible, pero conviene que el cierre de ID-1 lo alinee.
6. `restaurar.sh` no se transcribe: sus órdenes van paso por paso, con su salida (l. 11).
7. El ensayo de E4 entre pares va como procedimiento (criterio de esta guía) y como pregunta de la parte 5 de T-N6.5.4. Queda A CONSTRUIR en I5.

**Fuentes web abiertas el 2026-12-09, con cita literal:** startup-order, `compose up` y `down`, workload-spec, interpolation, networking, el modelo de Compose, `HEALTHCHECK` de la referencia del Dockerfile, `pg_isready` y `pg_restore` de PostgreSQL 18, docker-library/docs postgres y la visión general de kubernetes.io. Búsqueda que las encuentra: «compose depends_on service_healthy pg_isready initdb unix socket».
