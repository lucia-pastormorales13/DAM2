import threading  # Importa el módulo threading para los hilos, los Locks y las variables compartidas.
import time  # Importa el módulo time para simular los tiempos de lectura y escritura.

base_datos = "Datos iniciales"  # Variable global compartida que representa la base de datos.
db_lock = threading.Lock()  # Lock de datos: da exclusión mutua a los escritores (y a los lectores entre escrituras).
contador_lock = threading.Lock()  # Lock del contador: protege readers_count cuando se incrementa o decrementa.
readers_count = 0  # Número global de lectores que están leyendo en este momento.

def lector(id_lector):  # Define la tarea de un lector; recibe su identificador.
    global readers_count  # Declara global porque este hilo modifica el contador de lectores.
    with contador_lock:  # Adquiere el lock del contador para actualizar readers_count con seguridad.
        readers_count = readers_count + 1  # Anuncia que hay un lector más dentro.
        if readers_count == 1:  # Solo el primer lector debe bloquear a los escritores.
            db_lock.acquire()  # Adquiere el lock de datos: mientras haya lectores, ningún escritor podrá entrar.
    print(f"[Lector {id_lector}] Leyendo: {base_datos} (lectores activos: {readers_count})")  # Simula la lectura del dato compartido.
    time.sleep(1)  # Pausa que simula el tiempo que tarda la lectura.
    with contador_lock:  # Adquiere otra vez el lock del contador para salir de forma segura.
        readers_count = readers_count - 1  # Anuncia que este lector se va.
        if readers_count == 0:  # El último lector en salir es el responsable de abrir la puerta a los escritores.
            db_lock.release()  # Libera el lock de datos para que pueda entrar un escritor.
    print(f"[Lector {id_lector}] Ha terminado de leer: {base_datos}.")  # Informa de que este lector ha acabado.

def escritor(id_escritor):  # Define la tarea del escritor; recibe su identificador.
    global base_datos  # Declara global porque este hilo sustituye el valor de la base de datos.
    print(f" [Escritor {id_escritor}] Intentando escribir...")  # Avisa de que quiere acceso exclusivo.
    with db_lock:  # Adquiere el lock de datos: nadie más (lector o escritor) puede estar aquí a la vez.
        print(f" [Escritor {id_escritor}] Escribiendo nuevos datos...")  # Avisa de que está escribiendo.
        base_datos = f"Datos modificados por el escritor {id_escritor}"  # Modifica la variable compartida.
        time.sleep(2)  # Pausa que simula una escritura lenta.
    print(f" [Escritor {id_escritor}] Ha terminado de escribir.")  # Informa de que ha liberado el lock de datos.

if __name__ == '__main__':  # Punto de entrada del programa.
    hilos = []  # Lista donde se guardan todos los hilos lectores y escritor.
    for i in range(1, 4):  # Crea los tres primeros lectores (1, 2 y 3).
        lector_hilo = threading.Thread(target=lector, args=(i,))  # Crea el hilo lector con su id.
        hilos.append(lector_hilo)  # Guarda el hilo en la lista.
    escritor_hilo = threading.Thread(target=escritor, args=(1,))  # Crea un único escritor.
    hilos.append(escritor_hilo)  # Lo añade a la lista después de los tres lectores.
    for i in range(4, 6):  # Crea dos lectores más (4 y 5) que llegarán tarde.
        lector_hilo = threading.Thread(target=lector, args=(i,))  # Crea el hilo lector tardío con su id.
        hilos.append(lector_hilo)  # Lo añade al final de la lista.

    for i in range(4):  # Inicia los tres lectores y el escritor.
        hilos[i].start()  # Arranca el hilo correspondiente de la lista.
    time.sleep(2)  # Pequeña pausa para que el escritor llegue después de algunos lectores.
    hilos[4].start()  # Inicia el cuarto lector (tardío).
    hilos[5].start()  # Inicia el quinto lector (tardío).
    for hilo in hilos:  # Recorre todos los hilos.
        hilo.join()  # El main espera a que terminen todos (lectores y escritor).
    print("--- Todos los hilos han terminado. ---")  # Anuncia el final de la simulación.
    print(f"Estado final de la base de datos: {base_datos}")  # Muestra el valor final escrito por el escritor.
