# Ejercicio 6: Adivina el número
# El programa genera un número aleatorio entre 1 y 100. El usuario debe adivinarlo. Después
# de cada intento, el programa indica si el número es mayor o menor. Usa try-except para
# validar que la entrada sea numérica. El juego termina cuando el usuario acierta.
from operator import truediv
from random import random

num = random()*100+1
numR = int(num)
numeroAdivinador=0
print("¡Bienvenido al juego de adivinar el número del 1 al 100!")

while numeroAdivinador != numR:
   try:
       numeroAdivinador = int(input("Selecciona un numero para adivinar: "))
       if numeroAdivinador < numR:
           print("Mas alto")
       elif numeroAdivinador > numR:
           print("Mas bajo")
   except ValueError: print("No puedes poner algo que no sea un numero")

print("¡Enhorabuena has ganado!")