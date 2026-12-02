# Ejercicio 1: Calculadora de operaciones básicas
# Crea un programa que simule una calculadora. El usuario debe introducir dos números y
# seleccionar una operación: suma, resta, multiplicación o división. El programa debe
# repetirse hasta que el usuario decida salir. Debe manejar errores como división por cero y
# entrada de datos no numéricos.
while True:
    num1 = int(input("Ingrese un numero: "))
    num2 = int(input("Ingrese otro numero: "))
    print("Selecciona una opcion\n"
          "1-Sumar\n"
          "2-Restar\n"
          "3-Multiplicar\n"
          "4-Dividir\n"
          "5-Salir")
    opcion = int(input("Elige una opcion: "))
    if opcion == 1:
        print(num1 + num2)
    elif opcion == 2:
        print(num1 - num2)
    elif opcion == 3:
        print(num1 * num2)
    elif opcion == 4:
        print(num1 / num2)
    elif opcion == 5:
        print("Gracias por utilizar el programa")
        break
    