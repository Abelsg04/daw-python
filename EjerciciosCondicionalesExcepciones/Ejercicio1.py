##  Ejercicio 1: Verificación de edad
##  Pide al usuario que introduzca su edad. Valida que sea un número entero positivo. Si la edad
##  es mayor o igual a 18, muestra un mensaje indicando que es mayor de edad. Si no, indica que
##  es menor de edad.
while True:
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0:
            raise ValueError("negativo")
        if edad >= 18:
            print('El edad es mayor que 18')
            break
        else:
            print('El edad es menor que 18')
            break


    except ValueError as e:
        if str(e) == 'negativo':
            print("Error: el numero es negativo")
            break
        else:
            print("Error: Solo se aceptan numeros")
            break

