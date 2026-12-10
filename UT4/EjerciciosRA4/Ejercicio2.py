# EJERCICIO 2. LIMPIEZA DE UN NOMBRE
# Dada la siguiente cadena:
# nombre = " laura diéguez"
# Realiza las siguientes operaciones:
# 1. Elimina los espacios que aparecen al principio y al final. Existe un método específico para hacerlo.
# 2. Convierte la primera letra de cada palabra a mayúscula.
# 3. Muestra el nombre original.
# 4. Muestra el nombre después de las transformaciones.
# 5. Muestra la longitud del nombre limpio.
# Recuerda que los strings son inmutables: los métodos aplicados no modifican la cadena original,
# sino que devuelven una nueva cadena.

nombre = " laura diéguez"
nombreModificado =nombre.strip()
nombreModificado = nombreModificado.split()
print(nombreModificado)
