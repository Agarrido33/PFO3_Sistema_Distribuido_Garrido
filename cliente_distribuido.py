import socket
import json
import threading
import time

HOST = '127.0.0.1'
PUERTO = 6000

def enviar_tarea(id_tarea, descripcion):
    try:
        # Creamos el socket para conectar con el balanceador/servidor
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PUERTO))
        
        # Armamos el paquete de la tarea en formato JSON
        tarea = {"id": id_tarea, "descripcion": descripcion}
        cliente.sendall(json.dumps(tarea).encode('utf-8'))
        
        # Esperamos la respuesta del worker
        respuesta_sabor = cliente.recv(1024).decode('utf-8')
        respuesta = json.loads(respuesta_sabor)
        
        print(f"\n[CLIENTE] Respuesta recibida para Tarea #{id_tarea}:")
        print(f" -> Estado: {respuesta['estado']}")
        print(f" -> Mensaje: {respuesta['mensaje']}")
        
    except ConnectionRefusedError:
        print(f"[ERROR] No se pudo conectar al servidor distribuido. ¿Está corriendo?")
    finally:
        cliente.close()

if __name__ == '__main__':
    print("=== CLIENTE DE SISTEMAS DISTRIBUIDOS ===")
    print("Preparando lote de tareas concurrentes para enviar al servidor...\n")
    time.sleep(1)

    # Definimos una lista de tareas para simular carga
    lista_tareas = [
        (1, "Sincronizar base de datos PostgreSQL"),
        (2, "Subir capturas de evidencia a almacenamiento S3"),
        (3, "Procesar cola de mensajes RabbitMQ"),
        (4, "Actualizar panel de control del cliente")
    ]

    hilos_clientes = []

    for id_t, desc in lista_tareas:
        hilo = threading.Thread(target=enviar_tarea, args=(id_t, desc))
        hilos_clientes.append(hilo)
        hilo.start()
        time.sleep(0.3) # Un pequeño delay para ver el orden en la consola

    # Esperamos que terminen todos los envíos
    for hilo in hilos_clientes:
        hilo.join()

    print("\n=== Todas las tareas del lote fueron enviadas y procesadas ===")