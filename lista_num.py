#Dada una lista de números enteros, imprimir cuántos son pares y cuántos impares.
numeros = []
cantidad_pares = 0
cantidad_impares = 0

cantidad = int(input("Cuantos numeros desea ingresar: "))

for i in range (cantidad):
    numero = int(input(f"dime el numero {i+1}: "))
    numeros.append(numero)
    
for i in range (cantidad):
    if numeros[i] % 2 == 0:
        cantidad_pares += 1
    else:
        cantidad_impares += 1

print(f"cantidad de pares= {cantidad_pares}")
print(f"cantidad de impares= {cantidad_impares}")