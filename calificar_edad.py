#Según la edad, clasificar: "Niño", "Adolescente", "Adulto", "Adulto mayor
try:
    continuar = True
    while continuar:
        edad = int(input("dime la edad: "))
        if 0 <= edad <= 120:
            if edad <= 11:
                print("eres un niño")
            elif edad <= 18:
                print("eres un adolecente: ")
            elif edad < 60:
                print("eres un adulto")
            else:
                print("eres un adulto mayor")
        else:
            raise ValueError(print("edad fuera de rango"))   
        otra = True
        while otra: 
            seguir = input("deseas seguir Y/N: ").lower()
            if seguir == "n":
                otra = False
                continuar = False
            elif seguir == "y":
                otra = False
            else:
                print("respuesta incorrecta vuelva a intentarlo")    
except ValueError as v:
    print("edad no valida", v)