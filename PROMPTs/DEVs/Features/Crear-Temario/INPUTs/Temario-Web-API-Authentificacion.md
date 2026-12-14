# Temario: Autenticación, autorización y seguridad en .NET 10

## 1. Objetivo general

Estudiar, diseñar e implementar mecanismos de autenticación y autorización dentro del ecosistema .NET 10, contemplando diferentes arquitecturas de seguridad, tipos de clientes y servicios distribuidos.

El objetivo es comprender cómo implementar flujos seguros de acceso desde aplicaciones cliente hacia servicios REST, cómo administrar identidades y credenciales, y cómo establecer políticas de autorización consistentes entre los distintos componentes de una solución.

### Objetivos específicos

- Comprender los protocolos y mecanismos de autenticación disponibles.
- Implementar autenticación JWT Bearer.
- Implementar autenticación mediante API Keys.
- Comprender OAuth 2.0 y OpenID Connect.
- Implementar autenticación mediante cookies y sesiones.
- Diferenciar autenticación de autorización.
- Integrar mecanismos de autenticación en .NET MAUI, Blazor y REST APIs.
- Implementar arquitecturas con un servicio de autenticación centralizado y arquitecturas sin él.
- Administrar roles, permisos, claims, scopes y políticas.
- Implementar seguridad entre servicios internos y externos.
- Aplicar principios de Clean Architecture y separación de responsabilidades.

---

## 2. Fundamentos de autenticación y autorización

### 2.1. Conceptos fundamentales

- Identidad digital.
- Autenticación: identificación y comprobación de identidad.
- Autorización: determinación de permisos de acceso.
- Credenciales y secretos.
- Tokens de acceso.
- Sesiones.
- Claims y roles.
- Scopes y permisos.
- Principio de mínimo privilegio.
- Confianza entre aplicaciones y servicios.
- Autenticación de usuarios versus autenticación de aplicaciones.

### 2.2. Componentes de un flujo de seguridad

- Cliente o aplicación consumidora.
- Servidor de autenticación.
- Proveedor de identidad (Identity Provider).
- Servidor de recursos (Resource Server).
- API Gateway o intermediario.
- Base de datos de identidades.
- Almacenamiento de credenciales.
- Servicio de autorización.

### 2.3. Ciclo de vida de una autenticación

1. Solicitud de acceso.
2. Presentación de credenciales.
3. Validación de identidad.
4. Emisión de credenciales o tokens.
5. Almacenamiento seguro en el cliente.
6. Presentación del token ante el servicio.
7. Validación de autenticidad y vigencia.
8. Evaluación de permisos.
9. Ejecución de la operación solicitada.
10. Renovación, expiración o revocación de credenciales.

---

## 3. Protocolos y mecanismos de autenticación

### 3.1. JWT (JSON Web Token)

- Estructura de un JWT:
  - Header.
  - Payload.
  - Signature.
- Claims estándar y personalizados.
- Issuer (`iss`).
- Audience (`aud`).
- Subject (`sub`).
- Expiration (`exp`).
- Issued At (`iat`).
- JWT firmado y validación criptográfica.
- Algoritmos simétricos y asimétricos.
- Firma HMAC versus RSA/ECDSA.
- Access Token.
- Refresh Token.
- Expiración y renovación.
- Revocación y listas de bloqueo.
- Rotación de claves.
- Publicación y distribución de claves mediante JWKS.
- Validación de tokens en múltiples APIs.

### 3.2. API Key

- Concepto y funcionamiento.
- Identificación de aplicaciones consumidoras.
- Generación de claves.
- Almacenamiento seguro.
- Envío mediante headers HTTP.
- Validación desde middleware.
- Asociación de claves con clientes, sistemas o integraciones.
- Fecha de expiración.
- Rotación y revocación.
- Restricciones por IP, servicio y operación.
- Registro de actividad y auditoría.

**Consideración:** una API Key identifica principalmente a un consumidor o integración. No equivale a autenticar a un usuario ni reemplaza por sí sola un sistema de autorización.

### 3.3. OAuth 2.0

