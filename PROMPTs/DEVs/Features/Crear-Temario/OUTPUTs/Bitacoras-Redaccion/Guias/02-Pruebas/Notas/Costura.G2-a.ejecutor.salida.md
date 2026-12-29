Método: ejecutor de corridas (carta 039 §2.1; despacho 1328, grupo G2-a)
Fecha-hora: 2026-12-09T20:30-03:00
Quién: ejecutor G2-a (fase 1328)

# Salida completa de la frontera 400/422 (U-N5.3, sobre EJ-N3.3)

Evidencia de lo pegado en T-N5.3.1, «La falla que pone en rojo sólo el 400». EJ-N3.3 es de la guía 1: su `SALIDA.md` no se tocó (carta 039 §1). Turno 1436 (prioritario, 2 CPU, 4 GB, i9dev). Base `postgis/postgis:18-3.7` (`guias-g2a-pg`, tmpfs, sin puertos) y SDK `mcr.microsoft.com/dotnet/sdk:10.0.403` (digest `sha256:212fe4cb…efe61e`) en su red, con las variables de «Cómo se abren los contenedores» de la `SALIDA.md` de EJ-N3.3. Sobre una copia del repo en `/tmp/repo` del contenedor: `RG/` montado en sólo lectura, sin cambios en disco. Hora UTC.

