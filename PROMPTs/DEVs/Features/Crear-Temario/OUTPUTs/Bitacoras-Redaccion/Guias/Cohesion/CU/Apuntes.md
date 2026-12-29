# Apuntes de Lab-Documentos: caso de uso → capas (dom 20/12/2026)

Raíz: `LAB/Lab-Documentos/Lab-Documentos/Guides/`. R = redactar; L = leer y aplicar.

**Dot-NET-Arquitectura-Guide.md**
| Sección | Criterio, cita | Arista |
|---|---|---|
| §4.2 | Frase → pieza → capa: «Command y Handler son la firma y el cuerpo de un método» | L |
| §4.10 | Use case Cockburn con Actor, Precondition, garantías y Extensions: «Cada extensión dice entre paréntesis qué objeto hace cumplir la regla» | R y L |
| §3.2 | Cuatro preguntas; la 2: si se cumple «llegue por donde llegue el dato» va en `Domain`, si no «es un paso de un Use Case» | L |
| §3.6 | La regla vive «en el objeto que conoce los datos que la regla necesita» | L |

**Dot-NET-Arquiectura-Interactive-Guide.md**
| Sección | Criterio, cita | Arista |
|---|---|---|
| §2.3–2.4 | `Application` nace de reglas sin dueño: «hay reglas que no caben en ningún objeto del dominio»; tabla «¿Cruza el HTTP?» | L |
| D-4 | RN/DR/AL y su lugar: restricción → «métodos que cambian estado; fábricas», alcance → «ningún lado» | R y L |
| D-5 | El orden reglas–código: Estancia como raíz «vino de intentar ubicar una regla» | R |

**Mis-Notas.md** (`…/Interactive-Activities/Mis-Apuntes-Borradores/`)
| Sección | Criterio, cita | Arista |
|---|---|---|
| §1–2 | Términos, actos, reglas; ocho cosas por frase: «El 5 te dice si la regla es invariante o precondición» | R |
| §3 | «¿podés describir un intento que el sistema rechaza?» | R |
| §4 | «¿Quién tiene los datos para decidirla?… terminan fuera del modelo» | R y L |
| §7 | «No decidas dónde vive en el código»: va después | R |

**AG-02-analista-funcional.md** (`IA/references/agentes-especialidades/`)
| Sección | Criterio, cita | Arista |
|---|---|---|
| §6.1 | Plantilla CU con criterios Given/When/Then | R |
| §5.2 | P5: «¿restricción del dominio o decisión de implementación?» | R |
| §5.3, §6.1-10 | Trazabilidad: CU → «Necesidad de negocio NB-XX», RN y «Componente arquitectónico» | R |

No mapea ninguna parte a Application, Domain o Infrastructure.

**Historia:** ninguno usa «historia de usuario». Lo más parecido es el pedido en una frase de §4.2 («tengo un producto y quiero venderlo») y la NB-XX de AG-02. **Actor:** ninguno dice dónde termina en el código.

## El criterio que surge
- **Historia de origen** → no va al código; se traza (CU → NB, AG-02 §5.3). Lo que dice la frase da las piezas (§4.2).
- **Actor** → [no escrito]. Lo más cercano: el Command responde «¿Qué pide quien pide, y con qué datos?» (§4.2).
- **Nombre** → Command y Handler, en `Application` (§4.2: `RegistrarPedidoCommand`).
- **Precondición** → método de la acción en la Entity, no en su creación (§3.2, pregunta 3). Se nota porque el objeto «nace» sin cumplirla (Mis-Notas §4).
- **Flujo principal** → cuerpo del `Handle`: pasos en orden. «Busca…» y «guarda» son Repository (interfaz en `Domain`, implementación en `Infrastructure`).
- **Extensión** → `DomainException` de la Entity que la extensión nombra entre paréntesis. Si nadie tiene los datos, la decide el Handler (2a; LaEstancia RN-09/10/14). La WebAPI la pasa a 400/404/409 (§5.6).
- **Regla** → pasa la prueba del papel y vale por cualquier vía: Entity o Value Object. Si no la pasa: Infrastructure, WebAPI o cliente (§3.2). Las derivaciones van en métodos de cálculo; el alcance no va al código (D-4).
- **Garantía** → mínima: si se rechaza, no se guarda nada; de éxito: el Handler confirma una vez con `IUnitOfWork` (§4.10–4.11) y devuelve el resultado.