- Fundamentos del protocolo.
- Roles:
  - Resource Owner.
  - Client.
  - Authorization Server.
  - Resource Server.
- Authorization Code Flow.
- Authorization Code + PKCE.
- Client Credentials Flow.
- Refresh Token Flow.
- Delegación de permisos.
- Scopes y consentimientos.
- Tokens de acceso de usuario y de aplicación.
- Comunicación entre APIs.
- Token Exchange y delegación hacia servicios posteriores.

### 3.4. OpenID Connect (OIDC)

- Relación entre OAuth 2.0 y OIDC.
- Autenticación federada.
- ID Token y Access Token.
- Discovery Endpoint.
- UserInfo Endpoint.
- Identity Provider.
- Single Sign-On (SSO).
- Integración con proveedores externos.
- Microsoft Entra ID y otros proveedores compatibles.

### 3.5. Otros mecanismos

- Cookie Authentication.
- Session Authentication.
- Basic Authentication (limitaciones y uso restringido).
- Client Certificate Authentication.
- Mutual TLS (mTLS).
- Windows Authentication.
- Managed Identity.
- Autenticación mediante certificados digitales.
- Autenticación combinada mediante múltiples esquemas.

---

## 4. Autenticación en el estándar ASP.NET Core / .NET 10

### 4.1. Infraestructura de seguridad

- ASP.NET Core Authentication.
- ASP.NET Core Authorization.
- Authentication Middleware.
- Authorization Middleware.
- Authentication Schemes.
- Authentication Handlers.
- ClaimsPrincipal.
- ClaimsIdentity.
- ClaimsTransformation.
- Authorization Policies.
- Requirements y Authorization Handlers.

### 4.2. Configuración en el pipeline HTTP

- Registro de servicios de autenticación.
- Configuración de esquemas.
- Configuración de JWT Bearer.
- Configuración de cookies.
- Configuración de autorización.
- Orden de ejecución del middleware.
- Aplicación de autenticación global.
- Protección de endpoints individuales.
- Integración con Minimal APIs y Controllers.

### 4.3. Configuración y administración

- appsettings.json.
- Variables de entorno.
- User Secrets.
- Secret Manager.
- Certificados y claves criptográficas.
- IConfiguration.
- Options Pattern.
- IOptions y configuración tipada.
- Protección de secretos en ambientes productivos.

### 4.4. Paquetes y bibliotecas NuGet

- Microsoft.AspNetCore.Authentication.JwtBearer.
- Microsoft.AspNetCore.Identity.EntityFrameworkCore.
- Microsoft.AspNetCore.Authentication.OpenIdConnect.
- Microsoft.Identity.Web.
- Microsoft.AspNetCore.Authentication.Cookies.
- Microsoft.AspNetCore.Authentication.Certificate.
- Microsoft.AspNetCore.Authentication.JwtBearer y esquemas personalizados.
- OpenIddict.
- Duende IdentityServer.
- Microsoft.IdentityModel.Tokens.

---

## 5. Arquitectura A: servicio de autenticación integrado

### 5.1. Concepto

Implementación de un mecanismo de autenticación dentro de la propia solución, donde la aplicación o servicio principal administra las identidades, valida credenciales y emite tokens.

No necesariamente requiere un servidor independiente: el componente de autenticación puede convivir con la API REST dentro del mismo proceso y despliegue.

### 5.2. Componentes

- ASP.NET Core Identity.
- Entity Framework Core.
- Base de datos de usuarios.
- Gestión de contraseñas.
- Roles y claims.
- Servicio de autenticación.
- Emisión de tokens.
- Validación JWT.
- Servicio de autorización.
- Gestión de sesiones y renovaciones.

### 5.3. Flujos de implementación

**Flujo de inicio de sesión**

1. El cliente envía las credenciales.
2. La API recibe la solicitud.
3. Identity valida al usuario.
4. Se consultan roles y permisos.
5. Se emite un Access Token.
6. El cliente recibe y almacena el token.
7. El cliente utiliza el token para consumir los endpoints protegidos.

**Flujo de consumo de API**

