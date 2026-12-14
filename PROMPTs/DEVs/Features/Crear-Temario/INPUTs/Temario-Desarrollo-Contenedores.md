# Módulo: Contenedores y entornos de desarrollo en el ecosistema .NET

## 1. Fundamentos de contenedorización

### 1.1. Conceptos fundamentales
- Virtualización tradicional vs. contenedorización.
- Máquinas virtuales vs. contenedores.
- Arquitectura de contenedores.
- Kernel compartido y aislamiento de procesos.
- Imágenes, contenedores, capas y sistemas de archivos.
- Persistencia de datos y almacenamiento efímero.
- Ventajas, limitaciones y casos de uso.

### 1.2. Ecosistema tecnológico
- Docker Engine.
- Docker CLI.
- Docker Desktop.
- Docker Hub y registros privados.
- OCI (Open Container Initiative).
- Containerd y runtimes.
- Alternativas: Podman.

## 2. Docker aplicado a .NET

### 2.1. Preparación del entorno
- Instalación y configuración de Docker.
- Integración con Visual Studio y Visual Studio Code.
- Docker en Linux, Windows y macOS.
- Compatibilidad entre arquitecturas x64 y ARM64.
- Integración con proyectos .NET 10.

### 2.2. Dockerfile
- Estructura y sintaxis.
- Instrucciones FROM, WORKDIR, COPY, RUN y ENTRYPOINT.
- Variables de entorno mediante ENV.
- Exposición de puertos mediante EXPOSE.
- Argumentos de construcción mediante ARG.
- Gestión de usuarios y permisos.
- Optimización de imágenes.
- Uso de imágenes oficiales de .NET.

### 2.3. Construcción de imágenes .NET
- SDK Image vs. ASP.NET Runtime Image.
- Runtime Image vs. ASP.NET Image.
- Compilación y publicación de aplicaciones.
- Publicación independiente (self-contained).
- Aplicaciones dependientes del runtime.
- Configuración de puertos y endpoints.
- Configuración por ambientes: Development, Staging y Production.

### 2.4. Multi-stage builds
- Separación entre compilación y ejecución.
- Restauración de dependencias NuGet.
- Compilación y publicación dentro del contenedor.
- Reducción del tamaño final de las imágenes.
- Reutilización de capas y caché.
- Optimización de tiempos de construcción.

### 2.5. Contenedorización de componentes .NET
- ASP.NET Core Web API.
- Aplicaciones Blazor Server.
- Aplicaciones Blazor WebAssembly y sus servicios de alojamiento.
- Servicios de Background Worker.
- Aplicaciones de procesamiento en segundo plano.
- Servicios de integración con IA.
- Microservicios y servicios independientes.

## 3. Docker Compose: orquestación de servicios

### 3.1. Fundamentos de Docker Compose
- Concepto de orquestación local.
- Archivo compose.yaml.
- Declaración de servicios.
- Declaración de imágenes y builds.
- Configuración de redes.
- Configuración de volúmenes.
- Variables de entorno y archivos .env.
- Gestión del ciclo de vida de los servicios.

### 3.2. Arquitecturas multicontenedor
- API REST + SQL Server.
- API REST + Redis.
- API REST + RabbitMQ.
- API REST + frontend Blazor.
- API REST + servicio de autenticación.
- API REST + servicio de IA.
- Arquitecturas con múltiples bases de datos.

### 3.3. Comunicación entre contenedores
- Redes bridge.
- Resolución DNS entre servicios.
- Comunicación mediante nombres de servicio.
- Publicación de puertos.
- Redes internas y externas.
- Segmentación de redes.
- Comunicación entre contenedores y servicios del host.

### 3.4. Persistencia y almacenamiento
- Volúmenes administrados por Docker.
- Bind mounts.
- Persistencia de SQL Server.
- Inicialización de bases de datos.
- Archivos y documentos compartidos.
- Backups y restauración.
- Migraciones de Entity Framework Core.

### 3.5. Dependencias y disponibilidad
- depends_on.
- Healthchecks.
- Condiciones de disponibilidad.
- Estrategias de reinicio.
- Gestión de errores y recuperación.
- Arranque ordenado de servicios.
- Diferencias entre dependencia de arranque y disponibilidad real.

