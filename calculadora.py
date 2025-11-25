#Hacer una calculadora que sume, reste, multiplique o divida según la opción del usuario.
try:
    salir = False
    while not salir:
        num1 = float(input("num1: "))
        num2 = float(input("num2: "))
        resultado = None
        
        print("\nelije una opcion")
        opcion = int(input("1. Sumar, 2. Restar, 3. Multiplicar, 4. Dividir, 5. Salir: "))
        
        if opcion == 1:
            resultado = num1 + num2
        elif opcion == 2:
            resultado = num1 - num2
        elif opcion == 3:
            resultado = num1 * num2
        elif opcion == 4:
            if num2 == 0:
                print("Error")
            else:
                resultado = num1 / num2    
        elif opcion == 5:
            salir = True
        else:
            raise ValueError
        if resultado is not None:
            print(resultado)
except ValueError:
    print("opcion no valida")        