##  Ejercicio 1: Verificación de número primo con control
##  de errores
##  Escribe un programa que solicite al usuario un número entero positivo y determine si es
##  primo. El programa debe:
##      - Validar que el número sea entero y positivo.
##      - Lanzar una excepción si el valor no cumple con estas condiciones.
##      - Mostrar si el número es primo o no, explicando por qué (por ejemplo, “No es primo
##        porque es divisible por 3”).

while True:
    try:
        numero = int(input("Ingrese un numero: "))

        if numero < 0:
            raise ValueError("Negativo")
        if numero == 1:
            print("El numero", numero, "no se puede considerar primo")
        for i in range(int(numero/2), 1, -1):
            if numero % i == 0:
                print("El numero", numero, "no es primo por que es divisible entre ", i)
                break
        else:
            print("El numero", numero, "es primo")
            break
    except ValueError as e:
        if str(e) == "Negativo":
            print("El numero no es valido")
        else:
            print("Tienes que usar un numero valido")