```text
== Fecha (UTC): 2026-12-09 23:30:08

$ dotnet --version
10.0.403
[rc=0]

===== A: compila

$ dotnet build EJ-N3.3-Endpoints-Tramo.slnx -v q -nologo


    0 Warning(s)
    0 Error(s)

Time Elapsed 00:01:25.54
[rc=0]

===== B: falla provocada, la progresiva de destino sin [Required] en el contrato

$ cp src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs /tmp/AltaDeTramoRequest.cs
[rc=0]

$ sed -i 's/^    \[Required\] decimal? ProgresivaDestinoKm);/    decimal? ProgresivaDestinoKm);/' src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs
[rc=0]

$ diff /tmp/AltaDeTramoRequest.cs src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs
18c18
<     [Required] decimal? ProgresivaDestinoKm);
---
>     decimal? ProgresivaDestinoKm);
[rc=1]

$ dotnet test tests/EJ-N3.3.Tramos.WebAPI.Tests/EJ-N3.3.Tramos.WebAPI.Tests.csproj --filter "Category=Base" --logger "console;verbosity=detailed"
  Determining projects to restore...
  All projects are up-to-date for restore.
  EJ-N3.3.Tramos.Domain -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Domain/bin/Debug/net10.0/Tramos.Domain.dll
  EJ-N3.3.Tramos.Application -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Application/bin/Debug/net10.0/Tramos.Application.dll
  EJ-N3.3.Tramos.Infrastructure -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Infrastructure/bin/Debug/net10.0/Tramos.Infrastructure.dll
  EJ-N3.3.Tramos.Contracts -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Contracts/bin/Debug/net10.0/Tramos.Contracts.dll
  EJ-N3.3.Tramos.WebAPI -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.WebAPI/bin/Debug/net10.0/Tramos.WebAPI.dll
  EJ-N3.3.Tramos.WebAPI.Tests -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll
Test run for /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll (.NETCoreApp,Version=v10.0)
A total of 1 test files matched the specified pattern.
/tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll
NUnit Adapter 5.0.0.0: Test execution started
Running selected tests in /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll
   NUnit3TestExecutor discovered 15 of 15 NUnit test cases using Current Discovery mode, Non-Explicit run
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 201 Created
< Location: http://localhost/api/tramos/43507f01-cdd4-4969-afdc-537aa16fc2b4

> GET /api/tramos/43507f01-cdd4-4969-afdc-537aa16fc2b4
< 200 OK
< Content-Type: application/json; charset=utf-8
< {"id":"43507f01-cdd4-4969-afdc-537aa16fc2b4","codigo":{"valor":"RN99990040","ruta":"RN9999"},"superficie":1,"progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500,"longitudKm":11.500,"estaIncompleto":false}

Campos publicados: id (String), codigo (Object), superficie (Number), progresivaOrigenKm (Number), progresivaDestinoKm (Number), longitudKm (Number), estaIncompleto (False)

  Passed Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200 [2 s]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 201 Created
 < Location: http://localhost/api/tramos/43507f01-cdd4-4969-afdc-537aa16fc2b4
 
 > GET /api/tramos/43507f01-cdd4-4969-afdc-537aa16fc2b4
 < 200 OK
 < Content-Type: application/json; charset=utf-8
 < {"id":"43507f01-cdd4-4969-afdc-537aa16fc2b4","codigo":{"valor":"RN99990040","ruta":"RN9999"},"superficie":1,"progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500,"longitudKm":11.500,"estaIncompleto":false}
 
 Campos publicados: id (String), codigo (Object), superficie (Number), progresivaOrigenKm (Number), progresivaDestinoKm (Number), longitudKm (Number), estaIncompleto (False)


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":31.5,"progresivaDestinoKm":20}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La progresiva de destino tiene que ser mayor que la de origen.","traceId":"00-c83ab3c37a1aff24676f68a6e50700b7-9f336fefe595c769-00"}


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 201 Created
< Location: http://localhost/api/tramos/3b9ae59e-8dad-4ffe-9d8c-40ee36b4b8ab

> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"Ya existe un tramo con el código RN99990040.","traceId":"00-4070c0c7724839556f26dbb9d061b432-7aacd99eb46d626c-00"}


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}
< 500 Internal Server Error
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-686b74367901518e362c2fc4f01cb8e6-a808bf31f17f8e6a-00"}


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":12.3456}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La progresiva de destino admite hasta tres decimales: un metro.","traceId":"00-be3f25163a9563d2a975d7a6eebb6ad8-c445d3886d3b8401-00"}


> POST /api/tramos
> {"codigo":"","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo es obligatorio.","traceId":"00-40a4486bb4f4578e8d993eca4f119ede-f78f5f8be11f3d94-00"}


> POST /api/tramos
> {"superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo es obligatorio.","traceId":"00-83e95690fb1c70d0f05ffc85e116bec0-f5265e3ae43bfab6-00"}


> POST /api/tramos
> {"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).","traceId":"00-ff98aa9baa88833ed74d960ca34894b0-1ad9bc4665c24edc-00"}


> POST /api/tramos
> {"codigo":"RN99990040",
< 400 Bad Request
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"$":["Expected start of a property name or value, but instead reached end of data. Path: $ | LineNumber: 0 | BytePositionInLine: 22."],"request":["The request field is required."]},"traceId":"00-e5dd7d985ae1b5956b6e6b2a0c9dd329-db1a6ad44cf50dd1-00"}


> GET /api/tramos/00000000-0000-0000-0000-000000000000
< 404 Not Found
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-e0be5724ad1305e968ecb70f20a2da47-cfd3e386f9a7bf58-00"}


  Passed Destino_menor_que_el_origen_422_lo_rechaza_el_dominio [212 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":31.5,"progresivaDestinoKm":20}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La progresiva de destino tiene que ser mayor que la de origen.","traceId":"00-c83ab3c37a1aff24676f68a6e50700b7-9f336fefe595c769-00"}
 


  Passed El_mismo_codigo_otra_vez_422_lo_rechaza_el_caso_de_uso [103 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 201 Created
 < Location: http://localhost/api/tramos/3b9ae59e-8dad-4ffe-9d8c-40ee36b4b8ab
 
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"Ya existe un tramo con el código RN99990040.","traceId":"00-4070c0c7724839556f26dbb9d061b432-7aacd99eb46d626c-00"}
 


  Failed Falta_un_dato_400_sin_llegar_a_la_accion [108 ms]
  Error Message:
     Assert.That(estado, Is.EqualTo(HttpStatusCode.BadRequest))
  Expected: BadRequest
  But was:  InternalServerError

  Stack Trace:
     at Tramos.WebAPI.Tests.Api.AltaYConsultaTests.Falta_un_dato_400_sin_llegar_a_la_accion() in /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/Api/AltaYConsultaTests.cs:line 115
   at NUnit.Framework.Internal.TaskAwaitAdapter.GenericAdapter`1.BlockUntilCompleted()
   at NUnit.Framework.Internal.MessagePumpStrategy.NoMessagePumpStrategy.WaitForCompletion(AwaitAdapter awaiter)
   at NUnit.Framework.Internal.AsyncToSyncAdapter.Await[TResult](TestExecutionContext context, Func`1 invoke)
   at NUnit.Framework.Internal.AsyncToSyncAdapter.Await(TestExecutionContext context, Func`1 invoke)
   at NUnit.Framework.Internal.Commands.TestMethodCommand.RunTestMethod(TestExecutionContext context)
   at NUnit.Framework.Internal.Commands.TestMethodCommand.Execute(TestExecutionContext context)
   at NUnit.Framework.Internal.Commands.BeforeAndAfterTestCommand.<>c__DisplayClass1_0.<Execute>b__0()
   at NUnit.Framework.Internal.Commands.DelegatingTestCommand.RunTestMethodInThreadAbortSafeZone(TestExecutionContext context, Action action)

