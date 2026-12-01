# Ejercicio 5. Números repetidos
# Dispones de dos listas de números enteros.
# Utiliza dos bucles for anidados para encontrar los números que aparecen en ambas listas y
# mostrarlos por pantalla.
# Cada número común deberá mostrarse una sola vez.

nums1=[3,1,2,3,5,6,23,23,1]
nums2=[4,5,2,1,3,3,45,6]
num3=[]
for i in nums1:
    for j in nums2:
        if i==j and i not in num3:
            num3.append(i)
            print(i)