1. El cliente envía el JWT en el header Authorization.
2. ASP.NET Core ejecuta JwtBearerHandler.
3. Se valida la firma, issuer, audience y expiración.
4. Se construye el ClaimsPrincipal.
5. Authorization evalúa los permisos.
6. El endpoint ejecuta la operación.

### 5.4. Implementación técnica

- Configuración de ASP.NET Core Identity.
- Modelado de usuarios y roles.
- Integración con EF Core.
- Migraciones y generación de scripts SQL.
- Servicio de autenticación desacoplado.
- Emisión segura de tokens mediante estándares.
- Configuración de AddAuthentication.
- Configuración de AddAuthorization.
- Protección de endpoints mediante Authorize.
- Implementación de refresh tokens.
- Administración de sesiones.
- Cierre de sesión y revocación.

### 5.5. Ventajas y limitaciones

**Ventajas**
- Menor complejidad de infraestructura.
- Administración centralizada dentro de la aplicación.
- Menos servicios que desplegar.
- Implementación directa para soluciones pequeñas o medianas.

**Limitaciones**
- Acoplamiento entre autenticación y aplicación.
- Mayor dificultad para compartir identidad entre múltiples sistemas.
- Escalabilidad y evolución condicionadas por el ciclo de vida de la aplicación.
- Necesidad de diseñar cuidadosamente la emisión y revocación de tokens.

---

## 6. Arquitectura B: servicio de autenticación independiente

### 6.1. Concepto

Implementación de un servicio especializado que centraliza la administración de identidades, autenticación, emisión de tokens y otros aspectos de seguridad.

Las aplicaciones y APIs delegan la autenticación en dicho servicio y utilizan los tokens emitidos para acceder a los recursos.

### 6.2. Componentes

- Authentication Server.
- Identity Provider.
- Identity Database.
- Authorization Server.
- Token Endpoint.
- Discovery Endpoint.
- JWKS Endpoint.
- Resource Servers.
- Clientes registrados.
- Administración de usuarios y aplicaciones.

### 6.3. Tecnologías

- OpenIddict.
- Duende IdentityServer.
- Microsoft Entra ID.
- Proveedores compatibles con OAuth 2.0 y OIDC.
- ASP.NET Core Identity como sistema de gestión de usuarios, cuando corresponda.

### 6.4. Flujos de comunicación

**Flujo de autenticación centralizada**

1. El cliente solicita autenticación.
2. El servicio de identidad valida las credenciales mediante el flujo correspondiente.
3. El servidor de autenticación emite los tokens.
4. El cliente recibe el Access Token.
5. El cliente consume una API.
6. La API valida el token utilizando las claves y parámetros del proveedor.
7. La API determina los permisos y ejecuta la operación.

**Flujo entre servicios**

1. Una API necesita consumir otra API.
2. Solicita un token de aplicación o delegado, según el contexto.
3. Obtiene las credenciales correspondientes.
4. Consume el servicio de destino.
5. El servicio receptor valida el token.
6. Se aplican las políticas de autorización.

### 6.5. Ventajas y limitaciones

**Ventajas**
- Separación de responsabilidades.
- Identidad compartida entre aplicaciones.
- SSO.
- Mayor facilidad para administrar clientes y permisos.
- Independencia entre el ciclo de vida de las APIs y el servidor de identidad.
- Mejor adaptación a arquitecturas distribuidas.

**Limitaciones**
- Mayor complejidad operativa.
- Necesidad de disponibilidad del proveedor de identidad para obtener y renovar credenciales.
- Administración de claves, certificados y endpoints.
- Mayor exigencia de monitoreo y mantenimiento.

---

## 7. Arquitectura C: autenticación sin servicio propio de autenticación

### 7.1. Concepto

Escenario donde la solución no implementa ni mantiene un servidor de autenticación propio.

La autenticación puede resolverse mediante:
- Un proveedor externo de identidad.
- API Keys.
- Certificados digitales.
- Cookies o sesiones administradas por la propia aplicación.
- Credenciales de infraestructura.

