| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N3 |
| Corrige | — |
| Secciones leídas | Carta 011; pedido 001; folio 002 §1–§5; folio 003; `00-Nucleos-Y-Cohesion.md` §0, §1, N3 en §2, §3, K17 y K19, §5; N3 entero; N10 §3.2, §4–§6; R1 §3 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 y §3.3 (`IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md:L265-L295`); `Rule-Escalas-De-Juicio.md` §3.3 y §3.4 (L105-L147). Base IA.Knowledge.Base @ `4947314` |
| Lo que cargué de ellas | Clase de ancla en todo hallazgo; un `C` sólo funda una pregunta; la ausencia de un término, sólo con E1; lo heredado es `C` hasta abrirlo |

# Refutación de N3 — Web API REST, identidad y autorización

## Índice

1. [Método](#1-método)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Método

Prefijos de `00-Nucleos-Y-Cohesion.md` §0 y de N3 §0. `N3` es `CT/OUTPUTs/Bitacoras/Nucleos/03-Web-API-Identidad-Y-Autorizacion.md`. Abrí 22 anclas y 3 URL oficiales (§3), sin cómputo: sólo `ls`, `grep`, `sed` y `git`.

## 2. Hallazgos

### H-N3.1 — La autorización del panel Blazor no la enseña ningún núcleo · P1 · E2 + E1

- **Ancla.** El Plan: «Autorización siempre en el servidor [8]» (`P:02_PLAN-ANEXOS.md:L255`), y [8] es «Microsoft Learn, autenticación y autorización en Blazor» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L199`). N4 se la delega a N3: «Sólo la vista por nivel; la autorización es de N3» (`CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md:L58`, también L70). N3 la enseña sólo sobre los endpoints de la API: EJ-N3.11 son «Políticas de nivel 1 y 2 sobre los endpoints del tramo y del bacheo» (`N3:L253`). E1: `grep -n -i 'AuthorizeView\|AuthenticationState\|Blazor' N3` da sólo L70, L90, L174 y L250, y ninguna trata la autorización en componentes. `MS-POL` aplica `[Authorize(Policy = "...")]` a «Razor components, pages, and controllers» y avisa que «focuses on Blazor authorization scenarios» (consultada el 2026-12-06).
- **Impacto.** Si K-N1.a decide que el panel usa Application en el proceso, los niveles 1 y 2 del panel, compromiso del practicante C (`P:01_PLAN-CUERPO.md:L277`), quedan sin tema.
- **Dirección.** Agregar en U-N3.4 la aplicación de la misma política en el panel (componentes o caso de uso), con nivel condicionado a K-N1.a, y nombrar la frontera con N4.

### H-N3.2 — «Sistema de identidad de la plataforma = ASP.NET Core Identity» es una inferencia con rótulo E2 · P1 · E1 + E2

- **Ancla.** T-N3.3.3 afirma que lo sostienen `AUTH:L195`, `L217`, `L574` y `STK:L299` (`N3:L175`). Esas líneas son ítems de un inventario de temas («- ASP.NET Core Identity.», «- Identity y administración de usuarios.») y no hablan del Plan. E1: `grep -c -i identity` en `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md` da 0. Ningún ejemplo existente usa Identity: `LE/src/WebBlazor.Login/Services/IdentityService.cs` es una «Identidad de laboratorio: una sola credencial fija», y `JWT/src/RestApiJwt.Auth/Services/UserStore.cs` usa «SOLO la clase de hash, sin ASP.NET Core Identity completo» (L12-L13).
- **Impacto.** El ingreso, que es esencial, sale con una decisión que ninguna fuente toma y que se leería como requisito del Plan.
- **Dirección.** Rotular la equivalencia como interpretación SIN VERIFICAR, anclarla a [8] del Plan o elevarla junto con K-N1.a. Declarar que no hay ejemplo existente de Identity.

### H-N3.3 — El nivel no sigue la regla de N10 §5.4 · P1 · E4 + E2

- **Ancla.** N10 §5.4: es opcional lo que «no lo necesita el Plan ni como prerrequisito», y «Un tema que no se puede ubicar en esta tabla va con "nivel: sin fuente" y lo decide la integración». N3 pone «complementario el esquema JWT de la API, hasta K-N1.a» (`N3:L170`), aunque el Plan no nombra JWT (`grep -c JWT` da 0, `N3:L312`). Pone también «complementario la autorización por recurso (sin fuente en el Plan: nivel por criterio de esta comisión)» (`N3:L186`). N1 resuelve el mismo caso con «Nivel: sin fuente hasta K-N1.a» (`CT/OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md:L232`).
- **Impacto.** Dos núcleos rotulan distinto el mismo condicional, y se piden horas de los Bloques 1 y 2 sin ancla.
- **Dirección.** Rotular «sin fuente hasta K-N1.a» o «opcional», según N10 §5.4, en T-N3.3.2 (JWT), T-N3.4.4, EJ-N3.7 y EJ-N3.12.

### H-N3.4 — Una unidad esencial incluye JWT sin marcarlo · P1 · E2

- **Ancla.** U-N3.2 es «Esencial» (`N3:L154`), pero T-N3.2.2 enseña «El transformer del esquema Bearer y la prueba con token» (`N3:L158`). EJ-N3.4 (`13-openapi-scalar.txt`, `14-scalar.png`) muestra el ejemplo JWT. El esquema Bearer depende de K-N1.a (`N3:L170`, `L278`).
- **Impacto.** JWT entra a lo esencial por el contrato: desborde de F2 sin marca.
- **Dirección.** Partir T-N3.2.2: «declarar la seguridad en el documento» como esencial, y el esquema Bearer con el nivel que dé H-N3.3.

### H-N3.5 — Faltan preguntas guía y metodología en cinco unidades · P1 · E1 + E4

- **Ancla.** N10 §5.2 pide en cada tema «la identificadora de cada concepto y al menos dos guías de producción o evaluación», y su metodología con B y con C. N10 §4, sección 5, pide además la de cierre, «¿cuándo no aplica?». E1, recuento por unidad con `awk` sobre `N3`: sólo U-N3.1 y U-N3.2 tienen «Preguntas guía» o «Pregunta de cierre», y U-N3.5, U-N3.6 y U-N3.7 no tienen «Metodología». «Cuándo no aplica» aparece una sola vez (L143). Son 18 temas (`grep -c '^- \*\*T-N3'`) y 8 preguntas identificadoras (L115-L122). Quedan sin pregunta que los identifique: la política de respaldo, el sistema de identidad, las cuentas separadas y los claims.
- **Impacto.** Q5 queda sin responder en la mayor parte del núcleo, y cada autor inventaría sus preguntas.
- **Dirección.** Completar la ficha de tema de N10 §5.2 en cada T-N3, con identificadora, dos guías y la de cierre, y la metodología de U-N3.5 a U-N3.7.

### H-N3.6 — El ejemplo principal usa la arquitectura que N3 deja como opcional · P2 · E2

- **Ancla.** `REST` §3.1 (L717-L725): «tres proyectos independientes», con `RestApiJwt.Auth` como «Servicio de autenticación». Es el «servicio de autenticación independiente» de `AUTH` §6 (L280), que N3 manda a U-N3.7, opcional, y cuenta en K19 («arquitecturas B y C de autenticación», `N3:L276`). EJ-N3.7 lo asigna a T-N3.3.2 (`N3:L249`) sin aviso.
- **Impacto.** El token se aprende sobre una topología declarada fuera de las 60 h.
- **Dirección.** En EJ-N3.7, decir que la topología es la arquitectura B (opcional) y que del ejemplo se toman sólo el token, los claims y el vencimiento.

### H-N3.7 — Ejemplos con secretos en el código, presentados sin marca · P2 · E1

- **Ancla.** `LE/src/WebBlazor.Login/Services/IdentityService.cs` tiene `IdentificadorAdmitido = "admin"` y `SecretoAdmitido = "admin"` como constantes. `grep` de claves en `JWT/src/*/appsettings.json` da una clave en L11 de Auth y otra en L11 de Api. EJ-N3.8 se presenta como «Ingreso por cookie en Blazor Server» (`N3:L250`), sin aviso. EJ-N3.13 sí lo trata (`REST:L4453` y siguientes). `MS-SEC`: «Never store passwords or other sensitive data in source code or configuration files».
- **Impacto.** El novel copia una credencial fija, contra U-N3.5.
- **Dirección.** Marcar EJ-N3.8 como simplificación de laboratorio y usarlo como «malo» en los criterios de calidad de U-N3.5.

### H-N3.8 — Se agrega una regla de autorización por recurso que nadie pidió · P2 · E2

- **Ancla.** EJ-N3.12: «un analista de un proyecto no modifica tramos de otro» (`N3:L254`). El Plan dice del nivel 3: «Previsto, sin funciones propias (Etapa 2)» (`P:02_PLAN-ANEXOS.md:L251`). La autorización por recurso no tiene fuente en el Plan, y el documento lo reconoce (`N3:L186`).
- **Impacto.** Agregado al objetivo; la solución más chica es el concepto en U-N3.7 (`TAUTH:L194`, L200).
- **Dirección.** Llevar T-N3.4.4 y EJ-N3.12 a opcional o a U-N3.7, o quitar EJ-N3.12 hasta que NI fije una regla con fuente.

### H-N3.9 — El ancla de los niveles 3 y 4 no dice lo que se le atribuye · P2 · E2

- **Ancla.** «complementario niveles 3, 4 y técnico (`L277`, columna de ampliación: "cuentas de técnico y de consulta")» (`N3:L186`). `P:01_PLAN-CUERPO.md:L277` nombra en la ampliación «cuentas de técnico y de consulta», no los niveles 3 y 4. El nivel 3 es de la «Etapa 2» y el 4 tiene «pantalla en ampliación; resto en Etapas 1 y 2» (`P:02_PLAN-ANEXOS.md:L251-L252`).
- **Impacto.** Nivel 3 complementario sin fuente.
- **Dirección.** Anclar cada nivel a L251-L252 y ubicar el nivel 3 como opcional o «sin fuente».

### H-N3.10 — Una cita está en otra línea · P3 · E1

- **Ancla.** «pasa cualquier prueba del camino feliz» (`TAUTH:L198`, en `N3:L84`). `grep -n 'camino feliz'` la ubica en L200; L198 dice «Tres consecuencias de diseño se siguen de esto:».
- **Impacto.** Ancla corrida.
- **Dirección.** Corregir a L200.

### H-N3.11 — El primer desacuerdo se contradice con la tabla de ejemplos · P3 · E2

- **Ancla.** «los dos ejemplos de API existentes con capturas los usan» (`N3:L89`). EJ-N3.2 figura «sin salida registrada» (`N3:L244`), y `JWT/` tiene los dos modelos (`N3:L89`, la misma línea).
- **Impacto.** Premisa falsa en su letra.
- **Dirección.** Reformular la premisa de V-ACA con lo que dicen EJ-N3.1 y EJ-N3.2.

## 3. Anclas verificadas

| # | Ancla en N3 | Comprobación | Resultado |
| --- | --- | --- | --- |
| 1 | `P:01_PLAN-CUERPO.md:L178`, `L179`, `L221`, `L232` | `sed -n` | Coincide |
| 2 | `P:01_PLAN-CUERPO.md:L277` | `sed -n` | Coincide, salvo los niveles 3 y 4 (H-N3.9) |
| 3 | `P:02_PLAN-ANEXOS.md:L239`, `L249-L250`, `L255`, `L259`, `L261-L262` | `grep -n` | Coincide |
| 4 | `P:05_GLOSARIO-Y-REFERENCIAS.md:L199` | `sed -n` | Coincide |
| 5 | `grep -c JWT` en el Plan da 0 | E1 | 0 y 0 |
| 6 | `AuthEndpoints.cs:L14-L17`; `ProductsController.cs:L22`, `L48`; `Program.cs:L34-L35` | `sed -n` | Coincide |
| 7 | 4 líneas con `403` en `11-curl-flujos.txt` | `grep -c` | 4 |
| 8 | `REST:L330`, `L392`, `L419`, `L1076`, `L1282`, `L2170`, `L2218`, `L2999`, `L3040`, `L3165`, `L3210`, `L4450`, `L4452` | `sed -n` | Coincide |
| 9 | `TAUTH:L46`, `L160`, `L194` | `sed -n` | Coincide |
| 10 | `TAUTH:L198` | `grep -n` | **Falla**: la cita está en L200 (H-N3.10) |
| 11 | `TMIN:L38-L40`, `L216`; `TPRU:L169` | `sed -n` | Coincide |
| 12 | `AUTH:L539`, `L569`, `L634-L636`, `L734` | `sed -n` | Coincide |
| 13 | `AUTH:L195`, `L217`, `L574`; `STK:L299` como prueba de Identity | `sed -n`; `grep -c -i identity` en el Plan | **Falla**: son ítems de inventario (H-N3.2) |
| 14 | `LE/src/MovilidadUrbana.ApiWeb/Program.cs:L24`, `L38`, sin `AddAuthentication` | `sed -n`; `grep -c` da 0 | Coincide |
| 15 | `LE/src/WebBlazor.Login/Program.cs:L21-L22` | `sed -n` | Coincide |
| 16 | `IDEA:L108-L110`, `L196`, `L200` | `sed -n` | Coincide |
| 17 | `MS-APIS`, actualizada el 2026-12-03 | Página abierta el 2026-12-06 | Coincide |
| 18 | `MS-POL`, actualizada el 2026-12-02 | Página abierta | Coincide, incluido el fallback `null` |
| 19 | `MS-SEC`, actualizada el 2026-12-04 | Página abierta | Coincide |
| 20 | R6 §3.3 (`R6:L102`); `N8:L384` | `grep -n` | Coincide |
| 21 | LD en `19fa5b9` con `?? Guides/RestAPI/`; LE en `59399ba` | `git log -1`; `git status`; `git ls-files Guides/RestAPI` da 0 | Coincide |
| 22 | Rutas de los ejemplos existentes (EJ-N3.1, 2, 4, 5, 7, 8, 10) y de `TAUTH`, `TMIN`, `TPRU` | `ls` | Existen |

## 4. Lo que revisé y está bien

1. **K17 queda tratada con una compuerta verificable** (`git ls-files` antes de citar como existente); hoy da 0 archivos en `Guides/RestAPI/`. K19 también queda tratada (U-N3.7).
2. **Las tres páginas oficiales dicen lo que N3 les atribuye**, con sus fechas.
3. **La frontera con N2 en E3 está anclada**: QGIS va «por datos: conexión directa a PostGIS» (`P:02_PLAN-ANEXOS.md:L259`).

Sigue: aplicación · aplicador N3
