# Ejercicio 1: Crea un módulo (calculos.py) que contenga funciones para calcular el área de
# un círculo areaCirculo(radio), cuadrado areaCuadrado(lado) y triángulo
# areaTriangulo(base, altura). Hay que tener en cuenta que si no se ha introducido alguno
# de los valores necesarios, tomará por defecto el 8
# Desde otro fichero. usa las funciones del módulo para calcular el área de un círculo con
# radio 5, un cuadrado de lado 10 y un triángulo de base 4 y altura 6.
import math


def areaCirculo(radio=8):
    return math.pi*radio**2
def areaCuadrado(lado=8):
    return lado*lado
def areaTriangulo(base=8,altura=8):
    return base*altura/2

