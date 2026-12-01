# Ejercicio 4: Simulador de cajero automático
# Simula un cajero automático que permite retirar dinero de una cuenta. El usuario debe
# introducir:
# - Saldo inicial.
# - Cantidad a retirar.
# El programa debe:
# - Validar que el saldo y la cantidad sean números positivos.
# - Comprobar si hay suficiente saldo.
# - Lanzar una excepción si se intenta retirar más de lo disponible.
# - Mostrar el saldo restante.
class Negativo(Exception):
    pass
while True:
    try:
        saldoInicial = float(input("Introduce el numero de saldo inicial: "))
        cantidadRetirar = float(input("Introduce el numero a retirar: "))
        if cantidadRetirar < 0 or saldoInicial < 0:
            raise Negativo("negativo")

        elif (saldoInicial - cantidadRetirar) <0:
            raise ValueError("SaldoInsuficiente")
        saldo =saldoInicial-cantidadRetirar
        print("El saldo restante es: ", saldo)
        break
    except ValueError as e:
        print(e)
    except Negativo:
        print("Los numero no pueden ser negativos")