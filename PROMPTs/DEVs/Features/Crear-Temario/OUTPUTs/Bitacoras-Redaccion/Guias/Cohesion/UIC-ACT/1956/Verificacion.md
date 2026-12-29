# Verificación · guía 7 a 0.5.3 (1956)

Sáb 19/12 18:36. RG `construccion/2.3`, HEAD `62f9f15`; status: las 19 del armado (17 M, 4 D de capturas 22/28). No escribí en RG.

## Corridas
- correr_todo.py rc 0: V1-V9 VERDE (V1 0, 12 por excepción; V2 0, 3 por D13; V4 rotos 0).
- probar.py rc 0: PASA 16 de 16. Carpeta borrada.
- verificar_todas LG-07 rc 0 (VERDE 11/11); --vacia rc 1 (ROJO), como debe.
- verificar.py pizarras rc 0: «RESULTADO: ok».

## Comprobaciones
- Despacho §9 y D97: Versiones (G7 L95: 0.5.3/48fd43b, compuerta v0.5.2, las 9 SIN VERIFICAR), subida (U-N13.7), estilo (U-N13.3), temario 3 filas, LG-07 2.2, props v0.5.3: aplicados. Falta el `.csproj` (rojo 1).
- Versiones en G7: v0.5.3 ×53; v0.5.2 ×10 (compuerta L4908-L4975, como fija D97, e historial L262); v0.5.0 ×6 (historial, EJ-N13.6 y .14); 0.1.x/0.2.0, historial. Contradicción en L2070 (rojo 2).
- «Diagnóstico» en barra nativa: ninguno; sólo «hasta la 0.5.0» (L1162, L3034). Abiertas tel-3 (menú ⋮: Diagnóstico, Versiones) y tel-4 (2.4.0 build 6, puente 2.3.0, «Actualizar»): coinciden con L1162-L1164.
- Imágenes: 4 enlaces en G7, faltan 0; 35 nombres `capturas/` existen (2 en 01-Clean); README 07-Movil sin enlaces de imagen.
- status: nada fuera de lo que lista Armado.md.
- Construcción: V1 y V2 VERDE; en lo agregado, sin hosts ni palabras de bitácora («carta muerta» es del dominio).

## Rojos
1. `EJ-N13.14…Receptor.csproj` L20 dice «UICascaron v0.5.2»; D97 la pasa a v0.5.3. Declarado en Texto7a. Falta: el cambio y volver a correr el armado.
2. G7 L2070 (U-N13.3): «las órdenes de arriba hacen `git checkout -q v0.1.3`», pero L2004 hace v0.5.3. Ya venía en HEAD, con v0.2.0. Falta: decir que la verde de §4 es la de 0.1.3 y que las órdenes van en v0.5.3.

## Para la presidencia
EJ-N13.3 SALIDA L752 nombra las capturas 22 y 28, borradas. Es el registro de la 0.5.0 (declarado).
