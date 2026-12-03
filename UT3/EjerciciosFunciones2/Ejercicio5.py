# Ejercicio 5: Crea una función contarArgumentos que reciba cualquier número de
# argumentos y devuelva cuántos se han pasado.
def contarArgumentos(*args):
    contador = 0
    for argumento in args:
        contador = contador+1
    return contador
print(contarArgumentos(1,2,3,4,5,6))