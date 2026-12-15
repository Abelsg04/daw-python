# EJERCICIO 1. PRESENTACIÓN DE UN MÓDULO
# Crea dos variables:
# ● Una con el nombre del módulo.
# ● Otra con el nombre del ciclo formativo.
# Muestra un mensaje con el siguiente formato:
# Módulo: Programación - Ciclo: DAM
# Utiliza una cadena formateada para incluir los valores de las variables en el mensaje.
# Muestra también el nombre del módulo completamente en mayúsculas. Existe un método
# específico de los strings para realizar esta transformación.




# EJERCICIO 6. VALIDACIÓN DE UNA CONTRASEÑA POR LONGITUD
# Dada la siguiente contraseña:
# password = " Python2026 "
# Realiza las siguientes operaciones:
# 1. Elimina los espacios iniciales y finales.
# 2. Comprueba su longitud.
# 3. Muestra "Contraseña demasiado corta" si tiene menos de 8 caracteres.
# 4. Muestra "Longitud de contraseña válida" si tiene 8 caracteres o más.
# 5. Comprueba que no contiene espacios interiores.
# 6. Muestra la contraseña limpia sustituyendo las letras de "Python" por seis asteriscos.
# El resultado de la última transformación será:
# ******2026
# Existen métodos específicos para eliminar espacios de los extremos y para sustituir una parte de
# una cadena.
password = " Python2026 "

password = password.strip()
print(password)
if len(password)<8:
    print("Contraseña demasiado corta")
else:
    print("Longitud de contraseña válida")

if password.isspace():
    print("La contraseña no puede tener espacios")
else:
    print("La contraseña no tiene espacios")
password =password.replace('Python','******')
print(password)