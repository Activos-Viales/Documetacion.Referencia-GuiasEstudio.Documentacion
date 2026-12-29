# U-N3.1 · Revisión (fase 1146, cap. 25)

Fecha: 2026-12-09. Mesa de revisión (carta 019 §2.4; despacho 1146). Voces: revisor .NET/Web que no escribió, V-EDL, V-NOV. G1 y G2 de `PL` §9; G4 como lectura crítica, umbral PROPUESTA (PP-2): no aprueba ni rechaza.

**Contrastado y bien.** Los 8 bloques de código son idénticos a sus archivos en `RG/` (`diff` vacío). Las salidas citadas están en las `SALIDA.md` (traceId, Guid, 72/15/14 de 15, pasos 6 a 11 de EJ-N3.16). Citas abiertas hoy: MS Learn *APIs overview* y *Create web APIs* (literales y fechas coinciden), `TMIN`, `SER`, `ARQ` en `19fa5b9`, `PA:L239`, `CDE` HC-2/HC-3. Ninguna fuente privada. G1: siete partes, siete filas, mermaid válido.

## Hallazgos

1. **P1 · G2 · L150, L379.** EJ-N3.1 figura en la cabecera como AC sin `SALIDA.md` (`Guides/RestAPI/` sigue `??` en LD, confirmado). → Presidencia: construirlo o sacarlo de la cabecera. Mientras tanto la sección no lo da por corrido (no es P0).

2. **P1 · M4 y despacho · L211, L1004.** (a) El despacho pide que el texto explique que EJ-N3.3 nace de unir EJ-N2.14 con la segunda parte de EJ-N2.7 y suma `Bacheos`. L211 sólo nombra las dos migraciones; no dice de dónde vienen `AddInfrastructure`, `Ruta.cs` y `TramoConfiguration`, ni muestra la orden `dotnet ef migrations add Bacheos` (`SALIDA.md` EJ-N3.3, «Qué se corrió»). (b) EJ-N3.16: falta `Application/Lectura/IConsultaDeTramos.cs`, que se escribe a mano, y las dos líneas de registro (`Program.cs` y `DependencyInjection.cs`). L1004 dice que están en la carpeta. → Un párrafo de origen y la orden en EJ-N3.3; en EJ-N3.16, la interfaz completa y las dos líneas.

3. **P1 · M5 y G2 · L550, L564, L1054.** Resultados cuyo único respaldo es la bitácora: «lo midió la revisión de la cadena» (`[Required]` da 400), «observación de la revisión de la cadena» (la trampa del orden) y «lo midió una sonda». Ninguno tiene salida capturada en `RG/`. → L564: «deducido del código» con ancla `AltaDeTramoHandler.cs:L28-L35` y SIN VERIFICAR. L550 y L1054: SIN VERIFICAR o «pendiente de corrida» (una falla provocada más en la `SALIDA.md`). Sin «revisión de la cadena» ni «sonda» en el texto.

4. **P2 · bitácora en el texto del lector · L158, L379, L639, L645, L689, L710.** Aparecen «el temario lo daba como existente», «por la regla del documento de detalle», «queda pendiente de decisión», «el temario pedía también» y «por decisión de quien pidió el material». L639 entrecomilla «según los estándares .NET con DTO y mapeo», que no es literal: `REV:L30` dice «usando controladores segun los standares .net con dto mapeo». → Que la decisión sea de la guía («criterio de esta guía», con el ADR de [T-N1.7.2]). La cita no va entre comillas. L379 y L689 se reducen a «A CONSTRUIR» sin la historia.

5. **P2 · exactitud · L1008-L1015, L789, L1056.** La compuerta fija `"codigo: String"`, pero `TramoResponse.Codigo` es `string?` y la fila E1/C5 dice que puede venir `null`. Un tramo incompleto legítimo la pondría en rojo (deducido; `Cadena.revision-2` n.º 8 pedía declararlo). → Sumarlo a «Lo que la compuerta no ve».

6. **P3 · precisión · L562.** El registro con 23503 no es del pedido `RN12340010` que se muestra. Viene de otro pedido (`RN99990040`, con la API levantada a mano contra la base vacía; `SALIDA.md` EJ-N3.3 L1101-L1107). → Decirlo así.

7. **P3 · L516-L530.** La tabla se presenta como «completa, contra el diccionario», pero le falta la regla «origen no negativa» (`CDE` §4.3), que no se midió. → Agregar la fila SIN VERIFICAR o quitar «completa».

8. **P3 · cita recortada · L654, L657.** `TMIN:L276` sigue: «Y difiere el tipo concreto del cuerpo del `400`: `HttpValidationProblemDetails` … `ValidationProblemDetails`». → Citarla entera (conserva el calificativo). Así la fila del 400 de Minimal APIs gana ancla, aunque siga sin corrida propia.

9. **P3 · DET:L79 («llamar con `curl` o un archivo `.http` y anotar cada código»).** El lector nunca llama a la API fuera de las pruebas. → En T-N3.1.2, levantar la API y hacer el `curl` (como el paso 8 de EJ-N3.3, ya capturado), o un `.http` marcado «pendiente de corrida».

10. **P3 · G2 · L377, L439.** La salida de EJ-N3.2 va sin revisión: la carpeta no tiene commit. → Agregar la revisión de `RG/` cuando la presidencia haga el commit.

11. **P3 · V-NOV.** (a) L543 y L548: la respuesta dice «422 Unprocessable Entity» y la definición dice «Unprocessable Content», sin explicar que son dos nombres del mismo código. (b) L1052: la frase sobre `.Valor` «SIN VERIFICAR en la documentación» confunde al novel. → Pasarla a una nota o simplificarla. (c) L53: «`PUT` A CONSTRUIR (HC-4)» sin remisión a la unidad que lo construye.

12. **P3 · G4, PROPUESTA (PP-2).** Con el concepto oculto se separan mal dos pares. La pregunta de T-N3.1.2 («¿Cómo usa otro programa un caso de uso…?») se contesta con «por HTTP» o «por la API», que es T-N3.1.1. La primera de T-N3.1.3 se contesta con «un código de error», que también es T-N3.1.1. Las preguntas son de `ART` y no se tocan. → Que el «qué no es» nombre ese vecino: el endpoint frente al protocolo, y ProblemDetails frente al código de estado. Lo confirma la prueba de G4 con un lector humano.

**R5:** no aplica (no hay fuente del PO). Páginas abiertas: 2, de MS Learn.