Es importante distinguir este escenario de una solución sin seguridad: no disponer de un servidor de autenticación independiente no significa prescindir de mecanismos de autenticación.

### 7.2. Modalidades

**A. JWT emitido por un tercero**

- El cliente se autentica en un proveedor externo.
- Obtiene un Access Token.
- Consume la API propia.
- La API valida el token utilizando la configuración y claves del emisor.
- La aplicación no necesita implementar la emisión de tokens.

**B. API Key directa**

- La aplicación obtiene una clave previamente registrada.
- Envía la clave en cada solicitud.
- La API valida su vigencia y permisos.
- Se registra la identidad de la integración.

**C. Autenticación mediante certificados**

- El cliente dispone de un certificado.
- Se establece una conexión TLS autenticada.
- El servidor valida el certificado.
- Se habilita o deniega el acceso.

**D. Cookie Authentication**

- La aplicación web autentica al usuario.
- El servidor genera una sesión.
- El navegador recibe una cookie segura.
- Las solicitudes posteriores utilizan esa cookie.

### 7.3. Cuándo utilizar cada modalidad

- JWT externo: aplicaciones integradas con proveedores de identidad existentes.
- API Key: integraciones entre sistemas y consumidores técnicos.
- Certificados: comunicaciones máquina a máquina de alta confianza.
- Cookies: aplicaciones web tradicionales o arquitecturas BFF.
- Windows Authentication: entornos corporativos controlados.

---

## 8. Implementación desde el cliente .NET MAUI

### 8.1. Arquitectura del cliente

- Separación entre presentación, aplicación e infraestructura.
- Servicio de autenticación.
- Servicio de administración de tokens.
- HttpClient y HttpClientFactory.
- DelegatingHandler.
- Gestión de estados de autenticación.
- Persistencia segura de credenciales.

### 8.2. Flujos de autenticación

- Login y logout.
- Obtención de Access Token.
- Persistencia segura.
- Incorporación automática del Bearer Token.
- Refresh Token.
- Renovación automática.
- Detección de expiración.
- Manejo de sesiones vencidas.
- Recuperación de sesión.
- Cierre de sesión y eliminación de credenciales.

### 8.3. Seguridad en dispositivos

- SecureStorage.
- Keychain de iOS.
- Android Keystore.
- Protección de información sensible.
- Almacenamiento de tokens.
- Biometría como mecanismo de desbloqueo local.
- Manejo de dispositivos registrados.
- Notificación de sesiones activas.

### 8.4. Integración con APIs

- Configuración de HttpClient.
- DelegatingHandler para JWT.
- Headers personalizados para API Key.
- Manejo de respuestas 401 y 403.
- Reintentos controlados.
- Renovación del token.
- Prevención de solicitudes concurrentes durante la renovación.

### 8.5. Flujos según arquitectura

- MAUI + API con autenticación integrada.
- MAUI + Authentication Server independiente.
- MAUI + proveedor externo OIDC.
- MAUI + API Key para integraciones específicas.

---

## 9. Implementación desde Blazor

### 9.1. Modelos de autenticación

- Cookie Authentication.
- JWT Bearer.
- OpenID Connect.
- AuthenticationStateProvider.
- ClaimsPrincipal.
- CascadingAuthenticationState.
- AuthorizeView.
- Atributo Authorize.
- Gestión de roles y políticas.

### 9.2. Blazor Web App

- Autenticación en Interactive Server.
- Autenticación en Interactive WebAssembly.
- Autenticación en modo Auto.
- Diferencias entre autenticación del servidor y del navegador.
- Persistencia de estado de autenticación.
- Integración con Identity.
- Integración con proveedores externos.

### 9.3. Seguridad en Blazor

- Protección de páginas y componentes.
- Protección real de endpoints.
- Gestión de cookies HttpOnly.
- Prevención de exposición de tokens.
- Seguridad de llamadas HTTP.
- Gestión de expiración y renovación.
- Protección CSRF.
- Separación entre autenticación visual y autorización del servidor.

### 9.4. Patrón BFF (Backend for Frontend)

