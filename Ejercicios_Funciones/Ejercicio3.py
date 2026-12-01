# Ejercicio 3: Crear usuario con lista
# Crea una función llamada `crear_usuario` que reciba los siguientes argumentos por palabra
# clave:
# - nombre (str)
# - email (str)
# - activo (bool), con valor por defecto True
# La función debe devolver una lista sólo de los usuarios activos con los datos del usuario en
# el orden: [nombre, email, activo].
def crear_usuario(nombre,email,activo= True):
    if activo:
        return [nombre, email, activo]
    return ""

print(crear_usuario("Abel","Segoviano"))
print(crear_usuario("Abel","Segoviano", False))