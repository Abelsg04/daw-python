# PYTHON STRINGS
# En python no existe char el equivalente es un string de 1 caracter

# En python los strings van entre comillas simples o dobles
print('Hello')
print("Hello")

# Se pueden poner comillas dentro de un string siempre que
# rotes entre comillas no pueden ser iguales
print('Hello "Johnny"')
    # print('Hello 'Johnny'')
    # print("Hello "Johnny"")

# Se pueden asignar strings a variables
a="hello"
print(a)

# Al usar 3 comillas el string puede estar en varias lineas
# sirve tanto con simples como con dobles
a="""Hello
Abel"""
print(a)

# Tienen propiedades de array como las posiciones
a="Hello, Abel"
print(a[1])

# Se pueden recorrer 1 a uno los caracteres con un for
for x in "Abel":
    print(x)

# Se pueden contar con len()
a="Hello, Abel"
print(len(a))

# con string in variable podemos comprobar si el string
# esta dentro del otro string y devuelve un booleano
txt = "Hello, Abel"
print("Abel" in txt)

# Se puede usar en un if
if "Abel" in txt:
    print("Abel is in txt")

# Tambien se puede en negativo añadiendo un not in
txt = "Hello, Abel"
print("Abel" not in txt)

if "Diego" not in txt:
    print("Diego is NOT in txt")

# Ejercicio de contar letras dentro de un string
a="Hello, Abel"
cont=0
for x in a:
    if x == "e":
        cont+=1
print(cont)