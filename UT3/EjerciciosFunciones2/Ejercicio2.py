# Ejercicio 2: Crea una función para calcular el precio de una entrada precioEntrada
# sabiendo que para ello necesita conocer además del precio normal de la entrada (por
# defecto 10), la edad del asistente y si es estudiante; ya que en caso de ser menor de 18 o
# estudiante, tendría un descuento del 50% de descuento.
def precioEntrada(edad,esEstudiante,precio=10):
    if edad < 18 or esEstudiante ==True:
        return precio/2
    else:
        return 10

print(precioEntrada(18,False))
print(precioEntrada(17,False))
print(precioEntrada(18,True))