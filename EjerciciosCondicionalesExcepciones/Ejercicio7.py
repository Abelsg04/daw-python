##  Ejercicio 7: Verificación de permisos para conducir según edad
##  Solicita al usuario su edad. Según la edad, muestra qué tipo de vehículo puede conducir:
##      - Menor de 14: no puede conducir
##      - 14 o más: moto de poca cilindrada
##      - 16 o más: moto de gran cilindrada
##      - 18 o más: coche
while True:
    try:
        edad = int(input("Ingrese su edad: "))
        if edad < 14:
            print("No puedes conducir")
            break
        elif edad < 16:
            print("Moto de poca cilindrada")
            break
        elif edad < 18:
            print("Moto de gran cilindrada")
            break
        else:
            print("Coche")
            break
    except ValueError:
        print("Ingrese un numero entero")