1)    at Tramos.WebAPI.Tests.Api.AltaYConsultaTests.Falta_un_dato_400_sin_llegar_a_la_accion() in /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/Api/AltaYConsultaTests.cs:line 115


  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}
 < 500 Internal Server Error
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-686b74367901518e362c2fc4f01cb8e6-a808bf31f17f8e6a-00"}
 


  Passed Mas_de_tres_decimales_422_lo_rechaza_el_dominio_sin_escribir [67 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":12.3456}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La progresiva de destino admite hasta tres decimales: un metro.","traceId":"00-be3f25163a9563d2a975d7a6eebb6ad8-c445d3886d3b8401-00"}
 


  Passed Sin_codigo_422_lo_rechaza_el_caso_de_uso("{\"codigo\":\"\",\"superficie\":\"Pavimentada\",\"progresivaOrigenKm\":20,\"progresivaDestinoKm\":31.5}") [73 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo es obligatorio.","traceId":"00-40a4486bb4f4578e8d993eca4f119ede-f78f5f8be11f3d94-00"}
 


  Passed Sin_codigo_422_lo_rechaza_el_caso_de_uso("{\"superficie\":\"Pavimentada\",\"progresivaOrigenKm\":20,\"progresivaDestinoKm\":31.5}") [93 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo es obligatorio.","traceId":"00-83e95690fb1c70d0f05ffc85e116bec0-f5265e3ae43bfab6-00"}
 


  Passed Un_codigo_con_otro_formato_422_lo_rechaza_el_dominio [76 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).","traceId":"00-ff98aa9baa88833ed74d960ca34894b0-1ad9bc4665c24edc-00"}
 


  Passed Un_cuerpo_que_no_es_JSON_400 [82 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040",
 < 400 Bad Request
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"$":["Expected start of a property name or value, but instead reached end of data. Path: $ | LineNumber: 0 | BytePositionInLine: 22."],"request":["The request field is required."]},"traceId":"00-e5dd7d985ae1b5956b6e6b2a0c9dd329-db1a6ad44cf50dd1-00"}
 


  Passed Un_id_que_no_existe_404 [64 ms]
  Standard Output Messages:
 > GET /api/tramos/00000000-0000-0000-0000-000000000000
 < 404 Not Found
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-e0be5724ad1305e968ecb70f20a2da47-cfd3e386f9a7bf58-00"}
 


> DELETE /api/tramos/00000000-0000-0000-0000-000000000000
< 405 Method Not Allowed
< Allow: GET
< Content-Type: application/problem+json
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.6","title":"Method Not Allowed","status":405,"traceId":"00-542b8831192e742ddb3a988a57aa7006-21c5c3a6e174c97b-00"}


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":1000000}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La progresiva de destino no puede pasar de 999999.999 km.","traceId":"00-3679807a8dd9a4a19fc0974071e58d54-20b4fbbe664ca7af-00"}


