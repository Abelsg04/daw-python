# Ejercicio 1: Venta de entradas de teatro
# Un teatro dispone inicialmente de 25 entradas disponibles. Desarrolla un programa en Python
# que permita comprar entradas mediante un menú con las siguientes opciones:
#   1. Comprar entradas.
#   2. Mostrar entradas disponibles.
#   3. Salir.

# Debes tener en cuenta que:

#   ● Al seleccionar la opción Comprar entradas, el programa solicitará el número de
#     entradas que desea comprar el cliente.
#   ● Si la venta es correcta, se actualizará el número de entradas disponibles.
#   ● El programa deberá repetirse hasta que el usuario seleccione la opción Salir.
#   ● Tanto si el usuario introduce un valor no numérico, como si solicita una cantidad de
#     entradas menor o igual que cero o si solicita más entradas de las que quedan
#     disponibles, se debe controlar usando excepciones específicas.
#   ● Además, el programa deberá controlar opciones de menú no válidas. (no es necesario
#     utilizar excepciones)
class opcionNoValida(Exception):
    pass
entradas=25
salia = True
while salia:
    try:
        while salia:
            opc=int(input("\n1. Comprar entradas\n2. Mostrar entradas disponibles\n3. Salir"))
            if opc==1:
                resta=int(input("Cuantas entradas quieres comprar: "))
                if resta<=0:
                    raise opcionNoValida("No puedes ingresar 0 o menos")
                if resta>entradas:
                    raise opcionNoValida("No quedan suficientes entradas")
                entradas-=resta
                print("Compra realizada")
            elif opc==2:
                print("El numero de entradas es:",entradas)
            elif opc==3:
                salia = False
            else:
                print("Ingrese una opcion valida")
    except opcionNoValida as e:
        if str(e)=="No puedes ingresar 0 o menos":
            print(e)
        else:
            print("No quedan suficientes entradas")
    except ValueError:
        print("Ingrese un numero valido")