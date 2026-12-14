# Temario: Ecosistema .NET y Desarrollo SDD con Inteligencia Artificial

## 1. Fundamentos del ecosistema .NET

### 1.1. Plataforma .NET
- Evolución y arquitectura de .NET.
- Runtime, CLR, JIT y Garbage Collector.
- SDK, CLI y herramientas de desarrollo.
- Gestión de soluciones, proyectos y dependencias.
- NuGet: administración, versionado y distribución de bibliotecas.
- Configuración por ambientes: Development, Staging y Production.
- Inyección de dependencias (DI).
- Logging, configuración y manejo de excepciones.

### 1.2. Lenguaje C#
- Programación orientada a objetos.
- Interfaces, abstracciones y polimorfismo.
- Genéricos, delegates y eventos.
- LINQ y expresiones lambda.
- Programación asincrónica: Task, async y await.
- Records, nullable reference types y patrones modernos.
- Serialización JSON.
- Reflection y atributos.

## 2. Arquitectura de software y organización de dependencias

### 2.1. Arquitecturas
- Arquitectura en capas.
- Clean Architecture.
- Arquitectura Hexagonal (Ports and Adapters).
- Domain-Driven Design (DDD).
- Separación de responsabilidades.
- Principio de inversión de dependencias.
- SOLID.
- Modularización y separación de contextos.

### 2.2. Estructuración de soluciones
- Organización de proyectos y ensamblados.
- Capa de dominio (Domain).
- Capa de aplicación (Application).
- Capa de infraestructura (Infrastructure).
- Capa de presentación (Presentation).
- Contratos, interfaces y DTO.
- Repositorios y Unit of Work.
- Mediator y patrones CQRS.
- Gestión de dependencias entre proyectos.

### 2.3. Calidad y mantenibilidad
- Bajo acoplamiento y alta cohesión.
- Reutilización de componentes.
- Gestión de deuda técnica.
- Estrategias de testing.
- Refactorización controlada.
- Documentación técnica y diagramas de arquitectura.

## 3. Desarrollo de servicios y APIs

### 3.1. APIs REST
- Diseño de endpoints y recursos.
- Métodos HTTP y códigos de respuesta.
- Modelado de solicitudes y respuestas.
- Validación de datos.
- Middleware y filtros.
- Versionado de APIs.
- Paginación, filtros y ordenamiento.
- OpenAPI y Swagger.
- Manejo centralizado de errores.
- CORS y políticas de acceso.

### 3.2. GraphQL
- Fundamentos de GraphQL.
- Schemas, Types, Queries y Mutations.
- Resolvers.
- Integración con HotChocolate.
- Autorización y validación.
- Optimización de consultas y DataLoaders.

### 3.3. Seguridad y autenticación
- Autenticación y autorización.
- JWT y Bearer Authentication.
- API Keys.
- OAuth 2.0 y OpenID Connect.
- Identity Server.
- Flujos de autenticación interactivos y no interactivos.
- PKCE.
- Roles, claims y policies.
- Integración de autenticación desde clientes MAUI, Blazor y servicios internos.
- Comunicación entre servicios.
- Administración de credenciales y secretos.

## 4. Persistencia y acceso a datos

### 4.1. Entity Framework Core
- DbContext y entidades.
- Relaciones y navegación.
- Configuración mediante Fluent API.
- Migraciones.
- Generación de scripts SQL de migración.
- Actualización de bases de datos.
- Seed de datos.
- Consultas LINQ.
- Tracking y No Tracking.
- Transacciones y concurrencia.
- Optimización de consultas.

### 4.2. Bases de datos
- SQL Server.
- Modelado relacional.
- Índices y restricciones.
- Stored Procedures.
- Vistas y consultas complejas.
- Estrategias de respaldo y recuperación.
- Versionado del esquema de datos.

### 4.3. Persistencia local
- SQLite.
- Almacenamiento local en dispositivos.
- Sincronización de datos.
- Estrategias Offline First.
- Caché y almacenamiento temporal.

## 5. Desarrollo de aplicaciones cliente

### 5.1. .NET MAUI
- Arquitectura multiplataforma.
- Android, iOS, Windows y macOS.
- XAML y construcción de interfaces.
- MVVM.
- Navegación y administración del estado.
- Consumo de APIs REST y GraphQL.
- Inyección de dependencias.
- Manejo de permisos del dispositivo.
- Cámaras, galerías y captura de imágenes.
- Geolocalización y mapas.
- Catálogos y almacenamiento local.
- SQLite.
- Código específico por plataforma.
- Notificaciones Push.
- Compilación, publicación y firma de aplicaciones.

