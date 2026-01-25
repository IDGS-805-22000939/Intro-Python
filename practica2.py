
def suma(a, b):
    print("Resultado:", a + b)

def resta(a, b):
    print("Resultado:", a - b)

def multiplicacion(a, b):
    print("Resultado:", a * b)

def division(a, b):
    print("Resultado:", a / b)

opcion = 0

while opcion != 5:
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")

    opcion = int(input("Elige una opcion: "))

    if opcion >= 1 and opcion <= 4:
        num1 = int(input("Ingresa el primer numero: "))
        num2 = int(input("Ingresa el segundo numero: "))

        if opcion == 1:
            suma(num1, num2)
        if opcion == 2:
            resta(num1, num2)
        if opcion == 3:
            multiplicacion(num1, num2)
        if opcion == 4:
            division(num1, num2)

    else:
        if opcion == 5:
            print("Programa terminado")


