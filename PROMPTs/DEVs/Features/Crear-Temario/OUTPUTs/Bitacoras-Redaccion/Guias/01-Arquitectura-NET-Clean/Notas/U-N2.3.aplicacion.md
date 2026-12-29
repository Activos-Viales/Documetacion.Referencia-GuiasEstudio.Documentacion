# U-N2.3 · Aplicación (fase 1145, cap. 19)

2026-12-09. Aplicador (carta 019 §2.5; despacho 1145). Citas de Microsoft releídas hoy en *Applying Migrations* (`updated_at` 2026-08-11); LD releído en `19fa5b9` (L166, `DependencyInjection.cs:L18`).

**Hallazgos (12 de 12 aplicados; ninguno pide corrida):**
1. P1: «De dónde se parte» antes de las órdenes de T-N2.3.1 (la carpeta es el final; estado de partida de `SALIDA.md`) y «Qué deja» remite ahí.
2. P2: fila E4 con «sin pasos a mano» del marco y la cita de «Containers and deployment jobs»; plantilla de T-N2.3.2 con el paso automático.
3. P2: el *bundle* pide runtime salvo `--self-contained`, un sistema operativo y `appsettings.json` si se lee; tres citas y el paso 19. Punto clave ajustado.
4. P2: la carrera de LD limitada a EF anterior a 9 con su cita; el bloqueo, con la línea del paso 19 de EJ-N2.8; y «don't make every application replica…».
5. P2: antipatrón de T-N2.3.3 (borrar en la misma entrega, criterio de esta guía con motivo) y pregunta en la fila de borrado del anexo de T-N2.3.1. La fuente de `DET` no se nombra.
6. P3: anclado a EJ-N2.7, paso 17 (42P01), y dicho que la columna faltante no se corrió; el punto clave y el resumen ya no afirman que EF Core no trae las piezas: SIN VERIFICAR, como la definición. Fuente sumada.
7. P3: el boceto guarda el id de su propia migración (ILUSTRATIVO); la cabecera, en `--` y en `//`.
8. P3: «Spring Boot da la misma recomendación».
9. P3: corte marcado con «…», la línea «La base respondió…» y una frase que dice qué se cortó.
10. P3: «rc» definido antes del diagrama; «Qué es» en dos frases; comentarios de dónde corre cada orden en el bloque de T-N2.3.2.
11. P3: remisión de vuelta a U-N1.10 (EJ-N1.3) con la cita de `DependencyInjection.cs:L18`; fuente sumada.
12. P3: aplicado aquí, porque las notas de escritura son de otro rol: **se retira la decisión 5 de `U-N2.3.escritura.md`**. `Ripio` es el ejemplo inválido (`Caso-De-Estudio.md` L190, L197). No va a la coordinación del caso.

**G4 (lectura crítica, no aprueba ni rechaza):** aplicadas las dos sugerencias. El `ALTER TABLE` a mano va como vecino en el «qué no es» de T-N2.3.1. El de T-N2.3.2 separa `migrations list` (dice qué falta) del script (lo aplica).

**Rechazados:** ninguno. **Pendiente de corrida:** ninguno.

**Caracteres finales (`wc -m`, cortes en los anclas):** apertura 3.189; T-N2.3.1 23.789; T-N2.3.2 13.101; T-N2.3.3 14.630; T-N2.3.4 8.785. Total 63.494 (antes 58.411; M13, sin recorte).

Sin BLOQUEO.
