import threading  # Importa el módulo threading para la clase Thread, enumerate() y los hilos.
import time  # Importa el módulo time para las pausas de las tareas y del monitor.

class Worker(threading.Thread):  # Define una clase que hereda de Thread para encapsular un hilo propio.
    def __init__(self, nombre, num_tareas):  # Constructor que recibe el nombre del hilo y cuántas tareas hará.
        super().__init__()  # Inicializa la clase padre Thread antes de usar sus atributos.
        self.name = nombre  # Guarda el nombre del worker en el atributo name heredado de Thread.
        self.num_tareas = num_tareas  # Guarda el número de tareas que debe ejecutar este worker.

    def run(self):  # Sobrescribe run(): es lo que se ejecutará automáticamente al llamar a start().
        for tarea in range(1, self.num_tareas + 1):  # Recorre las tareas asignadas a este worker.
            print(f"[{self.name}] Ejecutando la tarea {tarea} de {self.num_tareas}.")  # Muestra la tarea que está ejecutando.
            time.sleep(0.5)  # Pausa entre tareas para simular el trabajo.
        print(f"[{self.name}] Todas sus tareas han terminado.")  # Avisa de que este worker ya ha acabado.

def monitor(etiqueta, *, trabajadores):  # Función del hilo monitor; recibe una etiqueta por args y workers por kwargs.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo monitor.
    while any(trabajador.is_alive() for trabajador in trabajadores):  # Sigue mientras algún worker siga vivo (is_alive()).
        vivos = [hilo.name for hilo in threading.enumerate()]  # Obtiene los nombres de todos los hilos activos con enumerate().
        print(f"[{nombre}] {etiqueta} -> Hilos vivos: {vivos}")  # Muestra la lista de hilos activos.
        time.sleep(0.5)  # Pausa de medio segundo entre monitorizaciones.
    print(f"[{nombre}] Los workers han terminado; el monitor daemon finaliza automáticamente.")  # Avisa de que se acabó la supervisión.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Clase Worker, hilo daemon de monitorización ===")  # Anuncia lo que hace el ejercicio.
    trabajadores = []  # Lista para guardar los tres workers creados.
    for i in range(1, 4):  # Crea tres workers.
        trabajador = Worker(f"Worker-{i}", i + 1)  # El worker 1 hace 2 tareas, el 2 hace 3 y el 3 hace 4.
        trabajadores.append(trabajador)  # Guarda el worker en la lista.
    monitor_hilo = threading.Thread(target=monitor, args=("Monitorizando",), kwargs={"trabajadores": trabajadores}, name="Monitor", daemon=True)  # Crea el monitor como daemon y le pasa args y kwargs.

    for trabajador in trabajadores:  # Recorre la lista de workers.
        trabajador.start()  # start() llama automáticamente a su método run() en un hilo nuevo.
    monitor_hilo.start()  # Inicia el hilo daemon de monitorización.

    for trabajador in trabajadores:  # Recorre otra vez los workers.
        trabajador.join()  # El main espera a que los tres workers terminen (son no daemon).
    print("[Main] El main termina; el monitor daemon se interrumpe automáticamente.")  # El daemon se cerrará al salir del programa.
