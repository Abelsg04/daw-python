##  Ejercicio 10: Calcula inversión
##  Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el
##  número de años, y muestre por pantalla el capital obtenido en la inversión cada año que
##  dura la inversión.

dinero = int(input("Dinero a invertir: "))
interes = int(input("Intereses(Ej: 10=10%): "))
anios = int(input("Años de inversion: "))

for i in range(anios):
    dinero = (1+(interes/100))*dinero
print(dinero)