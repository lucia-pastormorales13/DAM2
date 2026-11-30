import concurrent.futures  # Importa el módulo que contiene ThreadPoolExecutor para usar un pool de hilos.
import threading  # Importa el módulo threading para mostrar el nombre del hilo de trabajo.
import time  # Importa el módulo time para medir el tiempo total de la ejecución.

NUMERO = 20  # Número del que se quiere calcular el factorial.
PARTES = 4  # Número de rangos (y de hilos de trabajo) en los que se divide el cálculo.

def producto_parte(rango):  # Define la tarea que calcula el producto de un rango de números.
    inicio, fin = rango  # Extrae el inicio y el fin del rango recibido.
    nombre = threading.current_thread().name  # Obtiene el nombre del hilo del pool que ejecuta esta tarea.
    producto = 1  # Inicializa el producto parcial en 1 (elemento neutro de la multiplicación).
    for numero in range(inicio, fin):  # Recorre todos los números del rango, sin incluir fin.
        producto *= numero  # Multiplica el número actual por el producto parcial acumulado.
    print(f"[{nombre}] Rango {inicio}-{fin - 1}: producto parcial = {producto}")  # Muestra el resultado parcial de este hilo.
    return producto  # Devuelve el producto parcial al Future para que el main lo combine.

if __name__ == '__main__':  # Punto de entrada del programa.
    print(f"=== Factorial de {NUMERO} con ThreadPoolExecutor ===")  # Anuncia lo que hace el ejercicio.
    tamano = (NUMERO + PARTES - 1) // PARTES  # Calcula cuántos números tiene cada parte (20/4 = 5).
    rangos = []  # Lista vacía donde se guardarán los rangos de multiplicación.
    for inicio in range(1, NUMERO + 1, tamano):  # Recorre los números de 1 a 20 de 5 en 5.
        fin = min(inicio + tamano, NUMERO + 1)  # El último rango se recorta para no pasar de 20.
        rangos.append((inicio, fin))  # Añade el rango (inicio, fin) a la lista de tareas.

    inicio_tiempo = time.time()  # Guarda el instante en que empieza el cálculo paralelo.
    with concurrent.futures.ThreadPoolExecutor(max_workers=PARTES) as executor:  # Crea un pool con 4 hilos y lo cierra al terminar.
        resultados = executor.map(producto_parte, rangos)  # Envía todos los rangos al pool y devuelve los resultados en orden.
    factorial = 1  # Inicializa el resultado final en 1.
    for parcial in resultados:  # Recorre los productos parciales devueltos por el pool.
        factorial *= parcial  # Multiplica cada producto parcial para obtener el factorial completo.
    tiempo_total = time.time() - inicio_tiempo  # Calcula cuánto ha tardado el cálculo con hilos.

    comprobacion = 1  # Inicializa un factorial secuencial para comprobar el resultado.
    for numero in range(1, NUMERO + 1):  # Recorre del 1 al 20 en el hilo principal.
        comprobacion *= numero  # Calcula el factorial de forma secuencial.
    print(f"Factorial calculado con hilos: {factorial}")  # Muestra el factorial obtenido con el pool.
    print(f"Comprobación secuencial: {comprobacion}")  # Muestra el factorial calculado sin hilos para comparar.
    print(f"¿Coinciden? {factorial == comprobacion} | Tiempo: {tiempo_total:.4f} s")  # Verifica que ambos resultados son iguales.
