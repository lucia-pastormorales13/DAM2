import threading  # Importa el módulo threading para los hilos y para threading.local().
import time  # Importa el módulo time para la pausa aleatoria antes de recuperar el dato.
import random  # Importa el módulo random para generar esa pausa aleatoria.

datos_locales = threading.local()  # Contenedor TLS: cada hilo tendrá su propia copia de los atributos que se le añadan.

def guardar_y_recuperar(numero):  # Define la tarea de cada hilo; recibe el número que debe guardar.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo.
    datos_locales.mi_numero = numero  # Guarda el número en el almacenamiento local de ESTE hilo.
    print(f"[{nombre}] He guardado mi número: {datos_locales.mi_numero}")  # Muestra el valor recién guardado.
    espera = random.uniform(0.1, 0.5)  # Genera una pausa aleatoria para que los hilos se intercalen.
    time.sleep(espera)  # Duerme durante la pausa aleatoria; otros hilos guardarán sus datos mientras tanto.
    recuperado = datos_locales.mi_numero  # Recupera el valor desde el almacenamiento local de ESTE hilo.
    print(f"[{nombre}] Tras {espera:.2f} s recupero mi número: {recuperado}")  # Muestra el valor recuperado.
    if recuperado == numero:  # Comprueba que el valor recuperado es el que este hilo guardó.
        print(f"[{nombre}] Verificado: mis datos están aislados de los demás hilos.")  # Confirma el aislamiento.
    else:  # Si no coinciden, otro hilo habría sobrescrito el dato.
        print(f"[{nombre}] ERROR: he accedido al dato de otro hilo.")  # Informa del error de aislamiento.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Thread Local Storage (threading.local) ===")  # Anuncia lo que hace el ejercicio.
    hilos = []  # Lista para guardar los tres hilos.
    for numero in (1, 2, 3):  # Crea un hilo para cada uno de los tres números.
        hilo = threading.Thread(target=guardar_y_recuperar, args=(numero,))  # Crea el hilo con su número como argumento.
        hilos.append(hilo)  # Guarda el hilo en la lista.

    for hilo in hilos:  # Recorre la lista de hilos.
        hilo.start()  # Inicia los tres hilos, cada uno con su propio espacio local.
    for hilo in hilos:  # Recorre otra vez la lista.
        hilo.join()  # El main espera a que los tres terminen.
    print("[Main] Todos los hilos han recuperado su propio valor.")  # Confirma que ningún hilo sobrescribió el dato de otro.
