import threading  # Importa el módulo threading para crear los hilos.
import queue  # Importa el módulo queue para usar la cola con capacidad limitada.
import time  # Importa el módulo time para simular el tiempo de producción y consumo.

pedidos = queue.Queue(maxsize=5)  # Crea una cola FIFO que como máximo puede tener 5 elementos.

def productor(id_productor, total):  # Define la tarea de cada productor; recibe su identificador y cuántos items pondrá.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo productor.
    for numero in range(1, total + 1):  # Repite diez veces (total=10).
        producto = f"P{id_productor}-{numero}"  # Crea el dato con el identificador del productor y su número.
        print(f"[{nombre}] Intentando poner {producto}...")  # Avisa de que va a intentar insertar el dato.
        pedidos.put(producto)  # Inserta el dato; si la cola está llena (5), el hilo se bloquea hasta que haya hueco.
        print(f"[{nombre}] {producto} puesto. Ocupación: {pedidos.qsize()}/5")  # Muestra cuántos elementos hay ahora en la cola.
        time.sleep(0.1)  # Pausa breve para simular el tiempo de fabricación.

def consumidor(total):  # Define la tarea del consumidor; recibe cuántos datos debe procesar.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo consumidor.
    for _ in range(total):  # Procesa veinte datos en total (10 de cada productor).
        producto = pedidos.get()  # Toma un dato de la cola; si está vacía, se bloquea hasta que llegue uno.
        print(f"[{nombre}] Procesando {producto}.")  # Informa del dato que está procesando.
        time.sleep(0.1)  # Pausa breve para simular el tiempo de procesamiento.
        pedidos.task_done()  # Avisa de que el dato ya está procesado (necesario para queue.join()).
    print(f"[{nombre}] Ha procesado los {total} productos.")  # Indica que el consumidor ha terminado su trabajo.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Dos productores, un consumidor y cola de 5 ===")  # Anuncia lo que hace el ejercicio.
    productos_por_productor = 10  # Cada productor pondrá diez datos en la cola.
    total_productos = 20  # El consumidor debe procesar los veinte datos en total.
    productores = []  # Lista para guardar los dos hilos productores.
    for id_productor in (1, 2):  # Crea exactamente dos productores.
        hilo = threading.Thread(target=productor, args=(id_productor, productos_por_productor))  # Pasa su id y la cantidad con args.
        productores.append(hilo)  # Guarda el hilo en la lista de productores.
    consumidor_hilo = threading.Thread(target=consumidor, args=(total_productos,), name="Consumidor")  # Crea el hilo consumidor.

    for hilo in productores:  # Recorre la lista de productores.
        hilo.start()  # Inicia los dos productores al mismo tiempo.
    consumidor_hilo.start()  # Inicia el consumidor, que se bloqueará si la cola está vacía.
    for hilo in productores:  # Recorre otra vez los productores.
        hilo.join()  # El main espera a que los dos productores terminen de poner sus datos.
    consumidor_hilo.join()  # El main espera a que el consumidor procese los veinte datos.
    pedidos.join()  # El main espera a que todos los datos insertados hayan recibido task_done().
    print("[Main] Los 20 productos se han procesado correctamente.")  # Confirma que el trabajo ha terminado.
