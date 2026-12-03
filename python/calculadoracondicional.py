print("=========================================")
print("            MI CALCUDOLA                 ")
print("=========================================")
while True:
    print("")
    print("¿que operacion desea realizar?")
    print("1 suma")
    print("2 resta")
    print("3 multiplicacion")
    print("4 potencia")
    print("5 division")
    print("6 radicacion")
    print("7 salida")
    print(".......................")

    opcion = input("eliger una opcion:  ")
    
    if opcion == "1":
        num1 = input("ingresa el primer nunero")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la suma es:",num1+num2)

    if opcion == "2"