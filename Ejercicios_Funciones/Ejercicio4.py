# Ejercicio 4: Formatear nombre completo
# Crea una función llamada `formatear_nombre` que reciba:
# - nombre (str)
# - apellido (str)
# - orden (str), con valor por defecto "nombre_apellido" (el otro valor que podría tomar sería
# apellido_nombre)
# La función debe devolver el nombre completo en el orden indicado.

def formatear_nombre(nombre,apellido,orden="nombre_apellido"):
    if orden=="nombre_apellido":
        return nombre+" "+apellido
    elif orden=="apellido_nombre":
        return apellido+" "+nombre
    else:
        return "El orden es incorrecto"

print(formatear_nombre("Abel","Segoviano"))
print(formatear_nombre("Abel","Segoviano","apellido_nombre"))
print(formatear_nombre("Abel","Segoviano","orden"))