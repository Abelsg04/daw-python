# Ejercicio 4: Añade una nueva función al módulo multiplicandoUnaSuma que reciba
# cualquier cantidad de números y un parámetro multiplicador La función debe devolver la
# suma de los números multiplicada por el valor del multiplicador.
def multiplicandoUnaSuma(multiplicador,*numeros):
    suma=0
    for numero in numeros:
        suma=suma+numero
    return suma*multiplicador
print(multiplicandoUnaSuma(3,4,5,6))