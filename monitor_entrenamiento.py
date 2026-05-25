"""
Nombre del Alumno: Bruno Martínez Jiménez
Matrícula: UX25II071
Fecha: 25/05/2026
Examen Segundo Parcial - Programación Estructurada
"""

# 1. IMPORTACIÓN DE BIBLIOTECAS ESTÁNDAR

import datetime
import math
import random
import statistics
import sys

# 2. DEFINICIÓN DE CONSTANTES

MAX_EPOCHS = 10
UMBRAL_ERROR_CRITICO = 0.95

# 3. FUNCIONES DEFINIDAS POR EL USUARIO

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
    pass


# 4. PROGRAMA PRINCIPAL

if __name__ == "__main__":

    print("INICIANDO SIMULADOR DE AGENTES DE IA")
    obtener_info_sistema()
    losses, latencias = simular_metricas_entrenamiento(MAX_EPOCHS)

def obtener_info_sistema():
    """
    Usa la biblioteca 'sys'
    para validar el entorno de ejecución.
    """

    print("\nINFORMACIÓN DEL SISTEMA")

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

    print("\nINICIANDO ENTRENAMIENTO")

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