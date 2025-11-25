#Dada una nota del 0 al 100, clasificar como: "Reprobado", "Aprobado", "Notable", "Excelente".

continuar = True
while continuar:
    try:
        nota = int(input("Dime la nota a calificar: "))
        if nota >= 0 and nota <= 100:
            continuar = False
            if nota < 40:
                print("REPROBADO")
            elif nota <= 60:
                print("APROBADO")
            elif nota <= 99:
                print("Notable")
            elif nota == 100:
                print("EXELENTE")
        else:
            raise ValueError (print("la nota tiene que ser del 0 al 100"))
    except ValueError:
        print("numero ingresado incorrecto, vuelva a intentarlo")