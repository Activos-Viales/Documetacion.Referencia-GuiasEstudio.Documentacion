# Documentación de la construcción de las guías de estudio

Documentación pública de la construcción de las guías de estudio y los ejemplos de Activos-Viales.

## Qué contiene

- [`PROMPTs/DEVs/Features/Crear-Temario/`](PROMPTs/DEVs/Features/Crear-Temario/): los pedidos que guiaron la construcción (`Establecer-Planificacion-Y-Temario.md` y `Redaccion-Guias-Y-Ejemplos.md`) y sus carpetas:
  - [`INPUTs/`](PROMPTs/DEVs/Features/Crear-Temario/INPUTs/): los temarios de partida de las guías (contenedores, SDD en .NET, autenticación en Web API, arquitectura en .NET, el stack .NET y los demás), las fuentes, los fundamentos del proyecto y las imágenes de partida. En [`INPUTs/TMP/`](PROMPTs/DEVs/Features/Crear-Temario/INPUTs/TMP/) está el plan inicial: la base documental y los ejemplos existentes, los temarios tentativos y la temática del ejemplo.
  - [`ARTIFACTs/`](PROMPTs/DEVs/Features/Crear-Temario/ARTIFACTs/): el temario con la descripción del contenido y las metodologías, y sus temas.
  - [`OUTPUTs/`](PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/): el trabajo de la mesa que construyó las guías: el plan de desarrollo, las bitácoras de redacción (notas, revisiones, decisiones y diferencias por versión), los expedientes con sus actuaciones, las láminas con sus generadores y sus notas, los verificadores y las notas de avance.
- [`PROMPTs/Indexado/`](PROMPTs/Indexado/): las indicaciones para indexar el material.
- [`Mis-Devoluciones/`](Mis-Devoluciones/): las devoluciones del responsable del producto al trabajo de la mesa: el plan de desarrollo, las respuestas a las consultas y la discusión sobre SDD.

Antes de cada publicación se corre un barrido de secretos, de accesos a la infraestructura y de datos de terceros. Un dato privado de un tercero no se publica: se cita como `REF-NNNN` y el dato queda en el repositorio privado de respaldo.

## Qué no contiene

- Las guías y los ejemplos terminados, con sus láminas, se publican en el repositorio de las guías de la organización.
- Las imágenes que generan los agentes en `OUTPUTs/` (renders, recortes y capturas) son material de trabajo. Quedan en el respaldo privado y el `.gitignore` las deja afuera. Se publican sólo las que cita un documento.
