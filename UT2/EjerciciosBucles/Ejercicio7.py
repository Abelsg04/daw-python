##Ejercicio 7: Entradas de cine
##Un cine cobra las entradas a distinto precio en función de la edad del espectador. Los
##menores de 3 años entran gratis, los niños de entre 3 y 12 años pagan 8 € y la entradas
##para mayores de 12 años cuesta 12 €.
##● Calcula y muestra el precio de la entrada para 6 usuarios.
##● Calcula y muestra el precio de la entrada hasta que el usuario introduzca un
##  valor negativo
edad=0
contador=0
precio =0
while True:

    edad =int(input("Introduce la primera edad: "))

    if edad<0:
        break
    elif edad<3:
        contador += 1
        print(f"La entrada numero {contador} para la persona de {edad} años se a añadido al precio final por un precio de 0$")
    elif edad >=3 and edad<12:
        contador += 1
        precio +=8
        print(f"La entrada numero {contador} para la persona de {edad} años se a añadido al precio final por un precio de 8$")
    else:
        contador += 1
        precio +=12
        print(f"La entrada numero {contador} para la persona de {edad} años se a añadido al precio final por un precio de 12$")
    if contador==6:
        break
if contador>0:
    print(f"El precio final de {contador} entradas es: {precio}$")
else:
    print("No se que poner aqui")