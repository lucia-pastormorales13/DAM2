import threading  # Importa el módulo threading para crear los hilos y usar la Barrier.
import time  # Importa el módulo time para simular la duración de la fase 1.

barrera = threading.Barrier(4)  # Barrera para 4 hilos (parties): ninguno pasa hasta que lleguen los cuatro.

def procesar(id_hilo, tiempo_fase1):  # Define la tarea; recibe el id y el tiempo que tarda su fase 1.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo.
    print(f"[{nombre}] (Hilo {id_hilo}) Fase 1: procesando durante {tiempo_fase1} s.")  # Avisa de que empieza la fase 1 mostrando su id.
    time.sleep(tiempo_fase1)  # Simula una fase 1 de duración distinta para cada hilo.
    print(f"[{nombre}] Fase 1 terminada. Esperando en la barrera.")  # Avisa de que llega a la barrera.
    try:  # Prepara el manejo de errores si la barrera se rompe.
        llegada = barrera.wait()  # Se bloquea hasta que los 4 hilos lleguen; devuelve el índice de llegada (0 = el primero).
        print(f"[{nombre}] Los 4 hilos han llegado. Continúo con la fase 2.")  # Avisa de que ya puede continuar.
        if llegada == 0:  # Solo el primer hilo en llegar cumple esta condición.
            print(f"\n[{nombre}] RESUMEN: todos han terminado la fase 1; se inicia la fase 2.\n")  # Imprime el resumen una sola vez.
        print(f"[{nombre}] Fase 2: trabajo final del hilo.")  # Simula la fase 2, que ya pueden hacer todos.
    except threading.BrokenBarrierError:  # Se ejecuta si la barrera se ha roto (por ejemplo, por un timeout).
        print(f"[{nombre}] Error: la barrera se ha roto.")  # Informa del error en este hilo.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== 4 hilos sincronizados con Barrier ===")  # Anuncia lo que hace el ejercicio.
    hilos = []  # Lista para guardar los cuatro hilos.
    for i in range(4):  # Crea cuatro hilos numerados del 0 al 3.
        tiempo = i + 1  # Asigna tiempos distintos de fase 1: 1, 2, 3 y 4 segundos.
        hilo = threading.Thread(target=procesar, args=(i, tiempo))  # Crea el hilo con su id y su tiempo.
        hilos.append(hilo)  # Guarda el hilo en la lista.

    for hilo in hilos:  # Recorre la lista de hilos.
        hilo.start()  # Inicia los cuatro hilos al mismo tiempo.
    for hilo in hilos:  # Recorre otra vez la lista.
        hilo.join()  # El main espera a que los cuatro hilos terminen la fase 2.
    print("[Main] Los cuatro hilos han completado ambas fases.")  # Confirma que la sincronización ha terminado.
