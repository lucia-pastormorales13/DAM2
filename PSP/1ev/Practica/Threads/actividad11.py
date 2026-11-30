import threading  # Importa el módulo threading para crear los hilos y usar el RLock.
import time  # Importa el módulo time para pausar en cada nivel de la recursión.

rlock = threading.RLock()  # RLock compartido: el mismo hilo puede adquirirlo varias veces sin bloquearse.

def cuenta_atras(n):  # Define la función recursiva que cuenta desde n hasta 1.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo que está ejecutando este nivel.
    with rlock:  # Adquiere el RLock en este nivel; al salir libera una sola adquisición.
        if n > 0:  # Comprueba si todavía quedan números por imprimir.
            print(f"[{nombre}] Nivel de recursión: adquiere RLock, número {n}.")  # Muestra el número y que este nivel tiene el lock.
            time.sleep(0.1)  # Pausa breve para dar tiempo a que el otro hilo intente adquirir el RLock.
            cuenta_atras(n - 1)  # Llama recursivamente a la función con el número siguiente (adquiere el mismo RLock otra vez).
            print(f"[{nombre}] Nivel {n}: libera una adquisición del RLock.")  # Muestra que este nivel termina y libera su adquisición.
        else:  # Se llega aquí cuando n ya es 0.
            print(f"[{nombre}] Cuenta atrás terminada.")  # Indica que la recursión ha finalizado.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Cuenta atrás recursiva con RLock ===")  # Anuncia lo que hace el ejercicio.
    hilo1 = threading.Thread(target=cuenta_atras, args=(3,), name="Corto")  # Crea el hilo que cuenta desde 3.
    hilo2 = threading.Thread(target=cuenta_atras, args=(5,), name="Largo")  # Crea el hilo que cuenta desde 5.
    hilo1.start()  # Inicia el primer hilo: adquiere el RLock tantas veces como niveles tenga.
    hilo2.start()  # Inicia el segundo hilo: esperará a que el primero libere completamente el RLock.
    hilo1.join()  # El main espera a que el primer hilo termine toda su recursión.
    hilo2.join()  # El main espera a que el segundo hilo termine toda su recursión.
    print("[Main] Ningún hilo se ha bloqueado a sí mismo y ambos han terminado.")  # Verifica que no hay deadlock propio.
