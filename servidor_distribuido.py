import socket
import threading
import time
import json

# Configuración del servidor distribuido
HOST = '127.0.0.1'
PUERTO = 6000

def atender_cliente(conexion, direccion):
    print(f"\n[WORKER] Hilo asignado para atender a: {direccion}")
    try:
        # Recibimos la tarea del cliente
        datos = conexion.recv(1024).decode('utf-8')
        if datos:
            tarea = json.loads(datos)
            id_tarea = tarea.get("id")
            descripcion = tarea.get("descripcion")
            
            print(f"[PROCESANDO] Worker ejecutando Tarea #{id_tarea}: '{descripcion}'")
            
            # Simulamos el tiempo de procesamiento en el sistema distribuido
            time.sleep(2) 
            
            # Preparamos la respuesta de éxito
            respuesta = {
                "estado": "COMPLETADA",
                "tarea_id": id_tarea,
                "mensaje": f"Tarea '{descripcion}' procesada con éxito por el worker distribuido."
            }
            conexion.sendall(json.dumps(respuesta).encode('utf-8'))
    except Exception as e:
        print(f"[ERROR] Hubo un problema en el worker con {direccion}: {e}")
    finally:
        conexion.close()
        print(f"[WORKER] Conexión finalizada con {direccion}. Hilo liberado al pool.")

def iniciar_servidor():
    # Creamos el socket TCP
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PUERTO))
    servidor.listen()
    print(f"=== SERVIDOR DISTRIBUIDO INICIADO ===")
    print(f"Escuchando peticiones en {HOST}:{PUERTO}...")
    print("Esperando que los clientes envíen tareas a la cola...")

    try:
        while True:
            # Aceptamos conexiones entrantes
            conexion, direccion = servidor.accept()
            
            # Arquitectura Distribuida: Delegamos la tarea a un nuevo hilo --> Pool de Workers
            hilo_worker = threading.Thread(target=atender_cliente, args=(conexion, direccion))
            hilo_worker.start()
    except KeyboardInterrupt:
        print("\n Apagando el servidor distribuido...")
    finally:
        servidor.close()

if __name__ == '__main__':
    iniciar_servidor()