##  Ejercicio 6: Validación de número par o impar
##  Solicita al usuario un número entero. Valida que sea correcto. Muestra si el número es par o
##  impar.
while True:
    try:
        numero = int(input("Introduce un numero entero: "))

        if numero % 2 == 0:
            print("El numero es par")
        else:
            print("El numero es impar")
        break
    except ValueError:
        print("Tienes que introducir un numero entero")
