"""
Nombre del Alumno: Bruno Martínez Jiménez
Matrícula: UX25II071
Fecha: 25/05/2026
Examen Segundo Parcial - Programación Estructurada
"""

# ==========================================
# 1. IMPORTACIÓN DE BIBLIOTECAS ESTÁNDAR
# ==========================================

import datetime
import math
import random
import statistics
import sys

# ==========================================
# 2. DEFINICIÓN DE CONSTANTES
# ==========================================

MAX_EPOCHS = 10
UMBRAL_ERROR_CRITICO = 0.95

# ==========================================
# 3. FUNCIONES DEFINIDAS POR EL USUARIO
# ==========================================

def obtener_info_sistema():
    """
    Usa la biblioteca 'sys'
    para validar el entorno de ejecución.
    """
    pass


def simular_metricas_entrenamiento(cantidad_epochs):
    """
    Usa las bibliotecas 'random' y 'datetime'
    para simular datos de entrenamiento.
    """
    pass


def analizar_rendimiento(lista_loss, lista_latencia):
    """
    Usa la biblioteca 'statistics'
    para analizar el entrenamiento.
    """
    pass


def calcular_rmse(predicciones, reales):
    """
    Usa la biblioteca 'math'
    para calcular RMSE.
    """

    suma = 0

    for i in range(len(predicciones)):

        diferencia = reales[i] - predicciones[i]

        cuadrado = math.pow(diferencia, 2)

        suma += cuadrado

    promedio = suma / len(predicciones)

    rmse = math.sqrt(promedio)

    epochs_recomendados = math.ceil(rmse * 10)

    print("\n=== MÉTRICA RMSE ===")

    print("RMSE:", round(rmse, 3))

    print("Epochs recomendados:",
          epochs_recomendados)

    return rmse


# ==========================================
# 4. PROGRAMA PRINCIPAL
# ==========================================

if __name__ == "__main__":

    print("=== INICIANDO SIMULADOR DE AGENTES DE IA ===")
    obtener_info_sistema()
    losses, latencias = simular_metricas_entrenamiento(MAX_EPOCHS)
    promedio_loss = analizar_rendimiento(losses, latencias)

    predicciones = [0.9, 0.8, 0.7, 0.6, 0.5]

    reales = [1.0, 0.75, 0.72, 0.59, 0.48]

    rmse = calcular_rmse(predicciones, reales)

    if promedio_loss > UMBRAL_ERROR_CRITICO:

        print("\nERROR CRÍTICO EN EL ENTRENAMIENTO")

        sys.exit()

    print("\nEntrenamiento finalizado correctamente.")

def obtener_info_sistema():
    """
    Usa la biblioteca 'sys'
    para validar el entorno de ejecución.
    """

    print("\n=== INFORMACIÓN DEL SISTEMA ===")

    print("Plataforma:", sys.platform)

    print("Versión de Python:", sys.version)

    print("Argumentos del sistema:", sys.argv)

def simular_metricas_entrenamiento(cantidad_epochs):
    """
    Usa las bibliotecas 'random' y 'datetime'
    para simular datos de entrenamiento.
    """

    lista_loss = []
    lista_latencia = []

    inicio = datetime.datetime.now()

    print("\n=== INICIANDO ENTRENAMIENTO ===")

    print("Hora de inicio:",
          inicio.strftime("%d/%m/%Y %H:%M:%S"))

    eventos = [
        "Epoch exitoso",
        "Gradiente inestable",
        "Actualización de pesos",
        "Entrenamiento estable"
    ]

    for epoch in range(1, cantidad_epochs + 1):

        loss = random.uniform(0.10, 1.00)

        probabilidad = random.random()

        evento = random.choice(eventos)

        latencia = random.uniform(0.5, 3.0)

        lista_loss.append(loss)

        lista_latencia.append(latencia)

        print("\nEpoch:", epoch)

        print("Loss:", round(loss, 3))

        print("Probabilidad de éxito:",
              round(probabilidad, 3))

        print("Evento:", evento)

        print("Latencia:",
              round(latencia, 2), "segundos")

    fin = datetime.datetime.now()

    print("\nHora final:",
          fin.strftime("%d/%m/%Y %H:%M:%S"))

    diferencia = fin - inicio

    print("Tiempo total:", diferencia)

    return lista_loss, lista_latencia

def analizar_rendimiento(lista_loss, lista_latencia):
    """
    Usa la biblioteca 'statistics'
    para analizar el entrenamiento.
    """

    print("\n=== ANÁLISIS DE RENDIMIENTO ===")

    promedio = statistics.mean(lista_loss)

    desviacion = statistics.stdev(lista_loss)

    mediana = statistics.median(lista_latencia)

    print("Promedio de loss:", round(promedio, 3))

    print("Desviación estándar:",
          round(desviacion, 3))

    print("Mediana de latencia:",
          round(mediana, 3))

    return promedio

"""
1. Uso de Objetos y Métodos:
En datetime.datetime.now(), el objeto o clase es
datetime.datetime y el método es now().
La biblioteca datetime nos permite trabajar con fechas
y horas utilizando métodos ya programados.

2. Diferenciación Técnica:
Con import math debemos usar math.sqrt().
Con from math import sqrt podemos usar solamente sqrt().
La diferencia es que al importar el módulo completo
debemos escribir el nombre del módulo antes de la función.

3. Flujo y Lógica:
Primero se generan datos aleatorios del entrenamiento.
Después los valores loss se guardan en listas.
Luego esas listas se analizan con statistics y finalmente
se usan datos de predicción y reales para calcular RMSE.

4. Mapeo de Tipos de Datos:
Se utilizaron listas para guardar valores de loss y latencia.
Las listas permiten almacenar múltiples datos relacionados
y recorrerlos fácilmente con ciclos.

5. Autoevaluación de Abstracción:
No fue necesario programar manualmente la fórmula de
desviación estándar porque la biblioteca statistics ya
incluye esa funcionalidad. Esto representa el concepto
de abstracción porque usamos herramientas ya construidas
sin conocer toda su implementación interna.
"""