# Barrido de G5 (g5)

sáb 12/12/2026 19:45 -03 · origin/main `b54d991`..construccion/escritura `5593d63`: 57 commits, 5367 archivos.

**NO PASA**: hay un mensaje de commit con un término de la lista V2 (ver Arreglos).

**1 · V1 a V9**
| Qué | Cuántos | Resultado |
|---|---|---|
| correr_todo.py sobre el árbol actual | 9 | 9 VERDE |

**2 · Mensajes** (`git log --format=%B`, lista V2 en memoria y patrones de V1)
| Qué | Cuántos | Resultado |
|---|---|---|
| Mensajes | 57 | 2 hallazgos |
| e822ddf, «fase 1137» | 1 | aceptado (D54) |
| 7630ca0 | 1 | **NO PASA**: término V2, clase repo u organización privada (el mismo de D13) |
| «sesión» en el sentido del dominio | 5 | no es de la bitácora |

**3 · Capturas** (Ejemplos/, Integracion/)
| Qué | Cuántos | Resultado |
|---|---|---|
| PNG, gemelos por sha256 | 146 → 143 | las 143 abiertas (43 hojas) |
| Hosts, IP, rutas, personas, cuentas, tokens | 0 | sólo 127.0.0.1, usuario@ejemplo.test, nombres de ejemplo, token tapado, dirección tapada |

**4 · Tamaños y binarios**
| Qué | Cuántos | Resultado |
|---|---|---|
| Más de 50 MB | 0 | el mayor, LG-01.png: 14,7 MiB |
| Total / PNG | 163,3 / 135,2 MiB (220 PNG) | D54 dice unos 117: cifra para corregir |
| Zip y kmz por dentro, qgs | 4 + 3 | sin datos (qgs: usuario «ubuntu» del contenedor) |
| Texto que V1-V9 no leen (.mjs, .qgs, .env.example…) | 81 | V1 y V2: 0; sólo loopback y claves de ejemplo |

**5 · Etiquetas**
| Qué | Cuántos | Resultado |
|---|---|---|
| id1-i1..i5, id2c-i1..i3 citadas | 8 (184 menciones) | existen en local; en origin, 0 |
| Apuntan a la rama | 7 de 8 | id1-i1 → `fd95a76`, commit lateral (despacho 1157: «No se toca»); V1/V2: 0 |
| Autores | 58 | Claude noreply |

**6 · README y CHANGELOG**
| Qué | Cuántos | Resultado |
|---|---|---|
| CHANGELOG L6: 0.1.0 · temario 2.1.3; README L33, L78, L89 | 2 | coherentes; nada de la construcción (V1 0, V8 verde) |

## Arreglos
1. **7630ca0** (mensaje, renglón 1). Si se reescribe, cambian los SHA de los 39 commits siguientes, que las guías citan. Lo decide la presidencia: o lo deja como D54 (con la razón de D13), o lo reescribe. Sin una de las dos, G5 no pasa.
2. **id1-i1 fuera de la rama.** Al subir la etiqueta, `fd95a76` llega al repo público sin estar en main. El contenido está limpio, pero el criterio pide un commit de la rama. Va escrito en D54 (presidencia).
3. **D54:** el peso de los PNG es 135 MiB, no 117 (presidencia; no frena).

`git status --porcelain | wc -l` → 0 · `git rev-parse --short HEAD` → 5593d63
