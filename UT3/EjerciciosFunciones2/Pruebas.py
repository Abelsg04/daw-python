def my_function():
    return (10,20)
x,y = my_function()
print(x)
print(y)

def minYmax(lista):
    minVal = min(lista)
    maxVal = max(lista)
    return minVal,maxVal
menor,mayor=minYmax([1,2,3,4,5,6])
print(menor)
print(mayor)

def niños(saludos,*kids):
    for kid in kids:
        print(saludos + kid)
niños("Hola ","Abel","Diego","Shuai")

def make_pizza(tamaño,*ingredientes):
    print("Has elegido una pizza " + tamaño + " con los ingredientes: ")
    for ingrediente in ingredientes:
       print("-",ingrediente)
make_pizza("Grande","Diego","Abel","Shuai")

def make_pizza(tamaño = "Mediano",*ingredientes):
    print("Has elegido una pizza " + tamaño + " con los ingredientes: ")
    for ingrediente in ingredientes:
       print("-",ingrediente)
make_pizza("Diego","Abel","Shuai")

def make_pizza(*ingredientes,tamaño = "Mediana"):
    print("Has elegido una pizza " + tamaño + " con los ingredientes: ")
    for ingrediente in ingredientes:
       print("-",ingrediente)
make_pizza("Diego","Abel","Shuai")