- Concepto de Backend for Frontend.
- Blazor como cliente de un backend de confianza.
- Manejo de tokens en el servidor.
- Cookies seguras HttpOnly.
- Proxy de solicitudes.
- Integración con YARP.
- Reducción de exposición de credenciales al navegador.

---

## 10. Implementación desde REST API

### 10.1. Configuración de autenticación

- AddAuthentication.
- AddJwtBearer.
- AddAuthorization.
- Configuración de múltiples esquemas.
- Validación de tokens.
- Validación de API Keys.
- Autenticación personalizada.
- Integración con certificados.

### 10.2. Autorización

- Authorize.
- AllowAnonymous.
- Roles.
- Claims.
- Policies.
- Authorization Handlers.
- Requisitos personalizados.
- Autorización por recursos.
- Permisos por operación.
- Permisos por organización, municipio o tenant.

### 10.3. Seguridad entre APIs

- Comunicación servicio a servicio.
- Client Credentials.
- Delegación de identidad.
- Token Exchange.
- Autenticación mutua.
- Propagación de identidad.
- Principio Zero Trust.
- Restricción de acceso por audiencia y scopes.

### 10.4. Manejo de errores

- HTTP 401 Unauthorized.
- HTTP 403 Forbidden.
- Token inválido.
- Token expirado.
- Firma inválida.
- Audience incorrecta.
- Issuer no reconocido.
- Permisos insuficientes.
- Respuestas estandarizadas ProblemDetails.

---

## 11. Arquitectura de dependencias y Clean Architecture

### 11.1. Organización de responsabilidades

**Domain**
- Entidades de usuario cuando formen parte del dominio.
- Roles y permisos de negocio.
- Reglas de autorización de dominio.

**Application**
- Casos de uso de autenticación.
- Interfaces de servicios.
- Abstracciones de identidad.
- Contratos de autorización.
- Gestión de usuarios y permisos.

**Infrastructure**
- ASP.NET Core Identity.
- Entity Framework Core.
- Repositorios.
- Persistencia de usuarios.
- Implementación de servicios de tokens.
- Integración con proveedores externos.
- Almacenamiento de secretos.

**Presentation / API**
- Controllers y endpoints.
- Middleware.
- Configuración de Authentication Schemes.
- Filtros y políticas.
- Adaptación de claims al contexto de ejecución.

### 11.2. Principios de diseño

- Inversión de dependencias.
- Separación de interfaces e implementaciones.
- Inyección de dependencias.
- Desacoplamiento de proveedores de identidad.
- Separación entre autenticación y lógica de negocio.
- Reutilización de componentes de seguridad.
- Testabilidad de los casos de uso.

---

## 12. Seguridad avanzada y buenas prácticas

- HTTPS obligatorio.
- Protección de secretos.
- Almacenamiento seguro de contraseñas mediante algoritmos especializados.
- Firma asimétrica de tokens.
- Rotación de claves.
- Gestión de certificados.
- Expiración controlada.
- Revocación de sesiones.
- Protección contra fuerza bruta.
- Rate Limiting.
- Protección CSRF.
- CORS.
- Prevención de replay attacks.
- Prevención de filtración de tokens.
- Auditoría de accesos.
- Registro de eventos de seguridad.
- Protección de información sensible en logs.
- Gestión de sesiones concurrentes.
- Multi-tenancy y aislamiento de identidades.

---

## 13. Testing, monitoreo y despliegue

### 13.1. Testing

- Pruebas unitarias de servicios de autenticación.
- Pruebas de integración de JWT.
- Pruebas de API Keys.
- Pruebas de expiración.
- Pruebas de renovación.
- Pruebas de roles y políticas.
- Pruebas de acceso no autorizado.
- Testing con WebApplicationFactory.
- Testing mediante Swagger y Postman.
- Ambientes de pruebas con credenciales independientes.

### 13.2. Observabilidad

- Logs de autenticación.
- Auditoría de operaciones.
- Métricas de accesos.
- Seguimiento de errores.
- Correlación de solicitudes.
- Detección de accesos sospechosos.
- Monitoreo del servicio de identidad.

