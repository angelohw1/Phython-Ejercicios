#Ingresar tres lados y determinar si es equilátero, isósceles o escaleno.
a = float(input("dime el lado A: "))
b = float(input("dime el lado B: "))
c = float(input("dime el lado C: "))
try:
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError(print("los lados deben ser mayores a 0"))
    continuar = True
    while continuar:
        if a + b < c:
            raise ValueError(print("no es un triangulo"))
        else:
            if a == b and b == c:
                print("equilatero")
            elif a == b or b == c or a == c:
                print("isoceles")
            else:
                print("escaleno")
            continuar = False    
except ValueError:
    print("error en los datos ingresados")