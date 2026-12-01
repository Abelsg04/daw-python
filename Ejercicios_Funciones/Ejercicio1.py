# Ejercicio 1: Saludo personalizado
# Crea una función llamada saludar que reciba dos argumentos por palabra clave:
# - nombre (str)
# - saludo (str), con valor por defecto "Hola"
# La función debe devolver una cadena con el saludo seguido del nombre.
def saludar(nombre ,saludo="Hola"):
    print(saludo + " " + nombre)

saludar("Abel")
saludar("Abel","Adios")