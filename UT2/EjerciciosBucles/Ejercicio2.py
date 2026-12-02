# Ejercicio 2: Tabla de multiplicar
# Pide al usuario un número y muestra su tabla de multiplicar del 1 al 10. Usa un bucle for
# para generar la tabla. Si el usuario introduce un valor no numérico, muestra un mensaje de
# error usando try-except.
num = int(input("Ingrese un numero: "))
for i in range(1,11):
    print(num,"*",i,"=",num*i)