### 5.2. Blazor
- Blazor Server e Interactive Server.
- Blazor WebAssembly.
- Componentes reutilizables.
- Parámetros y eventos.
- Formularios y validaciones.
- Data Binding.
- Manejo del estado.
- Integración con APIs.
- Autenticación y autorización.
- Ciclo de vida de componentes.

### 5.3. Integración web
- HTML y CSS.
- JavaScript Interop.
- Manipulación del DOM.
- Bibliotecas JavaScript externas.
- Componentes gráficos y visualizaciones.
- Integración con mapas y servicios GIS.
- Diseño responsive.
- Gestión de recursos estáticos.

## 6. Integración de Inteligencia Artificial en .NET

### 6.1. Fundamentos de IA aplicada
- Modelos de lenguaje (LLM).
- Tokens y ventanas de contexto.
- Prompt Engineering.
- Modelos locales y servicios remotos.
- Embeddings.
- Bases de datos vectoriales.
- RAG (Retrieval-Augmented Generation).

### 6.2. Integración técnica
- APIs de proveedores de IA.
- Semantic Kernel.
- Microsoft.Extensions.AI.
- Abstracción de proveedores de modelos.
- Function Calling y Tool Calling.
- Salidas estructuradas.
- Streaming de respuestas.
- Manejo de contexto y memoria.
- Control de costos, latencia y consumo.

### 6.3. Sistemas inteligentes
- Asistentes especializados.
- Agentes autónomos.
- Sistemas multiagente.
- Integración con APIs y servicios internos.
- Acceso controlado a información.
- Evaluación de resultados.
- Trazabilidad de decisiones.

---

# PARTE II — DESARROLLO ASISTIDO POR IA MEDIANTE SDD

## 7. Fundamentos de Spec-Driven Development (SDD)

### 7.1. Conceptos fundamentales
- Qué es SDD (Spec-Driven Development).
- Diferencias entre desarrollo tradicional, desarrollo asistido por IA y desarrollo dirigido por especificaciones.
- La especificación como fuente de verdad del desarrollo.
- Formalización de requerimientos.
- Separación entre intención, especificación, diseño e implementación.
- Trazabilidad entre requerimientos y código.
- Especificaciones verificables.
- Documentación viva.

### 7.2. El ciclo de desarrollo SDD

1. **Definición:** identificación del problema y objetivos.
2. **Requerimientos:** formalización de necesidades y restricciones.
3. **Especificación:** definición de comportamientos esperados.
4. **Diseño:** arquitectura, componentes e interfaces.
5. **Planificación:** división en tareas ejecutables.
6. **Implementación:** generación o modificación del código.
7. **Verificación:** pruebas y validación contra las especificaciones.
8. **Revisión:** análisis de diferencias y correcciones.
9. **Documentación:** actualización del conocimiento del proyecto.

### 7.3. Tipos de especificaciones
- Especificaciones funcionales.
- Especificaciones no funcionales.
- Especificaciones técnicas.
- Especificaciones de arquitectura.
- Especificaciones de datos.
- Especificaciones de interfaces.
- Especificaciones de seguridad.
- Especificaciones de integración.
- Especificaciones de pruebas.

## 8. Ingeniería de especificaciones (Specification Engineering)

### 8.1. Estructuración de una SPEC
- Identificación única.
- Nombre y descripción.
- Objetivo y alcance.
- Contexto del problema.
- Actores involucrados.
- Requerimientos funcionales.
- Reglas de negocio.
- Restricciones.
- Entradas y salidas.
- Casos de uso.
- Criterios de aceptación.
- Escenarios de prueba.
- Dependencias.
- Referencias relacionadas.

### 8.2. Formalización
- Lenguaje natural estructurado.
- Reglas explícitas e inequívocas.
- Ejemplos de comportamiento.
- Escenarios positivos y negativos.
- Precondiciones y postcondiciones.
- Invariantes.
- Matrices de trazabilidad.
- Criterios de completitud.
- Validación de consistencia entre especificaciones.

### 8.3. Gestión de especificaciones
- Identificación y versionado.
- Relación entre SPEC.
- Dependencias entre módulos.
- Historial de modificaciones.
- Control de cambios.
- Detección de especificaciones obsoletas.
- Sincronización entre documentación y código.

## 9. Metodología de trabajo con IA

