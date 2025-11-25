#Pedir un número entero y determinar si es par, impar o cero.

numero = int(input("dame un numero: "))

if numero % 2 == 0 and numero != 0:
    print(f"el numero {numero} es par")
elif not numero % 2 == 0:
    print(f"el numero {numero} es impar")
else: 
    print("el numero es 0")
