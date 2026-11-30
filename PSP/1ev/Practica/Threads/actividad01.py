import threading    # Importa el módulo threading para crear y gestionar hilos.
import time         # Importa el módulo time para medir el tiempo y para sleep().

def tarea(retardo):  # Define la función que ejecutará cada hilo; recibe su tiempo de espera.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo que está ejecutando ahora esta función.
    print(f"[{nombre}] Empieza y duerme {retardo} segundo(s).")  # Muestra el inicio de la tarea del hilo.
    time.sleep(retardo)  # Bloquea este hilo durante su retardo (estado Timed Waiting).
    print(f"[{nombre}] Termina.")  # Muestra que este hilo ha finalizado su tarea.

if __name__ == '__main__':  # Punto de entrada: solo se ejecuta si este archivo es el principal.
    print("=== 1. Ejecución con start() (concurrente) ===")  # Anuncia la primera versión del programa.
    hilos = []  # Lista vacía para guardar las referencias de los tres hilos.
    for retardo in (1, 2, 3):  # Recorre los tres retardos distintos, uno por hilo.
        hilo = threading.Thread(target=tarea, args=(retardo,))  # Crea un hilo nuevo (estado New) con su función y su argumento.
        hilos.append(hilo)  # Añade el hilo a la lista para poder esperarlo después.

    inicio_start = time.time()  # Guarda el instante de inicio de la versión con start().
    for hilo in hilos:  # Recorre la lista de hilos creados.
        hilo.start()  # start() crea el hilo real y ejecuta tarea() en él; el main sigue (concurrencia).
    print(f"Hilos activos durante start(): {threading.active_count()}")  # Cuenta los hilos activos: 3 hilos + el principal = 4.
    for hilo in hilos:  # Recorre otra vez la lista de hilos.
        hilo.join()  # El hilo principal se bloquea hasta que cada hilo termina.
    tiempo_start = time.time() - inicio_start  # Calcula el tiempo total de la versión concurrente.
    print(f"Tiempo total con start(): {tiempo_start:.2f} s\n")  # Muestra el tiempo; será aproximadamente el mayor retardo (3 s).

    print("=== 2. Ejecución con run() (secuencial) ===")  # Anuncia la segunda versión del programa.
    hilos_run = []  # Lista nueva porque un hilo terminado no se puede volver a iniciar.
    for retardo in (1, 2, 3):  # Recorre otra vez los tres retardos.
        hilo = threading.Thread(target=tarea, args=(retardo,))  # Crea otro hilo (estado New) con la misma función.
        hilos_run.append(hilo)  # Guarda el hilo en la nueva lista.

    inicio_run = time.time()  # Guarda el instante de inicio de la versión con run().
    for hilo in hilos_run:  # Recorre los hilos de la segunda lista.
        hilo.run()  # run() ejecuta la función en el hilo principal: no hay concurrencia y bloquea al main.
    print(f"Hilos activos durante run(): {threading.active_count()}")  # Solo está activo el hilo principal, porque run() no crea hilos nuevos.
    tiempo_run = time.time() - inicio_run  # Calcula el tiempo total de la versión secuencial.
    print(f"Tiempo total con run(): {tiempo_run:.2f} s\n")  # Muestra el tiempo; será la suma de los retardos (6 s).

    print("=== Comparación ===")  # Anuncia la comparación final de ambos tiempos.
    print(f"start(): {tiempo_start:.2f} s | run(): {tiempo_run:.2f} s")  # Muestra los dos tiempos juntos.
    print(f"Con start() los hilos duermen a la vez; con run() duermen uno detrás de otro.")  # Explica la diferencia de comportamiento.
