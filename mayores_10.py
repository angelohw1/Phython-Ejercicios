#Mostrar números mayores que 10
import random

def mayores_de_10(lista):
    mayores = []
    
    for i in lista:
        if i > 10:
            mayores.append(i)
            
    return mayores
        
numeros = []

cantidad = int(input("cuantos numeros quieres comparar: "))

for i in range(cantidad):
    numeros.append(random.randint(0, 20))
    
mayores = mayores_de_10(numeros)

if len(mayores) == 0:
    print("no hay numeros mayores que 10")
else:
    print("numeros mayores que 10 son: ", mayores)