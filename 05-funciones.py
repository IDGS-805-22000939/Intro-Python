

def funcion1():
    print("Hola mundo")
    
def funcion2(a,b):
    suma=a+b
    print("la suma de {} + {} = {}".format(a,b,suma))
    
def funcion3(a,b):
    return a+b


def main():
    funcion1()
    funcion2(2,4)
    resultado=funcion3(2,4)
    print("el resultado de la funcion3 es: {}".format(resultado))

if __name__ == "__main__":
    main()