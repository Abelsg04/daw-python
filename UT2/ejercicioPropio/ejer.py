# Ejercicio: Simulador de Cajero Automático
# Escribe un programa en Python que simule el proceso de retirar dinero de una cuenta bancaria con un saldo inicial de 1000 euros.
# El programa debe solicitar al usuario por teclado la cantidad exacta que desea retirar. Para evitar que el programa falle, debes
# utilizar un bloque try...except que capture posibles errores de formato (por ejemplo, si el usuario introduce letras en lugar de números)
# y muestre el mensaje: "Error: Debes introducir un valor numérico válido.". Además, una vez verificado que es un número, debes usar
# condicionales if...elif...else para evaluar la operación: si la cantidad es menor o igual a 0, imprimirá ("Error: La cantidad a "
# "retirar debe ser mayor que 0."); si la cantidad supera los 1000 euros de la cuenta, mostrará "Error: Saldo insuficiente."; y si la
# cantidad es correcta, la restará del saldo inicial e imprimirá "Retiro exitoso. Tu nuevo saldo es de [X] euros."
saldo = 1000.0

try:
    cantidad = float(input("Introduce la cantidad que deseas retirar: "))

    if cantidad <= 0:
        print("Error: La cantidad a retirar debe ser mayor que 0.")
    elif cantidad > saldo:
        print("Error: Saldo insuficiente. Tu saldo actual es de 1000 euros.")
    else:
        saldo -= cantidad
        print(f"Retiro exitoso. Tu nuevo saldo es de {saldo} euros.")

except ValueError:
    print("Error: Debes introducir un valor numerico valido.")