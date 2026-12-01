##  Ejercicio 2: Conversor de divisas con control de errores
##  Crea un programa que convierta una cantidad en euros a otra divisa (USD, GBP o JPY). El
##  usuario debe introducir:
##  - La cantidad en euros.
##  - La divisa destino.
##  El programa debe:
##  - Validar que la cantidad sea un número positivo.
##  - Validar que la divisa esté entre las permitidas.
##  - Manejar excepciones si el usuario introduce datos incorrectos.
while True:
    try:
        euros = int(input("Ingrese sus euros: "))
        tipoDivisa = input("Ingrese el tipo de divisa: ")
        if euros < 0:
            raise ValueError("Negativo")
        match tipoDivisa:
            case "USD":
                usd = euros* 1.1155
                print(usd)
                break
            case "GBP":
                gbp = euros*0.8372
                print(gbp)
                break
            case "JPY":
                jpy = euros*176.08
                print(jpy)
                break
            case _:
                raise ValueError("DivisaIncorrecta")

    except ValueError as e:
        if str(e) == "Negativo":
            print("No puedes introducir un valor negativo")
        elif str(e) == "DivisaIncorrecta":
            print("Divisa incorrecta")
        else:
            print("Ingrese un numero valido")