> POST /api/tramos
> {"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La ruta RN1234 no existe.","traceId":"00-07dd4ecd1486d123323e0522ea15751a-d52a7c7b7506babb-00"}


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Ripio","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 400 Bad Request
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Superficie":["The Superficie field does not equal any of the values specified in AllowedValuesAttribute."]},"traceId":"00-f98f66b010c125d25e06e06644246e61-4f713ac773c0f3cc-00"}


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 400 Bad Request
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Superficie":["The Superficie field does not equal any of the values specified in AllowedValuesAttribute."]},"traceId":"00-f7e42efc88ece93179cb5746e620d40d-4b5a3cf544af1236-00"}


NUnit Adapter 5.0.0.0: Test execution complete
  Passed Un_verbo_que_el_controlador_no_tiene_405 [79 ms]
  Standard Output Messages:
 > DELETE /api/tramos/00000000-0000-0000-0000-000000000000
 < 405 Method Not Allowed
 < Allow: GET
 < Content-Type: application/problem+json
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.6","title":"Method Not Allowed","status":405,"traceId":"00-542b8831192e742ddb3a988a57aa7006-21c5c3a6e174c97b-00"}
 


  Passed Una_progresiva_fuera_de_rango_422_lo_rechaza_el_dominio_sin_escribir [75 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":1000000}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La progresiva de destino no puede pasar de 999999.999 km.","traceId":"00-3679807a8dd9a4a19fc0974071e58d54-20b4fbbe664ca7af-00"}
 


  Passed Una_ruta_que_no_existe_422_lo_rechaza_el_caso_de_uso_sin_escribir [76 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La ruta RN1234 no existe.","traceId":"00-07dd4ecd1486d123323e0522ea15751a-d52a7c7b7506babb-00"}
 


  Passed Una_superficie_fuera_del_catalogo_400("Ripio") [74 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Ripio","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 400 Bad Request
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Superficie":["The Superficie field does not equal any of the values specified in AllowedValuesAttribute."]},"traceId":"00-f98f66b010c125d25e06e06644246e61-4f713ac773c0f3cc-00"}
 


  Passed Una_superficie_fuera_del_catalogo_400("pavimentada") [64 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 400 Bad Request
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Superficie":["The Superficie field does not equal any of the values specified in AllowedValuesAttribute."]},"traceId":"00-f7e42efc88ece93179cb5746e620d40d-4b5a3cf544af1236-00"}
 



Test Run Failed.
Total tests: 15
     Passed: 14
     Failed: 1
 Total time: 5.3616 Seconds
[rc=1]

===== C: se repone el contrato; estado final

$ cp /tmp/AltaDeTramoRequest.cs src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs
[rc=0]

$ dotnet test tests/EJ-N3.3.Tramos.WebAPI.Tests/EJ-N3.3.Tramos.WebAPI.Tests.csproj --filter "Category=Base"
  Determining projects to restore...
  All projects are up-to-date for restore.
  EJ-N3.3.Tramos.Domain -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Domain/bin/Debug/net10.0/Tramos.Domain.dll
  EJ-N3.3.Tramos.Application -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Application/bin/Debug/net10.0/Tramos.Application.dll
  EJ-N3.3.Tramos.Infrastructure -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Infrastructure/bin/Debug/net10.0/Tramos.Infrastructure.dll
  EJ-N3.3.Tramos.Contracts -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.Contracts/bin/Debug/net10.0/Tramos.Contracts.dll
  EJ-N3.3.Tramos.WebAPI -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.WebAPI/bin/Debug/net10.0/Tramos.WebAPI.dll
  EJ-N3.3.Tramos.WebAPI.Tests -> /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll
Test run for /tmp/repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/tests/EJ-N3.3.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll (.NETCoreApp,Version=v10.0)
A total of 1 test files matched the specified pattern.

Passed!  - Failed:     0, Passed:    15, Skipped:     0, Total:    15, Duration: 3 s - Tramos.WebAPI.Tests.dll (net10.0)
[rc=0]

== Fin (UTC): 2026-12-09 23:31:53
```
