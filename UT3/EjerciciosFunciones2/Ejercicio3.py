# Ejercicio 3: Añade otra función multiplicar que reciba cualquier cantidad de números y
# devuelva su producto.
def multiplicar(*numeros):
    total=1
    for numero in numeros:
        total =numero*total
    return total
print(multiplicar(3,4,5,2))