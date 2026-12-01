# Ejercicio 7: Filtrar números pares
# Crea una función llamada `filtrar_pares` que reciba una lista de números enteros y devuelva
# una nueva lista solo con los números pares.

def filtrar_pares(nums=[]):
    listaPares=[]
    for n in nums:
        if n%2==0:
            listaPares.append(n)

    return listaPares
print(filtrar_pares([1,4,5,6,14,141,31,3,5125,3,5,25,235,25,2]))