### 3.6. Comandos y operaciones
- docker compose up / down.
- docker compose build.
- docker compose logs.
- docker compose exec.
- docker compose ps.
- docker compose restart.
- docker compose pull.
- Actualización y reconstrucción de servicios.

## 4. Dev Containers: entornos de desarrollo reproducibles

### 4.1. Conceptos fundamentales
- Qué es un Dev Container.
- Diferencias entre contenedor de ejecución y contenedor de desarrollo.
- Entorno de desarrollo como infraestructura declarativa.
- Reproducibilidad entre desarrolladores.
- Eliminación de dependencias locales.
- Versionado del entorno junto al código fuente.

### 4.2. Configuración de Dev Containers
- Extensión Dev Containers de Visual Studio Code.
- Estructura del directorio .devcontainer.
- Archivo devcontainer.json.
- Dockerfile específico para desarrollo.
- Integración con Docker Compose.
- Configuración de extensiones.
- Configuración de herramientas y SDK.
- Puertos y servicios accesibles.
- Configuración de terminal y usuario.

### 4.3. Desarrollo de aplicaciones .NET dentro de Dev Containers
- Instalación del SDK .NET dentro del entorno.
- Restauración de paquetes NuGet.
- Compilación y ejecución.
- Debugging de aplicaciones.
- Hot Reload.
- Integración con Git.
- Integración con herramientas de testing.
- Integración con Entity Framework Core CLI.
- Gestión de certificados HTTPS.
- Persistencia de configuraciones del desarrollador.

### 4.4. Dev Containers con múltiples servicios
- Contenedor de desarrollo principal.
- SQL Server como servicio independiente.
- Redis y RabbitMQ.
- API de autenticación.
- Servicios auxiliares.
- Redes compartidas.
- Acceso a servicios desde el IDE.
- Integración con Docker Compose.

### 4.5. Características avanzadas
- Features de Dev Containers.
- Personalización de imágenes.
- Lifecycle scripts.
- postCreateCommand.
- postStartCommand.
- mounts y volúmenes.
- Remote Development.
- Integración con GitHub Codespaces.

## 5. Metodologías de desarrollo basadas en contenedores

### 5.1. Container-First Development
- Diseñar el entorno antes de comenzar el desarrollo.
- Definición declarativa de dependencias.
- Infraestructura de desarrollo versionada.
- Construcción de entornos reproducibles.
- Desarrollo independiente del sistema operativo local.

### 5.2. Infrastructure as Code (IaC)
- Infraestructura declarativa.
- Dockerfile como definición de imágenes.
- Compose como definición de infraestructura local.
- Versionado de infraestructura.
- Parametrización por ambientes.
- Separación entre configuración y código.
- Gestión de secretos.

### 5.3. Desarrollo basado en servicios
- Separación de responsabilidades.
- Aplicaciones monolíticas contenedorizadas.
- Arquitecturas modulares.
- Microservicios.
- Comunicación sin acoplamiento físico.
- Contratos de servicios.
- Independencia tecnológica entre componentes.

### 5.4. Entornos por etapas
- Desarrollo local.
- Integración.
- Testing.
- Staging.
- Producción.
- Diferencias de configuración.
- Promoción de imágenes entre ambientes.
- Consistencia de versiones.
- Configuración externa al contenedor.

### 5.5. Buenas prácticas
- Imágenes pequeñas y especializadas.
- No almacenar información persistente dentro del contenedor.
- Evitar ejecutar procesos como root.
- Gestión segura de credenciales.
- Healthchecks.
- Logs hacia stdout y stderr.
- Escaneo de vulnerabilidades.
- Actualización de imágenes base.
- Uso de etiquetas y versiones inmutables.
- Principio de mínimo privilegio.

## 6. Integración con CI/CD y DevOps

### 6.1. Automatización de builds
- Construcción automatizada de imágenes.
- Compilación y testing.
- Validación de Dockerfiles.
- Publicación de imágenes.
- Docker Hub y registros privados.
- GitHub Container Registry.
- Azure Container Registry.

