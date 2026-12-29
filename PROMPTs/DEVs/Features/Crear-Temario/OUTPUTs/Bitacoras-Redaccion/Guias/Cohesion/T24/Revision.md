# T24 · Revisión independiente (0.6.0, temario 2.4)

Inicio 19:00: rama construccion/2.7, HEAD 6b9b028; status: 20 M y 18 ??. Sin git de escritura; no corregí nada. P4 = Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-4-Panel.md; G1 = Guias/01-Arquitectura-NET-Clean/.

**Comprobado.** Las 9 citas de MS-EF, MS-API y MS-RM, literales en las páginas abiertas hoy (vista aspnetcore-10.0, actualizadas 2026-12-02). Nada dice que EF Core corra en el navegador. Marca complementario; no entra en rutas del README. SALIDA.md coincide con código, pruebas y versiones; SIN VERIFICAR declarado en README y SALIDA. LG-01E 1.5 contra version-1.4/: sólo cambió lo de D115 (cabezas 14 y 15, leyenda, «(anexo L10)», «(anexo L6)», rótulo, alto del panel E). HC-01E: SVG idéntico al de origen; citada en G1 Arquitectura-NET-Clean.md:43, Anexo-Mapeos-EF-Core.md:102 y T-N2.7.6. Privado: lista V2 sobre 32 archivos de texto, 0; palabras de bitácora, hosts, rutas, claves, 0. Temario: 357 filas de tema = CHANGELOG.

## P0: 0

## P1: 4
1. **P4:861, 868 y 918.** WebAssembly también se prerenderiza en el servidor por defecto; MS-API, misma sección: «When using the interactive WebAssembly and Auto render modes, components are prerendered by default […] should be designed so that they run successfully from both the client and the server». La plantilla de WebAssembly (cliente tipado solo) falla en el prerenderizado si el servidor no registra el servicio. Corrección: la interfaz vale para WebAssembly y Auto, o se desactiva el prerenderizado («you also have the option of disabling prerendering»); decirlo en la tabla y en la parte 4.
2. **P4:846 y 872, «igual que hoy».** Hoy la llamada sale del servidor del panel (PdC-2: loopback). Desde el navegador, la API tiene que ser alcanzable por él y admitir el origen (MS-API: «Blazor WebAssembly apps are often prevented from making direct calls across origins to web APIs due to […] (CORS) security»), y la credencial cambia de lugar. La pregunta de P4:947 («¿Qué archivo cambiaría?») no tiene respuesta en el texto. Corrección: «por la API, como hoy; cambia desde dónde sale la llamada», con esas tres consecuencias.
3. **README.md:33, 80 y 91** (sin tocar): dice temario 2.3 y vigente 0.5.0. Corrección: 2.4 y 0.6.0.
4. **G1 LG-01.def.json:1555.** La banda dice «N3 y N4 · … 55 temas»; con T-N4.1.3 son 56 (22 + 34), y la cabecera dice 128. Corrección: 56, y que el verificador sume las bandas.

## P2: 6
5. P4:856: «la primera pasada siempre la arma el servidor»; es por defecto y se puede desactivar. «Por defecto».
6. P4:893-898 y 931: «los nombres son los del caso», pero `ContextoVial` y «Vial» no existen en el repo (el caso usa `TramosDbContext` y «Tramos»); `IConsultaDeTramos` trae otra firma que en EJ-N4.22 (`ListarPorRutaAsync`, `TramoResumen`) y que en P4:4898. Alinear con el ejemplo.
7. EJ-N4.22 README.md:21 y 27-29: los enlaces sin `?view=aspnetcore-10.0` abren hoy la versión 11. Agregar la vista.
8. P4:990: MS-RM remite a T-N4.1.1 por su URL; como consulta suelta, ponerla acá.
9. G1 LG-01E.def.json:665, 669 y 673: «(L55)», «(L57)», «(L88)» quedan sin «anexo» (declarado); HC-01E.def.json:236 y 252 siguen con «(L10)» y «(L6)» más una nota. Unificar.
10. Ya estaba: LG-01, banda N2 «30 temas» y la guía tiene 34 (38 + 30 + 55 = 123 contra 127). Revisar.

## P3: 2
11. LG-01E.def.json:641: «muestra […] la línea» se lee cortado.
12. LG-01.def.json:1702: el paso 27 no nombra EJ-N4.22.
