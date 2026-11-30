import concurrent.futures  # Importa el módulo que contiene ThreadPoolExecutor para usar un pool de hilos.
import threading  # Importa el módulo threading para mostrar el nombre del hilo de trabajo.
import time  # Importa el módulo time para medir el tiempo total de la ejecución.

TOTAL = 1_000_000  # Cantidad de números que se van a sumar (del 1 al 1.000.000).
PARTES = 4  # Número de partes en las que se divide la lista y número de hilos del pool.

def suma_parte(rango):  # Define la tarea que suma un rango de números.
    inicio, fin = rango  # Extrae el inicio y el fin del rango recibido.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo del pool que ejecuta esta tarea.
    suma = 0  # Inicializa la suma parcial en 0 (elemento neutro de la suma).
    for numero in range(inicio, fin):  # Recorre todos los números del rango, sin incluir fin.
        suma += numero  # Acumula el número actual en la suma parcial.
    print(f"[{nombre}] Rango {inicio}-{fin - 1}: suma parcial = {suma}")  # Muestra la suma parcial calculada por este hilo.
    return suma  # Devuelve la suma parcial al Future para que el main la sume a las demás.

if __name__ == '__main__':  # Punto de entrada del programa.
    print("=== Suma de 1 a 1.000.000 con ThreadPoolExecutor ===")  # Anuncia lo que hace el ejercicio.
    tamano = TOTAL // PARTES  # Calcula el tamaño de cada parte (250.000 números por parte).
    rangos = []  # Lista vacía donde se guardarán los rangos de suma.
    for inicio in range(1, TOTAL + 1, tamano):  # Recorre del 1 al 1.000.000 de 250.000 en 250.000.
        fin = min(inicio + tamano, TOTAL + 1)  # Ajusta el final del último rango para no pasarse del millón.
        rangos.append((inicio, fin))  # Añade el rango (inicio, fin) a la lista de tareas.

    inicio_tiempo = time.time()  # Guarda el instante en que empieza el cálculo paralelo.
    with concurrent.futures.ThreadPoolExecutor(max_workers=PARTES) as executor:  # Crea un pool con 4 hilos y lo cierra al terminar.
        resultados = executor.map(suma_parte, rangos)  # Envía los 4 rangos al pool y recibe las sumas en orden.
    total = 0  # Inicializa la suma final en 0.
    for parcial in resultados:  # Recorre las sumas parciales devueltas por el pool.
        total += parcial  # Suma cada resultado parcial al total.
    tiempo_total = time.time() - inicio_tiempo  # Calcula cuánto ha tardado el cálculo con hilos.

    print(f"Suma total obtenida: {total}")  # Muestra la suma de todos los números.
    print(f"Resultado esperado (TOTAL*(TOTAL+1)//2): {TOTAL * (TOTAL + 1) // 2}")  # Muestra la fórmula matemática como comprobación.
    print(f"¿Coinciden? {total == TOTAL * (TOTAL + 1) // 2} | Tiempo: {tiempo_total:.4f} s")  # Verifica el resultado y muestra el tiempo.
