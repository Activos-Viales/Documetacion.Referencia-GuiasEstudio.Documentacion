Método: mesa de escritura del capítulo (carta 019 §2.3; despacho 1146), voces V-NET, V-WEB, V-EDM, V-ACA, V-NOV
Fecha-hora: 2026-12-09 · Quién: escritura de U-N4.6 (cap. 38)

# U-N4.6 · Escritura

**Caracteres (`wc -m`):** apertura 2.173; T-N4.6.1 24.382 (6.380 en bloques de código y salidas); archivo 26.555. TR §3 estimaba 6.000: 4,1×, más que el 1,6–1,9× de la 1143. Lo explican el código completo (M4: módulo y página), cuatro extractos de salida y tres conceptos en la parte 2. No se recortó (carta 019 §5).

**Lo que `PL` no resolvió.**
1. Escenarios «puente a N9» (`ART:L848`) sin E: la cabecera dice «puente a N9 (I6, E3)», con `MR` §5 (orden U-N9.3 → U-N4.6 → U-N9.4), y la parte 3 junta E6 y E7.
2. Un E\* que el ejecutor construyó sobre la cadena, con la fuente existente aparte: la parte 4 suma el campo «De dónde sale la forma» (TusDemo por revisión) a los seis campos.
3. Las pruebas son de bUnit, tema de la guía 2: no se transcriben. Se nombra la carpeta, se muestra la salida y se remite a T-N5.5.2. Con M4, el lector no las escribe en este tema.

**Lo que marcó V-NOV y cómo quedó.**
- «Prerender», «interop», `localStorage`: definidos en la parte 2; van al glosario común con «módulo JS», «doble de prueba» y «mapa de importación».
- «¿Por qué no aparece el módulo en el HTML si sí aparece?»: se aclara que el nombre está en el `importmap` y que ningún `<script>` lo carga.
- «¿Por qué los botones arrancan apagados?»: un párrafo después del código.
- JavaScript básico: «se da por sabido», deuda del temario (ninguna unidad lo enseña).
- Equivalencia con React: `useEffect` y su limpieza, con cita de react.dev. No hay equivalencia con Spring.

**Decisiones técnicas (se avisan).**
1. La página del ejemplo no usa el sistema de diseño V2 (`PL` §8). Se declara en la parte 4 y se remite a U-N4.9 (EJ-N4.19). Si la presidencia lo pide en V2, EJ-N4.18 se rehace sobre EJ-N4.19: pendiente de corrida.
2. La función global de contraste (`guardarTramo`) va ILUSTRATIVO, con la cita literal de `MS-JS` («pollutes the client with a global function»). El contraste del núcleo sale de una fuente privada y no se usó.
3. `RN99990010`, que usan las pruebas, no está en el conjunto de ejemplo de `Caso-De-Estudio.md` §3.1 (que sí da 0020, 0030 y, por HC-2, 0040). El README dice lo contrario. Va ILUSTRATIVO en el texto, y lo anoto para la revisión: conviene cambiarlo por `RN99990020` en las pruebas, lo que pide una corrida.
4. La liberación en WebAssembly (sin circuito) se apoya en `MS-JS` L533 de la página: «no Blazor-SignalR circuit … to lose».
5. Las citas de `MS-JS` se volvieron a abrir el 2026-12-09, en la vista 10.0 (`updated_at` 2026-12-02); las del identificador `window` están en el bloque `aspnetcore-10.0`.

**Pendiente de corrida:** el recorrido en el navegador (Red, Almacenamiento, recarga), que queda SIN VERIFICAR en la parte 4 y en la lista de verificación. La revisión de RG la fija el commit de la presidencia.

