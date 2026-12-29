Fecha: 2026-12-09 · Quién: mesa de escritura de U-N1.7 (cap. 12, fase 1144) · Voces: V-NET, V-EDM, V-ACA, V-NOV (`TR` §1)

# U-N1.7 · notas de escritura

**Caracteres** (`wc -m`): apertura 2.312; T-N1.7.1 9.815; T-N1.7.2 23.952 (ADR 0001 entero ~5.600; ADR 0002 ~2.600; prueba ~2.100; plantilla ~1.600); T-N1.7.3 14.613. Total 50.692 contra 18.000 de `TR` §3: 2,8 veces. No se recortó (carta 019 §5). Si hay que bajar, primero el ADR 0001 entero (parte 4).

**Lo que `PL` 0.4 no resolvió.**
- Un ADR abierto sin id de ejemplo (P-14): va en la parte 4 de T-N1.7.2 como texto.
- `Plantilla-ADR.md` no existe en `RG/` y nadie fija su ruta: la parte 7 trae su texto completo y dice «mientras el archivo no exista, su texto es éste».
- Escenarios que la unidad no tiene en `ART` (E3 para P-14, E4 para las versiones): quedan en la tabla de la parte 3, no en la cabecera.

**Lo que marcó V-NOV y cómo quedó.** (1) «Reflexión», «licencia dual», «aviso de seguridad (GHSA, CVE)», «alternativa nativa», «costo de salida», «form model» y `curl` se definen en una frase cuando aparecen; van al glosario común junto con ADR, escalón, señal y CPM. (2) La prueba de arquitectura va entera, porque sin leerla no se entiende el paso 4.

**Decisiones técnicas (se avisan).**
- **RPL-1.5, resuelto:** la OSI la lista como aprobada (cita literal). Lo que queda SIN VERIFICAR es si el organismo acepta su obligación de publicar el código de las extensiones aun en el uso interno. Propuesta: errata a `ART` T-N1.7.3 («Si RPL-1.5 es una licencia abierta: SIN VERIFICAR»).
- Las demás licencias de MediatR y AutoMapper se citan de `ARQ` con su fecha (2026-09-18) y su advertencia (L2713); no se volvieron a verificar.
- EJ-N1.9 no se volvió a correr (SDK 10.0.400, imagen sin etiqueta fija); que la base de avisos dé hoy lo mismo, SIN VERIFICAR.
- **P-14:** ADR 0002 «abierta»: dos opciones con su costo (la base pone el autor con `current_user`; sólo escribe la aplicación) y lo que falta (organismo, `PC:L120`; corrida con dos cuentas en T-N2.5.1; permisos). Ninguna se corrió. EJ-N2.11 ya implementa una variante de la opción 1, pero no tiene `SALIDA.md`: no se cita.
- El ADR del panel (K-I.1) queda planteado para el practicante, con el criterio de `ARQ:L2424`; no se escribe resuelto.
- «Deja de valer si», «Pruebas que la sostienen» y el estado «abierta» se toman del ADR 0003 de `LE` (público, `1f02f40`), como criterio de esta guía.
- Fuentes de `LD` por GitHub en `19fa5b9` (`VIS`: público). El Plan, textual con ancla, fuera de «Fuentes». Sin equivalencias Spring/React: no hacen falta.

**R1 y R5.** No hubo búsquedas; se abrieron tres páginas: OSI RPL-1.5, Microsoft Learn *Central Package Management* y PostgreSQL 18 *System Information Functions*. Consultas que las encuentran: «OSI Reciprocal Public License 1.5 approved»; «NuGet Central Package Management Directory.Packages.props»; «PostgreSQL current_user session_user SET ROLE».
