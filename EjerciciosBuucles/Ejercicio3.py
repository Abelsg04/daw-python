# Ejercicio 3: Cuenta atrás
# Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla
# la cuenta atrás desde ese número hasta cero separados por comas.
num = int(input("Ingrese un numero entero positivo: "))
numFinal=""

while num > 0:

    for i in range(num):
        numFinal += str(num) + ", "
        num -= 1
numFinal += "0"
print(numFinal)