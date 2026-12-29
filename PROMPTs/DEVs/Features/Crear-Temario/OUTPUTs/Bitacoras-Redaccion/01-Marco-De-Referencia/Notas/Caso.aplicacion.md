# Caso, aplicación (carta 021 §1.3)

`CDE` pasa de 0.1 a 0.2 (31.291 caracteres, antes 27.966). Sin cómputo. Cada hallazgo se verificó contra la fuente antes de aplicarlo.

| # | Decisión | Qué se hizo y por qué |
| --- | --- | --- |
| 1 P1 | Aplicado | HC-2: el «Estado del código» dice 422 por el puerto de Application y la base como segunda defensa (H4; `AltaDeTramoHandler.cs:28` ya llama `ExisteAsync`). §4.3, «Ruta del tramo»: «Caso de uso (422); la base, segunda defensa». **Pendiente de corrida:** la `SALIDA.md` de EJ-N3.3 todavía muestra 500 con `RN1234`. La recaptura de la cadena que crece tiene que dar 422 |
| 2 P2 | Aplicado | Matriz: «No existe (405)» para los niveles 1 y 2; sin identificar, SIN VERIFICAR. Se explica qué quiere decir «No existe» (405, o 404 si no hay dirección) y que el ABM queda en ampliación (`PA:L1578-L1596`, índice L249). HC-1, criterio 2, ajustado |
| 3 P2 | Aplicado en parte | §4, §7 y el párrafo de §7: U-N2.1 enseña a traducirlo a esquema (T-N2.1.4), y escribirlo desde cero no lo enseña ningún tema. Se mantiene U-N2.1 porque `ART` L421 lo dice («El diccionario lo enseña U-N2.1 (P-7)»). **Para la presidencia:** si quiere un tema que enseñe a escribirlo, la tensión está en `ART` (L421 frente a L725) |
| 4 P2 | Aplicado | HC-9: alta, modificación y consulta del tramo con superficie (`PA:L205`), y un criterio de integración contra PostgreSQL con PostGIS real (`PA:L209`) |
| 5 P2 | Aplicado | §8, punto nuevo, «Las reglas que no viven en la base», con lo que sí comprueba (único, CK de superficie, FK, largos) y lo que no, más el ejemplo `RN99990050`/`RH0001`. La equivalencia de unicidad queda condicionada. §4 remite a §8 (índice L259 y L265 del Plan: `PA:L1598-L1605`, `PA:L1663-L1670`) |
| 6 P3 | Aplicado | La normalización vale para códigos y nombres. La superficie va exacta (`AllowedValues`, `AltaDeTramoRequest.cs:15`); `pavimentada` → SIN VERIFICAR por falta de corrida |
| 7 P3 | Aplicado | HC-3, criterio 1, suma el identificador (`TramoResponse(Guid Id, …)`) |
| 8 P3 | Aplicado | Sin «once». Los cuatro primeros están en los 17, y alcantarilla y defensa no. Candidatos «drenaje transversal» (puntual) y «dispositivo de seguridad» (lineal), PROPUESTA DEL REDACTOR, SIN VERIFICAR (`S:indexes/03_DOMINIO.md` L259 y L262) |
| 9 P3 | Aplicado | Ruta y código con dos vías: también los corrige el nivel 2 desde el panel (`PA:L1650-L1653`, índice L263; nivel 2 en el índice L250) |
| 10 P3 | Aplicado | HC-8: criterio de bacheo, con el autor de la identidad (`PA:L208`) |
| 11 P3 | Fuera de rol | **Para la presidencia:** `MR` L224 contradice `ART` §4.3.1 (errata E2) y `CDE` §7. No se toca `MR` |

**Barrido:** en `CDE` no hay anclas `PA:`/`PC:`, repos privados, fases ni turnos. Versión 0.2.0 en el encabezado y en el control de cambios.

**Respaldo de la 0.1** (sólo para comparar): `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/CDE-0.1.md`.
