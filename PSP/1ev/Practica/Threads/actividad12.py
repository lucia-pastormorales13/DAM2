import threading  # Importa el módulo threading para crear los hilos y usar Condition.
import time  # Importa el módulo time para añadir un elemento cada segundo.

lista_compartida = []  # Lista global compartida por el hilo que espera y el hilo que añade datos.
condicion = threading.Condition()  # Condition con lock interno para sincronizar ambos hilos.

def esperar_lista():  # Define la tarea del hilo que espera a que la lista tenga 5 elementos.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo esperador.
    with condicion:  # Adquiere automáticamente el lock interno de la Condition.
        while len(lista_compartida) < 5:  # Comprueba la condición en un bucle (por si hay despertares falsos).
            print(f"[{nombre}] Solo hay {len(lista_compartida)} elementos; esperando (wait libera el lock).")  # Informa de la espera.
            condicion.wait()  # Libera el lock y se bloquea hasta que otro hilo llame a notify(); al despertar lo recupera.
        print(f"[{nombre}] Condición cumplida: la lista tiene {len(lista_compartida)} elementos.")  # Muestra que ya puede continuar.
        print(f"[{nombre}] Contenido de la lista: {lista_compartida}")  # Imprime la lista completa cuando se cumple la condición.

def anadir_elementos():  # Define la tarea del hilo que añade un elemento cada segundo.
    global lista_compartida  # Declara global para que quede claro que se trabaja con la variable compartida.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo que añade elementos.
    for numero in range(1, 6):  # Añade exactamente cinco elementos.
        time.sleep(1)  # Espera un segundo entre elementos (Timed Waiting).
        with condicion:  # Adquiere el lock interno antes de modificar la lista compartida.
            lista_compartida.append(numero)  # Añade el número a la lista.
            print(f"[{nombre}] Añadido el elemento {numero} (total {len(lista_compartida)}).")  # Informa del elemento añadido.
            condicion.notify()  # Despierta al hilo que está dentro de condicion.wait().

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Condition: esperar hasta 5 elementos ===")  # Anuncia lo que hace el ejercicio.
    esperador = threading.Thread(target=esperar_lista, name="Esperador")  # Crea el hilo que esperará la condición.
    anadidor = threading.Thread(target=anadir_elementos, name="Anadidor")  # Crea el hilo que añadirá los elementos.
    esperador.start()  # Inicia primero el esperador para que se quede dentro de wait().
    anadidor.start()  # Inicia el productor, que notificará cada segundo.
    esperador.join()  # El main espera a que el esperador vea los 5 elementos.
    anadidor.join()  # El main espera a que el productor termine de añadirlos.
    print("[Main] Ambos hilos han terminado.")  # Confirma que la sincronización se ha completado.
