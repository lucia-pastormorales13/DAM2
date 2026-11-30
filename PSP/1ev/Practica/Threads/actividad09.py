import threading  # Importa el módulo threading para crear los hilos y usar el Semaphore.
import time  # Importa el módulo time para simular el uso del recurso.

impresora = threading.Semaphore(2)  # Semáforo con contador 2: solo dos hilos pueden usar la impresora a la vez.

def usar_impresora(id_hilo):  # Define la tarea de cada hilo que quiere imprimir.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo.
    print(f"[{nombre}] (Hilo {id_hilo}) Esperando para usar la impresora.")  # Avisa de que espera su turno usando su id.
    with impresora:  # Adquiere el semáforo (reduce el contador) y lo libera automáticamente al salir.
        print(f"[{nombre}] Imprimiendo... (usuarios simultáneos: 2 como máximo)")  # Avisa de que está usando el recurso.
        time.sleep(3)  # Simula los 3 segundos que tarda en imprimir.
        print(f"[{nombre}] Termina de imprimir y libera el semáforo.")  # Avisa de que va a salir de la sección crítica.
    print(f"[{nombre}] Ha finalizado.")  # Se ejecuta después de liberar el semáforo.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== 5 hilos, impresora compartida con Semaphore(2) ===")  # Anuncia lo que hace el ejercicio.
    hilos = []  # Lista para guardar los cinco hilos.
    for i in range(1, 6):  # Crea cinco hilos numerados del 1 al 5.
        hilo = threading.Thread(target=usar_impresora, args=(i,), name=f"Hilo-{i}")  # Crea el hilo con su id y su nombre.
        hilos.append(hilo)  # Guarda el hilo en la lista.

    for hilo in hilos:  # Recorre la lista de hilos.
        hilo.start()  # Inicia los cinco hilos; dos entrarán y los demás esperarán.
    for hilo in hilos:  # Recorre otra vez la lista.
        hilo.join()  # El main espera a que los cinco terminen de imprimir.
    print("[Main] Los cinco hilos han usado la impresora.")  # Confirma que todos han terminado.
