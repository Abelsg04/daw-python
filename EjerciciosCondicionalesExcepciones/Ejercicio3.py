##  Ejercicio 3: Validación de nota
##  Pide al usuario una nota numérica entre 0 y 10. Valida que sea un número decimal dentro
##  del rango. Clasifica la nota como:
##  Suspenso (0-4.9)
##  Aprobado(5-6.9)
##  Notable (7-8.9)
##  Sobresaliente (9-10)

while True:
    try:
        num=float(input('Ingrese la nota:'))
        if num<0 or num>10:
            raise ValueError("Rango")
        elif num<=4.9:
            print("Suspenso")
        elif num<=6.9:
            print("Aprobado")
        elif num<=8.9:
            print("Notable")
        else:
            print("Sobresaliente")
    except ValueError as e:
        if str(e) == "Rango":
            print("El numero esta fuera de rango")
        else:
            print("Ingrese una nota valida")
        break

