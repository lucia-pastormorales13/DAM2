import threading  # Importa el módulo threading para los hilos, el Lock y el Event.
import time  # Importa el módulo time para la pausa entre turnos.
import random  # Importa el módulo random para avanzar un número aleatorio de pasos.

META = 100  # Número de pasos que hay que alcanzar para ganar la carrera.
fin_carrera = threading.Event()  # Event compartido que se activa cuando ya hay ganador.
bloqueo_ganador = threading.Lock()  # Lock que protege la variable ganador.
ganador = None  # Variable global que guardará el nombre del primer hilo que llegue a la meta.

def corredor():  # Define la tarea de cada hilo corredor.
    global ganador  # Declara global porque este hilo puede modificar la variable ganador.
    nombre = threading.current_thread().name  # Obtiene el nombre del corredor.
    pasos = 0  # Contador local de pasos de este corredor (no se comparte).
    while not fin_carrera.is_set():  # Repite turnos mientras el Event no indique que la carrera ha terminado.
        avance = random.randint(1, 10)  # Genera un avance aleatorio entre 1 y 10 pasos.
        pasos += avance  # Suma el avance al total de pasos de este corredor.
        print(f"[{nombre}] Avanza {avance} y lleva {pasos} pasos.")  # Informa del avance del turno.
        time.sleep(0.05)  # Pausa corta entre turnos para simular el tiempo de cada paso.
        if pasos >= META:  # Comprueba si este corredor ha llegado o superado la meta.
            with bloqueo_ganador:  # Entra en la sección crítica: solo un corredor puede declararse ganador.
                if ganador is None:  # Comprueba que todavía no se haya declarado otro ganador.
                    ganador = nombre  # Guarda el nombre de este corredor como ganador.
                    print(f"*** [{nombre}] HA LLEGADO PRIMERO Y GANA LA CARRERA ***")  # Anuncia al ganador único.
                    fin_carrera.set()  # Activa el Event para que los demás corredores se detengan.
            break  # Sale del bucle: este corredor ya ha terminado la carrera.
    print(f"[{nombre}] Se detiene con {pasos} pasos.")  # Muestra cuándo termina cada corredor.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Carrera de 5 hilos con Lock y Event ===")  # Anuncia lo que hace el ejercicio.
    hilos = []  # Lista para guardar los cinco corredores.
    for i in range(1, 6):  # Crea cinco corredores numerados del 1 al 5.
        hilo = threading.Thread(target=corredor, name=f"Corredor-{i}")  # Crea el hilo con su nombre.
        hilos.append(hilo)  # Guarda el hilo en la lista.

    for hilo in hilos:  # Recorre la lista de corredores.
        hilo.start()  # Inicia los cinco corredores a la vez.
    for hilo in hilos:  # Recorre otra vez la lista.
        hilo.join()  # El main espera a que todos los corredores se hayan detenido.
    print(f"Ganador final: {ganador} | ¿Carrera terminada? {fin_carrera.is_set()}")  # Muestra al ganador y el estado del Event.
