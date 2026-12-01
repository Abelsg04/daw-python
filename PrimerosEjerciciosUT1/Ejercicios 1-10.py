# Programación en Python (UT1)
import math
# 1. Calcular la suma de dos números

num1 = int(input("Ingrese un numero: "))
num2 = int(input("Ingrese otro numero: "))
print("La suma de los dos numeros es:",num1+num2)

# 2. Calcular el área de un círculo
radio = int(input("Ingrese el radio: "))
print("El area del circulo es", math.pi * radio ** 2)

# 3. Convertir grados Celsius a Fahrenheit
celsius = float(input("Ingrese los grados celsius: "))
print("El valor de celsius a fahrenheit es:", (celsius*9/5)+32)

# 4. Calcular el doble y el triple de un número
num = int(input("Ingrese un numero: "))
print("El doble del numero es:", num*2)
print("El triple del numero es:", num*3)

# 5. Calcular la media de tres números
num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))
num3 = int(input("Ingrese el tercer numero: "))
print("La media de los numeros es:", (num1+num2+num3)/3)

# 6. Multiplicar dos números
num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))
print("La muultiplicacion de los nmumeros es:", num1*num2)

# 7. Concatenar dos cadenas de texto
cad1 = input("Ingrese la primera cadena: ")
cad2 = input("Ingrese la segunda cadena: ")
print(cad1+cad2)

# 8. Mostrar un número repetido varias veces
num = "3 "
nuum = 3
print( num*nuum)


# 9. Calcular el área de un rectángulo
alto = int(input("Ingrese el alto: "))
ancho = int(input("Ingrese el ancho: "))
print("El area del rectangulo es",alto*ancho)

# 10. Calcular el perímetro de un rectángulo
print("El perimetro del rectangulo es",ancho*2+alto*2)

