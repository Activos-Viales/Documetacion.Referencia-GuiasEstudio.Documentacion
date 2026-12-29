# El ecosistema de IA local de referencia (presidencia, 9/12 08:5x)

Resumen, sin valores, de un ecosistema de IA local que ya funciona y en el que se apoya T-N12.3.5. La fuente es interna: **no se nombra, no se cita y no se copia ningún valor, nombre de contenedor, dirección, puerto ni clave.** Se traslada el patrón con lenguaje propio (carta 019 §1, regla 5; `PLAN` §5.7). En la guía es «el servidor Ollama local» o «tu ecosistema de IA local».

## 1. Los servicios y para qué sirve cada uno

| Servicio | Qué hace | ¿Obligatorio? |
| --- | --- | --- |
| **El motor** (Ollama) | Carga el modelo y responde por su API, que es compatible con la de OpenAI en `/v1`. Va en una red interna que no se publica. | Sí |
| **El gateway** (nginx) | Es el único puerto publicado hacia la máquina. Centraliza los timeouts y deja un log de cada pedido. | Opcional |
| **La interfaz web de chat** | Sirve para chatear con el modelo sin escribir código. Habla con el motor por la red interna. | Opcional |
| **La aplicación** | La del caso (guía 1), que llama al motor por su adaptador (T-N12.3.4). | La del pasante |

Las redes son dos: una interna, sin salida, para el motor, y otra para lo que se publica.

## 2. Las perillas del motor (variables de entorno de Ollama)

Las que usa el ecosistema de referencia; los valores, los mide y los decide cada pasante:
- cuántos modelos quedan cargados a la vez;
- cuánto tiempo queda el modelo en memoria después del último pedido;
- el largo del contexto: más contexto, más memoria;
- la cantidad de hilos de CPU;
- la biblioteca de cálculo (CPU o GPU);
- la atención optimizada.

El servicio también lleva límites de memoria y de CPU, y la GPU como opción.

## 3. Dos lecciones de la casa, para «Problemas frecuentes»

1. **Cuando una sesión larga muere con 504, el que corta es el gateway, no el cliente.** El timeout de lectura del gateway era menor que lo que tardaba una sesión de agente. Se reconoce en el log del gateway: un 504 justo en el valor del timeout, con muy pocos bytes enviados, que son la página de error del propio gateway. Peor todavía: si las cabeceras ya salieron, el gateway registra 200 y corta el stream en silencio.
2. **Con un solo pedido a la vez, los demás esperan mudos.** El motor atiende un pedido por vez, y uno en cola no emite nada mientras espera. Sumada a la lectura del prompt, que también es muda, una sesión de agente puede pasar la hora. No se arregla subiendo el paralelismo: cada pedido en paralelo reserva su propia memoria de contexto. Se arregla con timeouts acordes y midiendo.

Además, la velocidad de generación cae mucho si otro proceso usa la CPU al mismo tiempo, por ejemplo una compilación. La guía enseña a medirla en tokens por segundo.

## 4. La máquina del pasante (quien pidió, 9/12)

Ryzen 5, 16 GB de RAM y placa Radeon; no hay más datos.
- La base es la CPU, con un modelo de la clase 4B (`qwen3.5:4b`, que fija el temario) y el contexto acotado.
- La placa es opcional. Con AMD hace falta ROCm, que tiene requisitos de sistema y de placa. Con Docker en Windows, lo probable es que el motor quede en CPU [SIN VERIFICAR: la guía no tiene una Radeon donde medirlo]. La guía enseña a ver qué usa el motor y a medir.

## 5. Lo que no hace falta

Subir imágenes propias a Docker Hub. El ecosistema de referencia usa sólo imágenes públicas sin modificar; lo propio es la configuración (el compose, las variables y la del gateway).
