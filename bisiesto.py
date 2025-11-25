#Pedir un año y determinar si es bisiesto.

año = int(input("Dime un año: "))

if (año % 4 == 0 and not año % 100 == 0) or (año % 400 == 0):
    print (f"{año} es un año bisiesto")
else:
    print(f"{año} no es un año")