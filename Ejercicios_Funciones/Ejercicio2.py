# o poEjercicio 2: Cálculo de precio con IVA
# # Crea una función llamada `calcular_precio` que reciba:
# # - precio_base (float)
# # - iva (float), como argumentr palabra clave, con valor por defecto 21
# La función debe devolver el precio final con el IVA aplicado.

def calcular_precio(precio_base,iva=21.00):
    porcentajeIva=(precio_base*iva)/100
    return precio_base+porcentajeIva
print(calcular_precio(3))