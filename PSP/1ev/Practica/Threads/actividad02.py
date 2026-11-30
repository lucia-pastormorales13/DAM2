import threading  # Importa el módulo threading para crear los hilos productor y consumidor.
import queue  # Importa el módulo queue para usar una cola segura entre hilos.
import time  # Importa el módulo time para simular el tiempo de trabajo con sleep().

numeros = queue.Queue()  # Crea la cola FIFO compartida donde el productor pondrá los datos.

def productor():  # Define la tarea del hilo que genera los números.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo productor.
    for numero in range(1, 6):  # Genera los cinco números del 1 al 5.
        numeros.put(numero)  # Inserta el número en la cola (put() bloquea si la cola está llena; aquí no hay límite).
        print(f"[{nombre}] Ha producido el número {numero}.")  # Informa del número producido.
        time.sleep(0.2)  # Pausa breve para simular el tiempo que tarda en generar cada número.

def consumidor():  # Define la tarea del hilo que procesa los números.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo consumidor.
    for _ in range(5):  # Procesa exactamente cinco números.
        numero = numeros.get()  # Extrae un número de la cola; si está vacía, el hilo se bloquea hasta que haya datos.
        print(f"[{nombre}] Está procesando el número {numero}.")  # Informa del número que está procesando.
        time.sleep(0.2)  # Pausa breve para simular el procesamiento del dato.
        numeros.task_done()  # Avisa de que este número ya se ha procesado (necesario para queue.join()).

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Productor -> Queue -> Consumidor ===")  # Anuncia lo que hace el ejercicio.
    tp = threading.Thread(target=productor, name="Productor")  # Crea el hilo productor en estado New.
    tc = threading.Thread(target=consumidor, name="Consumidor")  # Crea el hilo consumidor en estado New.
    tp.start()  # Inicia el hilo productor, que empieza a llenar la cola.
    tc.start()  # Inicia el hilo consumidor, que espera si la cola está vacía.
    tp.join()  # El main espera a que el productor termine de poner los cinco números.
    tc.join()  # El main espera a que el consumidor termine de procesarlos.
    numeros.join()  # El main espera a que todos los elementos puestos hayan recibido su task_done().
    print("[Main] Los 5 números se han producido y procesado correctamente.")  # Confirma que la comunicación terminó.