### 9.1. Principios de trabajo
- La IA como colaborador técnico.
- El desarrollador como responsable de decisiones.
- Especificaciones antes de implementación.
- No asumir requisitos no documentados.
- No inventar interfaces, contratos ni dependencias.
- Respetar las restricciones arquitectónicas.
- Validar antes de modificar.
- Justificar las decisiones técnicas.
- Mantener trazabilidad.

### 9.2. Flujo de trabajo
- Análisis inicial del repositorio.
- Lectura de documentación existente.
- Identificación de arquitectura y dependencias.
- Análisis de impacto de los cambios.
- Elaboración de especificaciones.
- Revisión y aprobación.
- Descomposición en tareas.
- Ejecución controlada.
- Testing y validación.
- Actualización documental.

### 9.3. Modalidades de intervención de la IA
- Modo consulta: responder sin modificar archivos.
- Modo análisis: inspeccionar y diagnosticar.
- Modo diseño: proponer arquitecturas y especificaciones.
- Modo planificación: descomponer trabajos.
- Modo implementación: modificar código.
- Modo verificación: ejecutar pruebas y auditar resultados.
- Modo documentación: actualizar la base de conocimiento.

## 10. Arquitectura y conceptos de agentes de IA

### 10.1. Fundamentos de agentes
- Qué es un agente de IA.
- Diferencia entre modelo, asistente y agente.
- Agente como unidad de ejecución especializada.
- Objetivos y responsabilidades.
- Contexto y memoria.
- Instrucciones y restricciones.
- Herramientas disponibles.
- Entradas y salidas.
- Ciclo de razonamiento y ejecución.
- Planificación y descomposición de tareas.
- Evaluación de resultados.

### 10.2. Componentes de un agente
- Identidad y rol.
- System Prompt e instrucciones.
- Objetivo operativo.
- Contexto de trabajo.
- Conocimiento documental.
- Herramientas y permisos.
- Estado de ejecución.
- Memoria de trabajo.
- Contratos de entrada y salida.
- Criterios de finalización.
- Mecanismos de validación.

### 10.3. Tipos de agentes especializados
- Agente analista de requerimientos.
- Agente arquitecto de software.
- Agente diseñador de especificaciones.
- Agente planificador.
- Agente desarrollador .NET.
- Agente desarrollador MAUI.
- Agente desarrollador Blazor.
- Agente especialista en bases de datos.
- Agente de seguridad.
- Agente de testing.
- Agente auditor de código.
- Agente documental.

### 10.4. Sistemas multiagente
- Coordinador principal.
- Agentes subordinados.
- Delegación de tareas.
- Comunicación entre agentes.
- Intercambio de resultados estructurados.
- Dependencias y secuenciación.
- Revisión cruzada.
- Resolución de conflictos.
- Supervisión humana.
- Control de ejecución y permisos.

## 11. Orquestación y coordinación de agentes

### 11.1. Modelos de coordinación
- Orquestación centralizada.
- Coordinación descentralizada.
- Ejecución secuencial.
- Ejecución paralela.
- Sistemas jerárquicos.
- Sistemas basados en eventos.
- Flujos condicionales.

### 11.2. Gestión de tareas
- Descomposición de objetivos.
- Asignación de responsabilidades.
- Contratos entre agentes.
- Gestión de dependencias.
- Seguimiento del estado.
- Control de resultados.
- Reintentos y recuperación.
- Escalamiento de decisiones.

### 11.3. Herramientas y ecosistema
- GitHub Copilot.
- Claude Code.
- Visual Studio Code.
- Model Context Protocol (MCP).
- Herramientas CLI.
- Subagentes.
- Skills.
- Hooks.
- Servidores de herramientas.
- Integración con repositorios Git.

## 12. Ingeniería de contexto y conocimiento

### 12.1. Context Engineering
- Construcción del contexto adecuado.
- Reducción de información irrelevante.
- Organización de instrucciones.
- Jerarquía de fuentes.
- Reutilización de conocimiento.
- Gestión de ventanas de contexto.
- Prevención de contradicciones.

### 12.2. Base de conocimiento del proyecto
- README principal.
- Documentación de arquitectura.
- Catálogo de especificaciones.
- Reglas del proyecto.
- Parámetros.
- Plantillas.
- Perfiles de agentes.
- Ejemplos de referencia.
- Glosario.
- Índice documental.
- Changelog.

### 12.3. Gobernanza del conocimiento
- Fuente oficial de cada definición.
- Control de versiones.
- Actualización de documentos.
- Registro de decisiones arquitectónicas (ADR).
- Trazabilidad documental.
- Detección de contradicciones.
- Validación de referencias.

## 13. Verificación y control de calidad en SDD

