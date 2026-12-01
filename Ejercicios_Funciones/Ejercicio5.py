# Ejercicio 5: Calcular descuento
# Crea una función llamada `calcular_descuento` que reciba:
# - precio_original (float)
# - descuento (float), como argumento por palabra clave, con valor por defecto 10
# La función debe devolver el precio final tras aplicar el descuento.

def calcular_descuento(precio_original,descuento=10):
    if descuento == 0:
        return precio_original
    else:
        descontado =descuento * precio_original/100
        return precio_original - descontado
print(calcular_descuento(50))
print(calcular_descuento(50,21))