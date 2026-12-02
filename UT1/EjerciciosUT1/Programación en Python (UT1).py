# 1. Calcular la suma de dos números
import math
print(1+2)

# 2. Calcular el área de un círculo
r = 5
print("El area del circulo es:",math.pi*(r*r))

# 3. Convertir grados Celsius a Fahrenheit
celsius = int(input("introduce los grados celcius: "))
faren = ((celsius * 9)/5)+32
print("El grado en farengeit: ",faren)

# 4. Calcular el doble y el triple de un número
num=int(input("introduce un numero: "))
print("El doble es: ",num*2)
print("El triple es: ",num*3)

# 5. Calcular la media de tres números
num1=int(input("introduce un numero: "))
num2=int(input("introduce un numero: "))
num3=int(input("introduce un numero: "))
print("La media es: ",(num1+num2+num3)/3)

# 6. Multiplicar dos números
numM1=int(input("introduce un numero: "))
numM2=int(input("introduce un numero: "))
print("La multiplicacion es: ", numM1*numM2)

# 7. Concatenar dos cadenas de texto
frase1= input("introduce la primera frase: ")
frase2=input("introduce la segunda frase: ")
frase_completa = frase1 + " " + frase2
print("Frase concatenada:", frase_completa)

# 8. Mostrar un número repetido varias veces
numRepe=int(input("introduce un numero: "))
print(numRepe,numRepe,numRepe,numRepe,numRepe)

# 9. Calcular el área de un rectángulo
area=int(input("introduce un lado: "))
altura=int(input("introduce otro lado: "))
print("El area del circulo es: ",area*altura)

# 10. Calcular el perímetro de un rectángulo
print("El perimetro del circulo es: ",area*2)