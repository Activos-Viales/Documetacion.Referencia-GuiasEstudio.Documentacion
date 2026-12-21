# Arquitecturas de Software y Gestión de Dependencias en .NET

## 1. Fundamentos de arquitectura de software

### 1.1. Conceptos fundamentales
- Arquitectura de software: definición, objetivos y responsabilidades.
- Diseño arquitectónico frente a diseño de implementación.
- Separación de responsabilidades (Separation of Concerns).
- Acoplamiento y cohesión.
- Modularidad y encapsulamiento.
- Abstracción y contratos.
- Dependencias explícitas e implícitas.
- Límites y fronteras entre componentes.
- Escalabilidad, mantenibilidad y extensibilidad.
- Principios de diseño evolutivo.

### 1.2. Principios SOLID
- Single Responsibility Principle (SRP).
- Open/Closed Principle (OCP).
- Liskov Substitution Principle (LSP).
- Interface Segregation Principle (ISP).
- Dependency Inversion Principle (DIP).

### 1.3. Principios complementarios
- DRY (Don't Repeat Yourself).
- KISS (Keep It Simple).
- YAGNI (You Aren't Gonna Need It).
- Composition over Inheritance.
- Tell, Don't Ask.
- Law of Demeter.
- Explicit Dependencies.
- Fail Fast.

---

## 2. Arquitecturas basadas en inversión y dirección de dependencias

### 2.1. Arquitectura Clean Architecture

- Concepto y objetivos.
- Independencia del framework.
- Independencia de la interfaz de usuario.
- Independencia de la infraestructura.
- Independencia de la base de datos.
- Independencia de proveedores externos.
- Regla de dependencia (Dependency Rule).
- Separación entre políticas de negocio y mecanismos técnicos.

**Capas principales:**

1. Domain / Entities:
   - Entidades.
   - Value Objects.
   - Reglas de negocio.
   - Invariantes.
   - Eventos de dominio.

2. Application / Use Cases:
   - Casos de uso.
   - Servicios de aplicación.
   - Interfaces y contratos.
   - DTO.
   - Validaciones.
   - Orquestación de operaciones.

3. Infrastructure:
   - Entity Framework Core.
   - Repositorios.
   - Persistencia.
   - Servicios externos.
   - Implementaciones técnicas.
   - Integraciones.

4. Presentation:
   - API REST.
   - GraphQL.
   - Blazor.
   - .NET MAUI.
   - Controladores y endpoints.

**Temas de profundización:**
- Flujo de ejecución entre capas.
- Inversión de dependencias.
- Interfaces definidas desde el núcleo.
- Inyección de dependencias.
- Adaptadores de infraestructura.
- Manejo de excepciones.
- Validación de reglas de negocio.
- Testing por capas.

### 2.2. Arquitectura Hexagonal (Ports and Adapters)

- Concepto de arquitectura hexagonal.
- Dominio y aplicación como núcleo.
- Puertos de entrada (Driving Ports).
- Puertos de salida (Driven Ports).
- Adaptadores de entrada.
- Adaptadores de salida.
- Contratos e interfaces.
- Independencia de tecnologías externas.
- Intercambiabilidad de implementaciones.
- Comunicación entre adaptadores y núcleo.

**Implementaciones en .NET:**
- API REST como adaptador de entrada.
- GraphQL como adaptador de entrada.
- Blazor como adaptador de entrada.
- MAUI como adaptador de entrada.
- EF Core como adaptador de salida.
- SQL Server como mecanismo de persistencia.
- Servicios HTTP externos como adaptadores de salida.
- Proveedores de autenticación como adaptadores.

### 2.3. Arquitectura Onion (Cebolla)

- Organización concéntrica de responsabilidades.
- Dominio en el centro.
- Servicios de dominio.
- Servicios de aplicación.
- Interfaces de infraestructura.
- Implementaciones externas.
- Dirección de dependencias hacia el núcleo.
- Comparación con Clean Architecture.
- Comparación con Hexagonal Architecture.

### 2.4. Dependency Inversion y Dependency Injection

- Diferencia entre inversión de dependencias e inyección de dependencias.
- Dependency Inversion Principle.
- IoC (Inversion of Control).
- Contenedor de dependencias de .NET.
- Registro de servicios.
- Resolución de dependencias.
- Constructor Injection.
- Factory Pattern.
- Decorator Pattern.
- Adapter Pattern.
- Strategy Pattern.

**Ciclo de vida de servicios:**
- Singleton.
- Scoped.
- Transient.
- Alcances y disposiciones.
- Dependencias cautivas.
- Inyección de dependencias en aplicaciones web, Blazor y MAUI.

---

## 3. Otros estilos y patrones arquitectónicos

### 3.1. Arquitectura por capas (Layered Architecture)

- Presentación.
- Aplicación.
- Negocio.
- Acceso a datos.
- Dependencias entre capas.
- Arquitectura tradicional frente a arquitecturas con inversión de dependencias.
- Ventajas y limitaciones.

### 3.2. Vertical Slice Architecture

- Organización por funcionalidades.
- Separación por casos de uso.
- Encapsulamiento de funcionalidades.
- Reducción de dependencias compartidas.
- Organización de comandos, consultas y validaciones.
- Integración con MediatR o mecanismos propios.
- Aplicación en APIs REST y sistemas modulares.

### 3.3. Modular Monolith

- Concepto de monolito modular.
- Módulos funcionales independientes.
- Límites entre módulos.
- Contratos de comunicación.
- Persistencia compartida o aislada.
- Integración entre módulos.
- Modularidad sin distribución física.
- Ventajas frente a microservicios.
- Estrategias de evolución hacia servicios independientes.

### 3.4. Microservicios

- Arquitectura distribuida.
- Servicios autónomos.
- Bounded Context.
- Bases de datos por servicio.
- Comunicación sincrónica y asincrónica.
- REST, gRPC y mensajería.
- Event-driven architecture.
- API Gateway.
- Service Discovery.
- Consistencia eventual.
- Resiliencia y tolerancia a fallos.
- Observabilidad distribuida.

### 3.5. Event-Driven Architecture

- Eventos de dominio.
- Eventos de integración.
- Publicación y suscripción.
- Message Brokers.
- Event Bus.
- Comunicación desacoplada.
- Procesamiento asincrónico.
- Idempotencia.
- Reintentos y Dead Letter Queues.

### 3.6. CQRS (Command Query Responsibility Segregation)

- Separación de operaciones de lectura y escritura.
- Commands.
- Queries.
- Handlers.
- Modelos de lectura.
- Modelos de escritura.
- Integración con Vertical Slice.
- Integración con Domain-Driven Design.
- CQRS simple frente a CQRS distribuido.

---

## 4. Domain-Driven Design (DDD)

### 4.1. Fundamentos
- Dominio y subdominios.
- Lenguaje ubicuo (Ubiquitous Language).
- Modelo de dominio.
- Contextos delimitados (Bounded Contexts).
- Context Map.

### 4.2. Elementos tácticos
- Entities.
- Value Objects.
- Aggregates.
- Aggregate Roots.
- Domain Services.
- Domain Events.
- Repositories.
- Factories.
- Invariantes y consistencia transaccional.

### 4.3. Integración con .NET
- Modelado de entidades con C#.
- Encapsulamiento de reglas de negocio.
- EF Core y persistencia de agregados.
- Configuraciones Fluent API.
- Value Converters.
- Domain Events y notificaciones.
- Integración con Application Layer.
- DDD y Clean Architecture.

---

## 5. Implementación arquitectónica en el ecosistema .NET

### 5.1. Organización de soluciones y proyectos

- Soluciones `.sln` y estructura de proyectos `.csproj`.
- Separación por responsabilidades.
- Referencias entre proyectos.
- Dependencias NuGet.
- Gestión de versiones.
- Central Package Management.
- Configuración de proyectos compartidos.
- Bibliotecas de contratos.
- Bibliotecas reutilizables.
- Configuración de compilación.

### 5.2. Propuesta de estructura de referencia

```text
MySolution/
│
├── src/
│   ├── MyApp.Domain/
│   │   ├── Entities/
│   │   ├── ValueObjects/
│   │   ├── Aggregates/
│   │   ├── Events/
│   │   ├── Services/
│   │   └── Exceptions/
│   │
│   ├── MyApp.Application/
│   │   ├── Abstractions/
│   │   ├── Features/
│   │   │   ├── Users/
│   │   │   │   ├── Commands/
│   │   │   │   ├── Queries/
│   │   │   │   └── DTOs/
│   │   ├── Behaviors/
│   │   ├── Validators/
│   │   └── DependencyInjection.cs
│   │
│   ├── MyApp.Infrastructure/
│   │   ├── Persistence/
│   │   ├── Repositories/
│   │   ├── ExternalServices/
│   │   ├── Authentication/
│   │   └── DependencyInjection.cs
│   │
│   ├── MyApp.Api/
│   │   ├── Controllers/
│   │   ├── Endpoints/
│   │   ├── Middleware/
│   │   └── Program.cs
│   │
│   └── MyApp.Shared/
│       ├── Contracts/
│       ├── Constants/
│       └── Extensions/
│
└── tests/
    ├── MyApp.Domain.Tests/
    ├── MyApp.Application.Tests/
    ├── MyApp.Infrastructure.Tests/
    └── MyApp.Architecture.Tests/
```

### 5.3. Integración con .NET 10

- Hosting y Generic Host.
- ASP.NET Core.
- Minimal APIs.
- Controllers.
- Middleware.
- Endpoint Routing.
- Dependency Injection nativa.
- Configuration y Options Pattern.
- Logging y Diagnostics.
- HttpClientFactory.
- Background Services.
- Health Checks.
- OpenAPI.
- Gestión de errores con ProblemDetails.

### 5.4. Entity Framework Core

- DbContext y configuración.
- Separación entre dominio y persistencia.
- Repositorios y Unit of Work.
- Migraciones.
- Generación de scripts SQL.
- Mapeo de entidades.
- Relaciones y agregados.
- Consultas y proyecciones.
- Transacciones.
- Concurrencia.
- Auditoría.
- Interceptores.
- Repository Pattern frente al uso directo de DbContext.

### 5.5. Interfaces de usuario y adaptadores

- Blazor Web App.
- Blazor Interactive Server.
- Blazor WebAssembly.
- Blazor Interactive Server frente a Blazor WebAssembly: dónde corre cada uno y cómo llega a los datos (EF Core en el servidor; desde el navegador, por la API).
