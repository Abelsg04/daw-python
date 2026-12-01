##  Ejercicio 5: Menú de selección
##  Muestra un menú con tres opciones:
##      1. Ver perfil
##      2. Editar perfil
##      3. Salir
##  Pide al usuario que introduzca el número de la opción. Muestra un mensaje según la opción
##  elegida. Si introduce un valor no válido, muestra un mensaje de error.

while True:
    try:
        print(" 1. Ver perfil\n"
              " 2. Editar perfil\n"
              " 3. Salir")
        opcion = int(input("Ingrese su opcion: "))
        if opcion < 1 or opcion > 3:
            raise ValueError("Rango invalido")
        if opcion == 1:
            print("Vamos a ver le perfil")
        elif opcion == 2:
            print("Vamos a editar el perfil")
        else:
            print("Gracias por utilizar")
            break
    except ValueError as e:
        if str(e) == "Rango invalido":
            print("Ingrese una opcion valida")
        else:
            print("Ingrese un numero entre 1 y 3")





