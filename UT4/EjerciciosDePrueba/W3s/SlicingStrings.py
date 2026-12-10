# En python se pueden segmentar las cadenas (Slicing)

# La sintaxis seria algo asi:
# Entre corchetes elegimos primero la posicion por la cual vamos a empezar
# luego dos puntos(:) y al final la posicion final que no va a estar incluida
b = "Hello Abel"
print(b[2:7])

# Si vamos a cortar desde el prncipio podemos poner direcamente :num
print(b[:7])

# Y podriamos hacer lo mismo pero al final
print(b[3:])

# Tambien existen las posiciones negrativas
# En las cuales el ultimo caracter del string es -1 y sigue asi -2 seria el penultimo etc
print(b[-5:-2])