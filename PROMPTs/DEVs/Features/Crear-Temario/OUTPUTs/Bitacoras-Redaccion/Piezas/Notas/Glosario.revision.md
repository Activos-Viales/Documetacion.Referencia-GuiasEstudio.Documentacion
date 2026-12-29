# Anexos/Glosario.md · revisión (fase 1160, unidad 3)

Fecha: 2026-12-09. Voces: especialidad (no escribió), V-EDL, V-NOV. Sin cómputo. Umbral PROPUESTA (PP-2).

**Muestra al azar (despacho, R2).** Diez de las 387 líneas `^- **` (`shuf --random-source=<(yes 1160) -n 10`), contra su sección y el primer uso:
- **Bien, 7:** MVP (U-N1.8 L33), Doble de prueba (T-N1.5.3), bUnit (la definición sale de U-N4.6 L208 y remite bien al dueño, T-N5.5.2), Bloqueo por intentos (U-N3.3 L37), Autorización (T-N3.3.1), Autocommit (U-N2.9 L90) y Arranque en frío (T-N13.2.4).
- **Con problema, 3:** Objeto de valor (hallazgo 1), Bind mount y Agente de código (hallazgo 2).

**Verificado sin hallazgo:**
- **Términos pedidos:** los nueve de `TR-G2` L148 («intermitencia» como «Prueba intermitente») y los seis del README de `03-…` tienen entrada.
- **Términos del caso:** no se repiten.
- **Barrido** (sin bitácora, `ART` L…, hosts ni privados) y la marca «guía 5 sin aprobar» (14 entradas; no consta el cierre de la 1240): bien.

## Hallazgos

1. **P1 · Remisiones a una mención en lugar del tema dueño.** El despacho pide «la remisión al tema que la define en su primer uso». El método tomó la negrita del párrafo «términos de apoyo»; los dueños definen con «**Respuesta: …**» y «Qué no es», sin negrita. Seis casos confirmados:
   - **Objeto de valor** (L315 → T-N4.3.2): la oración misma remite a T-N1.4.1. El dueño es U-N1.4, L48: «Respuesta: con un objeto de valor (*Value Object*)…», con «Qué no es: una entidad».
   - **Orquestar** (L318 → T-N8.0.5): la oración remite a T-N11.2.3, de la guía 4.
   - **Staging** (L416 → T-N13.2.3): la oración dice «lo enseñan T-N13.5.1 y T-N13.5.3». El dueño es T-N13.5.1: «Respuesta: en *staging*, un directorio aparte…», con «Qué no es».
   - **Semilla, de la app** (L394 → T-N13.2.4): el dueño es T-N13.5.2, «Respuesta: la semilla: una versión completa del contenido…».
   - **Tarea** (L425 → T-N7.6.2): la oración remite a T-N7.4.2, que define y trae «Qué no es: … ni una tarea del Plan». El glosario pierde ese «No es».
   - **Diccionario de datos** (L149 → T-N9.2.2, Mapas): lo enseña U-N2.1 (T-N2.1.4, «leer una fila del diccionario de datos»), y así lo dice `MR` §9.

   **Medida:** 19 entradas cuya oración fuente remite a otra sección: Acercamiento, ADO.NET, Agregado, Asistente conversacional, Cadena de conexión, Capa de teselas, Componente Razor, Dependencia, Disparador, Layout, Objeto de valor, Orquestar, Propiedad en la sombra, Proveedor de base de datos, Prueba exploratoria, Reserva, Semilla, Staging y Tarea. Revisé 8; 5 estaban mal y 3 bien (Componente Razor, Dependencia y Agregado). Método: buscar `**término**` en la sección de remisión y un enlace `](#t-n…)` a otro id antes del punto.

   **Dirección:** revisar las 19; si la oración fuente dice «lo enseña(n)» o «([T-…])», remitir allí; como dueño, la primera sección con «Respuesta:» y «Qué no es» en orden de lectura.

2. **P2 · Definiciones que no son la oración del dueño.**
   - **Bind mount** (L62): la entrada dice «el tipo de montaje que sirve para el código; depende de la estructura de carpetas y del sistema del anfitrión…». La segunda parte traduce la cita de Docker del «Qué no es». Falta lo que es, que la sección sí dice: «con un bind mount, que monta una carpeta del anfitrión dentro del contenedor» (U-N6.2 L386).
   - **Agente de código** (L24): la definición sale de U-N8.1 L34 (guía 5), que remite a T-N11.2.1. La entrada remite a T-N11.1.1, que dice «el programa que ejecuta al modelo».

   **Dirección:** tomar la respuesta del dueño. Para «agente de código», fijar el dueño en T-N11.1.1 y pasar a la cohesión la remisión de U-N8.1 a T-N11.2.1.

3. **P2 · «Pendiente de su guía» con una definición que existe** (carta 019 §6). Sondeé 8 de los pendientes, buscando sin negrita («<término> (…)», «<término> es» y «Respuesta:»), y 3 tienen definición:
   - **LINQ:** U-N2.2 L658, T-N2.2.3: «LINQ (la consulta escrita en C# con métodos como `Where` y `Select`, que EF Core traduce a SQL)».
   - **Unidad de trabajo:** U-N1.3 L171, T-N1.3.1: «unidad de trabajo es el objeto que junta lo que un pedido preparó y lo confirma de una vez».
   - **Embedding:** U-N12.4 L336: «Respuesta: comparando embeddings: cada texto se convierte en un vector de números…».

   Dockerfile, healthcheck, CDN, Data Annotations y GUID: no aparecieron. **Dirección:** una segunda pasada con esos tres patrones sobre los 67 pendientes, antes de dejarlos para su guía.

4. **P2 · Falta «Agente» (guía 4).** T-N11.2.1 lo define así: «Respuesta: si lo decide el modelo, que elige qué sigue y cuándo terminó, es un agente; si los pasos los fija el código, no lo es». La entrada «Workflow» (L455) lo usa en su «No es» sin que tenga entrada propia, y el despacho pide «agente» para la línea C (`TR-G5` L398-L401). **Dirección:** una entrada «Agente» → T-N11.2.1, con «No es: el workflow; el agente de código, el programa que lo ejecuta».

5. **P3 · L24 y L201, el historial de los trazados en el texto del lector.** «En la guía 5 se dice "agente", no "asistente"» y «En la guía 5 reemplaza a "porción"» son ajustes de `TR-G5` (§10, MR-1 y MR-5), y el novato no vivió ese cambio. **Dirección:** pasarlos a la forma «No es:». Para funcionalidad: «No es: la porción del compromiso (glosario del caso)». Para agente de código: «No es: el asistente conversacional».

6. **P3 · Largo, para la presidencia.** Son 66.540 caracteres, 2,2 veces el umbral de 30.000. La causa no son los comentarios (6.971), sino las 386 entradas. No se recorta (despacho, regla 13 sin trasladar). **Dirección:** la presidencia decide; esta revisión propone dejarlo entero (el índice por letra alcanza).

## G1, G3, G4

- **G1:** entradas homogéneas, remisión por id con `<!-- etapa 6 -->`; las anclas `jk`, `uv`, `wy` y `terminos-del-caso` existen.
- **G3:** definiciones exactas en 7 de 10; lo débil es la remisión (hallazgo 1).
- **G4:** en los seis casos del hallazgo 1, el novato llega a una sección que no enseña el término.
