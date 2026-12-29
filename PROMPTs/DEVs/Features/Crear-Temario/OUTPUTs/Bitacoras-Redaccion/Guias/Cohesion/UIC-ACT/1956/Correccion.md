# Corrección · guía 7 a 0.5.3 (1956)

Sáb 19/12 18:40. RG `construccion/2.3`, HEAD `62f9f15`; status al empezar: las 19 del armado (17 M, 4 D). Respaldo (cp -n): `scratchpad/g7e-respaldo/1956/correccion/`, con logs. **HECHO.**

## Rojos
1. **`EJ-N13.14…Receptor.csproj` L20 decía v0.5.2.** Arreglo fijado por D97 L832. Comprobé en la etiqueta: `v0.5.3` = `48fd43b` y su `Demo/Directory.Build.props` lleva 10.0.16. L20 dice ahora «como el receptor de UICascaron v0.5.3». Diff 1+/1-. **Cerrado.**
2. **G7 L2070 (U-N13.3) decía «las órdenes de arriba hacen `git checkout -q v0.1.3`»**, y L2004 hace v0.5.3. Lo arreglé en la fuente `Guias/07-…/U-N13.3.md` L654. Ahora dice: «Por eso la corrida verde de esta parte es la de `v0.1.3`; las órdenes de arriba hacen `git checkout -q v0.5.3`, donde el recorrido y el contrato coinciden en el puente 2.3.0 (`SALIDA.md`, §14)». En el mismo párrafo, «la cuenta que vale para tu corrida» decía v0.1.3, contra los 219 de L2001; quedó «la cuenta de esta parte; con `v0.5.3`, tu corrida hace 219 (§14)». Base: SALIDA §14 L1597, 219 OK, y en `v0.5.3` `ContratoDelPuente.cs` L18 y `recorrido.mjs` L117 dicen 2.3.0. En G7 ya no queda `checkout -q v0.1.3`. **Cerrado.**

## Armado (en orden)
- armar rc 0: 27 documentos, 0 sin destino, 171 revisiones.
- laminas_rg rc 0: generador reproduce el SVG.
- temario rc 0: 176444, igual que antes.
- prueba_identidad rc 0: 26 comparados, 0 distintos.
- comprobar rc 1: V1 7 en 3 archivos, V2 3 (D13). Es igual a la línea de base; ninguna está en G7.
- correr_todo rc 0: V1 a V9 VERDE, V4 0 rotos.

Status al cerrar: 20 entradas, las 19 de antes más el `.csproj`. G7: 85+/73- contra HEAD.

## Para la presidencia (decisión, no la toqué)
EJ-N13.3 SALIDA L752 nombra las capturas 22 y 28, que están borradas. Es el registro de la 0.5.0. Decidir si lleva una nota.
