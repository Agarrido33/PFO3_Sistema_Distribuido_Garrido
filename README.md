# PFO N° 3: Rediseño como Sistema Distribuido (Cliente-Servidor)

Este repositorio contiene la resolución de la Propuesta Formativa Obligatoria 3. El objetivo principal del proyecto es la transformación de una arquitectura monolítica hacia un sistema distribuido, utilizando sockets puros en Python y concurrencia mediante el módulo `threading`.

## Diagrama de la Arquitectura
![Diagrama del Sistema Distribuido](diagrama_distribuido.png)

## Estructura del Proyecto

El entregable se divide en dos componentes principales, cumplimentando los requerimientos de la consigna:

1. **Diagrama del Sistema (`diagrama_distribuido.png`):** Representación gráfica (visible arriba) de la arquitectura completa que incluye a los clientes, el balanceador de carga (Nginx/HAProxy), el pool de servidores workers, la cola de mensajes (RabbitMQ) y el almacenamiento distribuido (PostgreSQL/S3).
2. **Implementación en Código:**
   * `servidor_distribuido.py`: Servidor TCP que recibe tareas y las delega a un pool de hilos (workers) para su procesamiento en paralelo sin bloquear el hilo principal.
   * `cliente_distribuido.py`: Cliente de prueba que emula peticiones concurrentes para validar la capacidad de respuesta y distribución de carga del servidor.

---

## Nota sobre el alcance del código (Clase del 01/06)

De acuerdo a lo acordado con el profesor en la clase del **01/06**, se aclara que la entrega de código en Python (`.py`) se enfoca exclusivamente en demostrar el funcionamiento de los sockets y la distribución de tareas usando hilos. 

Las herramientas de infraestructura de producción (como RabbitMQ, Nginx, PostgreSQL o AWS S3) se exponen únicamente a nivel conceptual en el **Diagrama del Sistema**, ya que el docente dio el visto bueno para no implementarlas en código en esta instancia de evaluación.

---

## Instrucciones de Ejecución

Para probar el correcto funcionamiento de la concurrencia y distribución de tareas, se deben ejecutar los scripts en un entorno local siguiendo estos pasos:

1. Abrir una terminal y ejecutar el servidor, el cual quedará a la escucha en el puerto 6000:
   ```bash
   python servidor_distribuido.py
   ```

2. Abrir una segunda terminal en el mismo directorio y ejecutar el script del cliente para lanzar el lote de tareas concurrentes:
   ```bash
   python cliente_distribuido.py
   ```

El servidor emitirá por consola la asignación de cada tarea a un hilo worker independiente, y el cliente recibirá el estado `COMPLETADA` confirmando el éxito del procesamiento.

---
**Autor:** Andrés Garrido - Tecnicatura Superior en Desarrollo de Software