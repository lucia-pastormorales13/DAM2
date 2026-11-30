import threading  # Importa el módulo threading para crear los hilos y usar el Lock.
import time  # Importa el módulo time para pausar entre escrituras.
import random  # Importa el módulo random para generar pausas aleatorias.

ARCHIVO = "log.txt"  # Nombre del fichero compartido donde escribirán los tres hilos.
linea_contador = 0  # Contador global que numera todas las líneas de forma única.
bloqueo_log = threading.Lock()  # Lock que evita que dos hilos escriban a la vez en el fichero.

def escribir_mensajes():  # Define la tarea de cada hilo: escribir cinco mensajes en el log.
    global linea_contador  # Declara global porque este hilo modifica el contador compartido.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo que escribe.
    for _ in range(5):  # Cada hilo escribe cinco mensajes.
        time.sleep(random.uniform(0.05, 0.2))  # Pausa aleatoria para simular trabajo y mezclar los hilos.
        with bloqueo_log:  # Bloquea la sección crítica: nadie más escribe ni cuenta mientras tanto.
            linea_contador += 1  # Incrementa el contador global para obtener un número único.
            numero_linea = linea_contador  # Copia el número en una variable local de este hilo.
            with open(ARCHIVO, "a", encoding="utf-8") as fichero:  # Abre el fichero en modo añadir (no borra lo escrito).
                fichero.write(f"{numero_linea}. [{nombre}] Mensaje de prueba\n")  # Escribe la línea numerada con el nombre del hilo.
        print(f"[{nombre}] Ha escrito la línea {numero_linea}.")  # Informa de la línea escrita (fuera del lock).

if __name__ == '__main__':  # Punto de entrada del programa.
    with open(ARCHIVO, "w", encoding="utf-8") as fichero:  # Abre en modo escritura para vaciar el log de ejecuciones anteriores.
        fichero.write("")  # Escribe una cadena vacía para dejar el fichero limpio.
    print("=== Escritura concurrente en log.txt con Lock ===")  # Anuncia lo que hace el ejercicio.
    hilos = []  # Lista para guardar los tres hilos y poder esperarlos.
    for i in range(1, 4):  # Crea tres hilos numerados del 1 al 3.
        hilo = threading.Thread(target=escribir_mensajes, name=f"Escritor-{i}")  # Crea el hilo con su nombre.
        hilos.append(hilo)  # Guarda el hilo en la lista.

    for hilo in hilos:  # Recorre la lista de hilos.
        hilo.start()  # Inicia los tres hilos, que empiezan a escribir de forma concurrentemente segura.
    for hilo in hilos:  # Recorre otra vez la lista.
        hilo.join()  # El main espera a que los tres terminen antes de leer el fichero.

    print("\n=== Contenido final de log.txt ===")  # Anuncia la lectura del fichero.
    with open(ARCHIVO, "r", encoding="utf-8") as fichero:  # Abre el fichero en modo lectura.
        for linea in fichero:  # Recorre cada línea escrita en el orden del fichero.
            print(linea, end="")  # Muestra la línea; end="" evita añadir un salto de línea extra.
    print(f"\nTotal de líneas escritas: {linea_contador}")  # Comprueba que se han escrito 3 hilos x 5 mensajes = 15.
