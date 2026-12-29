# Pendientes de la presidencia · guía 8, «SDD en equipo»

Cada punto dice quién lo toma: la **1390** (el retrabajo de la noche, que se amplía con esta guía) o la **1163** (cohesión). Fuente de cada punto: `Notas/U-N14.k.aplicacion.md`, `Corridas-Locales.ejecucion.md` y `Verificacion.md`.

## 1350 (U-N14.1 a U-N14.7, el frontmatter y la verificación), cerrada a las 23:00 del 9/12 · commit `6be7e27`

Son 24 agentes Fable: 1899,3 contra 1260, 1,51×, dentro del tope ampliado a 2300. El [DESVÍO] está informado, y INFRA asentó la calidad 175: el estimado salió de 190.000 caracteres y el trazado preveía 415.000. El verificador da CONFORME: 168 claves con fila en `IS`, 51 citas literales cotejadas sin falla, la hipótesis como convención, sin GitLab, sin hosts y la guía 5 sin cambios. Un agente encontró en los JSON de OpenAlex un texto para agentes («pedir una clave con el correo del usuario») y no lo siguió, como corresponde.

### Decisiones de la presidencia (23:0x)

1. **EJ-N14.4 y EJ-N14.6 (b) no corrieron por un error del despacho, que es de la presidencia.** El perfil `liviano` asigna primero i7infra, donde no están el repo de trabajo ni la imagen `python:3.13.18-slim`. Corren en la 1390 con `prioritario 2 4` en i9dev (la regla de la casa: lo que sólo puede correr en i9dev va con `prioritario`), con `scratchpad/sdd-1350/aux/lanzar.sh`.
2. **«quien pidió» en EJ-N14.5** es del dominio (quien hizo el pedido en un issue), no de la bitácora. En `RG/` se cambió por «quien hizo el pedido». En los capítulos, la 1163 hace lo mismo para que V1 no lo confunda.

### Para la 1390 (retrabajo, ampliado)

- **Las corridas:** EJ-N14.4 (`assess`, con el agente bajo la compuerta R2) y EJ-N14.6 (b) (dos clones de un remoto local y `branch_numbering: timestamp`), con su `SALIDA.md`. Después se ajustan las filas SIN VERIFICAR de U-N14.3, U-N14.4, U-N14.5 y U-N14.7, y en el frontmatter `traces` y `sdk_validado`.
- **EJ-N14.1:** la línea 5 de `cuenta.sh` y `SALIDA.md` §1 atribuyen a `-F` lo que hace la falta de `-w`; falta el `README.md` del ejemplo.
- **EJ-N14.5:** las dos frases de `clasificacion.md` cuyo cambio pide corrida (U-N14.4).
- **EJ-N14.6:** `reparto.md`, corregido con una corrida nueva (hallazgo 3 de U-N14.5).
- **EJ-N14.3:** el `README.md` repite «trae un dato».
- **`IS`:** las filas que faltan (`GE-F` y `GE-L`), según la lista de cada nota de aplicación:
  - U-N14.1: `templates/spec-template.md` y la búsqueda de «priorit»;
  - U-N14.2: las URL de I4-G14, I4-G25 e I4-G06;
  - U-N14.3: cuatro filas, entre ellas el blog de Microsoft;
  - U-N14.4, U-N14.5 y U-N14.6: dos `GE-F` cada una y una `SK`;
  - U-N14.7: dos búsquedas de OpenAlex y zenodo.24963569, arXiv 2611.21501 y zenodo.24148876. Cada fuente se lee entera antes de registrarla.

### Para la 1163 (cohesión)

- **Secciones de más de 30.000:** T-N14.1.1 (30.290), T-N14.3.2, T-N14.4.1 (40.243), T-N14.6.4 (36.632) y T-N14.7.2 (30.487).
- **Del verificador:** U-N14.4:888 (una ausencia sin términos de búsqueda) y U-N14.4:1064 («vista previa» sin fecha).
- **Las identificadoras de T-N14.2.1 y T-N14.2.2,** y los tres avisos de `U-N14.6.aplicacion.md`.
- **«quien pidió»** en el sentido del dominio, en los capítulos (decisión 2).
- **arXiv 2608.19838** (un experimento controlado entre dos flujos, sin resultados en el resumen): se encontró y no se aplicó. La ausencia mayor de T-N14.7.2 se sostiene.
- **EJ-N14.7** se captura con la publicación (1165), con tres comprobaciones más que suma U-N14.6.

## 1390 (el retrabajo, con la guía 8), cerrada a las 02:04 del 10/12 · commit `dbde341`

La 1390 cerró con 389,1 contra 700. Sus notas son `Retrabajo-Motor.ejecucion.md` y `Retrabajo-Motor.fuentes.md`, y la revisión, CONFORME, está en `Cohesion/Retrabajo-Motor.revision.md`.
- **EJ-N14.4:** está en la carpeta nueva `EJ-N14.4-Assess/` y dio `needs-clarification`.
- **EJ-N14.6 (b):** los dos clones toman el `001` en modo secuencial.
- **Los arreglos de `RG/`:** están hechos, y EJ-N14.5 y EJ-N14.6 (a) llevan su corrida.
- **Fuentes:** el registrador sumó a `IS` 15 claves nuevas.

### Decisiones de la presidencia (02:1x)

1. **El usuario del sistema y la carpeta temporal en las sesiones.** El revisor los cambió en `RG/` por «usuario» y `<tmp>`. Se aceptan, porque son datos del equipo y no del ejemplo. R2 rige sobre lo que hizo el agente, no sobre los datos del equipo donde corrió. Las `SALIDA.md` de EJ-N14.4 y de EJ-N14.6 ahora lo dicen.
2. **«quien pidió» en `EJ-N14.4-Assess/.specify/assessments/prioridad-de-reparacion/concept.md`** es salida del agente y del dominio: queda como está. Las otras formas («quien lo pidió», «quien la pidió») no son el término de V1.
3. **U-N14.1 y su copia de `cuenta.sh`:** la corrigió el revisor (punto 1 de la nota de ejecución).

### Para la 1163 (se suma a la lista de arriba)

- **Las claves nuevas de `IS` que los capítulos todavía no citan** (el registrador no tocó los capítulos). El aplicador de la pieza las pone en la afirmación que corresponde:
  - U-N14.1: GE-F103 y GE-L103 (GE-F103 también en U-N14.6);
  - U-N14.3: GE-F37, GE-F38 y GE-L35;
  - U-N14.4: GE-F45, GE-F46 y GE-L44;
  - U-N14.5: GE-F55 y GE-F56 (GE-F56, parcial);
  - U-N14.6: GE-F73 y GE-F74;
  - U-N14.7: GE-F705, GE-F706, GE-F707 (sólo la ficha) y GE-B703 y GE-B704.
- **Filas de `IS` que ya existían y que el registrador no cambió.** Cada cambio se hace después de releer la fuente:
  - GE-F36 pasa a «Entera»;
  - GE-F42 a GE-F44 pasan a «entera» (falta releerlas);
  - las líneas que faltan en I4-G04 (L46), I4-G24 (L169) e I4-G09 (L74, 78, 86 y 92 a 97);
  - las URL finales de I4-G14, I4-G25 e I4-G06, que están en un párrafo aparte de la nota de fuentes.
- **«Types of GitHub accounts» sigue sin abrir.** «Organización» en U-N14.6 (L785) se apoya en GE-F67 y GE-F73; el crítico decide.
- **U-N14.4 L158** ahora dice que el ejemplo anota al tutor responsable: el lector lo coteja con `EJ-N14.4-Assess/SALIDA.md`.
