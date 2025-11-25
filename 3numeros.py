#Ingresar tres números y mostrar cuál es el mayor.
numeros = []
for i in range (3):
    numero = int(input(f"Ingresa el {i+1} numero: "))
    numeros.append(numero)
numeros.sort(reverse=True)
for i in range (3):
    print(numeros[i])