### 13.1. Validación de especificaciones
- Consistencia entre requerimientos.
- Detección de ambigüedades.
- Identificación de requisitos faltantes.
- Validación de criterios de aceptación.
- Análisis de impacto.

### 13.2. Testing asistido por IA
- Unit Testing.
- Integration Testing.
- End-to-End Testing.
- Pruebas de regresión.
- Pruebas de seguridad.
- Generación de casos de prueba.
- Validación de contratos.
- Cobertura de requerimientos.

### 13.3. Auditoría de implementación
- Correspondencia SPEC-código.
- Cumplimiento arquitectónico.
- Detección de código no solicitado.
- Detección de dependencias no autorizadas.
- Análisis de deuda técnica.
- Verificación de documentación.
- Informes de conformidad.

## 14. Integración de SDD con el ciclo de vida del software

### 14.1. Gestión del proyecto
- Backlog de requerimientos.
- Historias de usuario.
- Épicas y funcionalidades.
- Tareas técnicas.
- Priorización.
- Estimación.
- Gestión de versiones.

### 14.2. Integración con Git
- Branches.
- Commits.
- Pull Requests.
- Code Review.
- Versionado de SPEC.
- Relación entre cambios y requerimientos.
- Registro de decisiones.

### 14.3. CI/CD
- Compilación automática.
- Ejecución de pruebas.
- Validación de contratos.
- Análisis estático.
- Auditorías automáticas.
- Generación de artefactos.
- Despliegue controlado.

---

# PARTE III — INTEGRACIÓN DE .NET CON SDD Y AGENTES

## 15. Desarrollo de soluciones .NET mediante SDD

- Definición de arquitectura antes de programar.
- Especificación de proyectos y dependencias.
- Definición de contratos entre capas.
- Formalización de entidades y modelos.
- Especificación de APIs.
- Definición de flujos de autenticación.
- Especificación de persistencia y migraciones.
- Definición de interfaces MAUI y Blazor.
- Integración de servicios externos.
- Pruebas asociadas a especificaciones.

## 16. Agentes especializados en el ecosistema .NET

- Agente arquitecto: define y controla la arquitectura.
- Agente de dominio: modela entidades y reglas de negocio.
- Agente backend: implementa APIs y servicios.
- Agente de persistencia: desarrolla EF Core y SQL.
- Agente frontend: implementa Blazor.
- Agente móvil: desarrolla MAUI.
- Agente de identidad: gestiona autenticación y autorización.
- Agente IA: integra modelos y servicios inteligentes.
- Agente QA: verifica el cumplimiento.
- Agente documental: mantiene el conocimiento técnico.

## 17. Proyecto práctico integrador

Desarrollo de una solución modular .NET 10, utilizando SDD como metodología de trabajo y agentes de IA como unidades especializadas de análisis, diseño, implementación y validación.

### Etapas del proyecto

1. Relevamiento del problema.
2. Elaboración de requerimientos.
3. Generación del catálogo de SPEC.
4. Definición de arquitectura Clean Architecture.
5. Modelado de dominio y persistencia.
6. Diseño de APIs REST y autenticación.
7. Desarrollo del backend.
8. Desarrollo de interfaces Blazor.
9. Desarrollo de aplicación MAUI.
10. Integración de servicios de IA.
11. Implementación del sistema de agentes.
12. Testing y auditoría.
13. Documentación.
14. Automatización del ciclo de integración y despliegue.

### Resultado esperado

Un ecosistema de desarrollo donde:

- Las especificaciones describen qué debe construirse.
- La arquitectura determina cómo se organiza.
- Los agentes ejecutan responsabilidades delimitadas.
- Las herramientas permiten interactuar con el código y el entorno.
- Los mecanismos de validación verifican el cumplimiento.
- La documentación conserva el conocimiento del sistema.
- El desarrollador mantiene el control y la responsabilidad sobre el producto.

---

# 18. Competencias finales

Al completar el recorrido, el desarrollador debería poder:

1. Diseñar soluciones completas utilizando el stack .NET.
2. Construir arquitecturas modulares y mantenibles.
3. Implementar aplicaciones móviles, web y servicios.
4. Integrar mecanismos de identidad y seguridad.
5. Incorporar IA en aplicaciones empresariales.
6. Formalizar requerimientos mediante especificaciones.
7. Organizar proyectos bajo metodología SDD.
8. Diseñar agentes especializados.
9. Coordinar sistemas multiagente.
10. Construir flujos de trabajo asistidos por IA.
11. Auditar y validar implementaciones contra especificaciones.
12. Mantener una base de conocimiento técnica evolutiva.