### 13.3. Despliegue

- Configuración por ambientes.
- Development, Testing, Staging y Production.
- Gestión de secretos.
- Certificados.
- Persistencia de claves.
- Balanceo de carga.
- Escalabilidad horizontal.
- Disponibilidad del servidor de autenticación.
- Configuración de proxies y API Gateway.

---

## 14. Ejercicios prácticos y proyectos de referencia

### Proyecto 1: API REST con JWT integrado

Implementar una API .NET 10 que administre usuarios, credenciales, roles y emisión de tokens.

### Proyecto 2: API REST con API Key

Desarrollar un sistema de autenticación de integraciones externas mediante claves de acceso, rotación y permisos.

### Proyecto 3: Authentication Server independiente

Crear un servidor de identidad con OAuth 2.0 y OpenID Connect, utilizando OpenIddict o Duende IdentityServer.

### Proyecto 4: Cliente MAUI autenticado

Desarrollar una aplicación móvil que realice login, almacene tokens de manera segura, consuma APIs protegidas y renueve credenciales.

### Proyecto 5: Blazor con autenticación

Implementar una aplicación web con autenticación, autorización por roles y protección de componentes y endpoints.

### Proyecto 6: Comunicación entre APIs

Implementar un escenario donde una API consuma otra utilizando Client Credentials y otro escenario utilizando identidad delegada.

### Proyecto 7: Arquitectura multiaplicación

Diseñar una solución donde MAUI, Blazor y diferentes APIs compartan un proveedor de identidad, permisos y políticas de acceso.

---

## 15. Matriz comparativa de arquitecturas

| Característica | Auth integrado | Auth independiente | Sin Auth propio |
|---|---|---|---|
| Emisión de JWT | Aplicación principal | Servidor de identidad | Proveedor externo |
| Validación JWT | API | APIs consumidoras | API propia |
| Administración usuarios | Local | Centralizada | Externa o delegada |
| API Key | Posible | Posible | Posible |
| SSO | Limitado | Sí | Según proveedor |
| OAuth / OIDC | Requiere implementación adecuada | Nativo | Delegado |
| Complejidad | Media | Alta | Variable |
| Reutilización entre sistemas | Media | Alta | Alta |

---

## 16. Resultado esperado

Al finalizar el temario, el desarrollador deberá ser capaz de:

1. Diseñar una arquitectura de autenticación para soluciones .NET 10.
2. Seleccionar el mecanismo adecuado según el tipo de cliente y servicio.
3. Implementar JWT Bearer y API Keys.
4. Configurar autenticación y autorización en ASP.NET Core.
5. Integrar clientes MAUI y Blazor con servicios protegidos.
6. Implementar Identity y proveedores externos.
7. Diseñar servicios de autenticación integrados o independientes.
8. Implementar comunicación segura entre APIs.
9. Gestionar roles, claims, scopes y políticas.
10. Aplicar Clean Architecture para desacoplar los mecanismos de seguridad.
11. Realizar pruebas y auditorías de los flujos de autenticación.
12. Desplegar soluciones seguras y mantenibles.

---

## 17. Documentación oficial de referencia

- [ASP.NET Core Authentication - Microsoft Learn](https://learn.microsoft.com/aspnet/core/security/authentication/)
- [Configure JWT Bearer Authentication - .NET 10](https://learn.microsoft.com/aspnet/core/security/authentication/configure-jwt-bearer-authentication?view=aspnetcore-10.0)
- [ASP.NET Core Identity - .NET 10](https://learn.microsoft.com/aspnet/core/security/authentication/identity?view=aspnetcore-10.0)
- [Authentication and Authorization in Minimal APIs - .NET 10](https://learn.microsoft.com/aspnet/core/fundamentals/minimal-apis/security?view=aspnetcore-10.0)
- [OAuth 2.0](https://oauth.net/2/)
- [OpenID Connect](https://openid.net/developers/how-connect-works/)
- [OpenIddict](https://documentation.openiddict.com/)
- [Duende IdentityServer](https://docs.duendesoftware.com/identityserver/)

