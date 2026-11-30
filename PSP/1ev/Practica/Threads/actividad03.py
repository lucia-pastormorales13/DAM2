import threading  # Importa el módulo threading para crear los hilos y usar el Lock.
import time  # Importa el módulo time para simular trabajo dentro de la sección crítica.

contador = 0  # Variable global compartida por los dos hilos.
bloqueo = threading.Lock()  # Lock que garantiza mutual exclusión (solo un hilo en la sección crítica).

def incrementar():  # Define la tarea que incrementa el contador compartido.
    global contador  # Declara global para modificar la variable compartida; si no, Python la crearía local.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo que está incrementando.
    for _ in range(5):  # Cada hilo incrementa el contador cinco veces.
        with bloqueo:  # Adquiere el lock automáticamente al entrar y lo libera al salir, incluso si hay error.
            temporal = contador  # Lee el valor actual del contador dentro de la sección crítica.
            time.sleep(0.01)  # Simula un procesamiento para aumentar la posibilidad de condición de carrera.
            contador = temporal + 1  # Escribe el nuevo valor; nadie más puede leerlo mientras tanto.
            print(f"[{nombre}] Contador = {contador}")  # Muestra el valor ya actualizado dentro de la sección crítica.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Contador compartido con Lock ===")  # Anuncia lo que hace el ejercicio.
    hilo1 = threading.Thread(target=incrementar, name="A")  # Crea el primer hilo con nombre "A".
    hilo2 = threading.Thread(target=incrementar, name="B")  # Crea el segundo hilo con nombre "B".
    hilo1.start()  # Inicia el hilo A.
    hilo2.start()  # Inicia el hilo B.
    hilo1.join()  # El main espera a que termine el hilo A.
    hilo2.join()  # El main espera a que termine el hilo B.
    print(f"Valor final del contador: {contador}")  # Muestra el resultado: 5 incrementos por hilo = 10.
