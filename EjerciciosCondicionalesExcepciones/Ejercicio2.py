##  Ejercicio 2: Comparación de dos números
##  Solicita al usuario dos números enteros. Muestra cuál es mayor, cuál es menor o si son
##  iguales.

while True:
    try:
        num1 = int(input('Numero 1: '))
        num2 = int(input('Numero 2: '))
        if num1 == num2:
            print('Los numeros son iguales')
        elif num1 > num2:
            print('El numero',num1,' es mayor que el numero ',num2)
        else:
            print('El numero',num2,' es mayor que el numero ',num1)
    except ValueError as e:
        print('Debes introducir un numero')