### 6.2. Pipelines de integración y entrega
- GitHub Actions.
- Azure DevOps Pipelines.
- GitLab CI/CD.
- Build, Test, Publish.
- Construcción de imágenes multi-stage.
- Etiquetado por commit y versión.
- Promoción entre ambientes.
- Despliegue automatizado.

### 6.3. Seguridad de la cadena de suministro
- Escaneo de imágenes.
- SBOM (Software Bill of Materials).
- Gestión de vulnerabilidades.
- Firma y procedencia de imágenes.
- Gestión de secretos.
- Control de dependencias.
- Imágenes base confiables.

## 7. Contenedores en producción y orquestación

### 7.1. Estrategias de despliegue
- Docker Compose en servidores.
- Despliegue sobre Linux.
- Reverse Proxy.
- Nginx y Traefik.
- HTTPS y certificados.
- Balanceo de carga.
- Gestión de almacenamiento persistente.
- Actualizaciones y rollback.

### 7.2. Orquestadores
- Introducción a Kubernetes.
- Pods, Deployments y Services.
- ConfigMaps y Secrets.
- Volúmenes persistentes.
- Ingress.
- Escalabilidad horizontal.
- Health probes.
- Introducción a Helm.

### 7.3. Monitoreo y observabilidad
- Logs centralizados.
- Métricas de contenedores.
- Consumo de CPU y memoria.
- Docker Stats.
- Prometheus.
- Grafana.
- OpenTelemetry.
- Trazabilidad distribuida.
- Diagnóstico de fallos.

## 8. Laboratorios prácticos integradores

### Laboratorio 1: Aplicación .NET contenedorizada
Crear una API REST .NET 10, generar su Dockerfile y ejecutar la aplicación mediante Docker.

### Laboratorio 2: API + SQL Server
Construir una solución con ASP.NET Core, Entity Framework Core y SQL Server utilizando Docker Compose, con persistencia de datos.

### Laboratorio 3: Entorno de desarrollo reproducible
Crear un Dev Container con .NET SDK, Visual Studio Code, herramientas NuGet y Entity Framework Core.

### Laboratorio 4: Stack completo de desarrollo
Construir un entorno con:
- API REST .NET 10.
- Aplicación Blazor.
- SQL Server.
- Redis.
- Servicio de autenticación.
- Servicio auxiliar de IA.
- Docker Compose.
- Dev Container.

### Laboratorio 5: Integración continua
Automatizar compilación, testing, construcción de imágenes y publicación en un Container Registry.

### Laboratorio 6: Despliegue
Desplegar el stack en un servidor Linux utilizando Docker Compose, configurar HTTPS, persistencia, logs y monitoreo.

---

## 9. Proyecto integrador final

Desarrollar una solución completa basada en .NET 10 utilizando contenedores como infraestructura principal.

**Requisitos arquitectónicos:**
- Arquitectura de dependencias Clean Architecture.
- API REST.
- Entity Framework Core.
- SQL Server.
- Servicio de autenticación JWT.
- Aplicación Blazor.
- Servicios auxiliares independientes.
- Dockerfiles multi-stage.
- Docker Compose.
- Dev Container.
- Configuraciones independientes por ambiente.
- CI/CD.
- Registro de imágenes.
- Despliegue en Linux.

**Resultado esperado:** disponer de un repositorio autocontenido que permita que cualquier desarrollador clone el proyecto, abra el entorno Dev Container, levante sus dependencias mediante Docker Compose y comience a trabajar sin instalar manualmente el stack completo en su sistema operativo.

## 10. Conceptos transversales que deben dominarse

- Diferencia entre imagen, contenedor, volumen y red.
- Diferencia entre Dockerfile, compose.yaml y devcontainer.json.
- Diferencia entre entorno de desarrollo y entorno de ejecución.
- Separación entre infraestructura, configuración y código.
- Persistencia de datos.
- Gestión de secretos.
- Networking.
- Seguridad de contenedores.
- Reproducibilidad.
- Automatización.
- Portabilidad.
- Escalabilidad.
- Observabilidad.
- Ciclo de vida de imágenes y contenedores.