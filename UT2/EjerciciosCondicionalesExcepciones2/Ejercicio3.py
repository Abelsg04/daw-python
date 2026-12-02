# Ejercicio 3: Cálculo de raíces reales de una ecuación cuadrática
# Solicita al usuario los coeficientes a, b y c de una ecuación cuadrática de la forma: ax² + bx +
# c = 0
# El programa debe:
# - Validar que a no sea cero (ya que no sería una ecuación cuadrática).
# - Calcular el discriminante D = b² - 4ac.
# - Lanzar una excepción si no hay raíces reales (es decir, si el discriminante es negativo).
# - Mostrar las raíces reales si existen.
while True:
    try:
        a = float(input("Ingrese el primer coeficiente: "))
        b = float(input("Ingrese el segundo coeficiente: "))
        c = float(input("Ingrese el trecer coeficiente: "))
        if a ==0:
            raise ValueError("Cero")
        d = b*b-4*a*c
        if d < 0:
            raise ValueError("Negativo")
        else:
            print(d)
            break
    except ValueError as e:
        if str(e) == "Cero":
            print("No se puede ingresar un 0")
        elif str(e) == "Negativo":
            print("No hay raices reales")
        else:
            print("Ingresa numeros reales")