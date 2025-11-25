#contar cuantos numeros son pares e impares

def cont_numeros(lista):
    par = 0
    impar = 0
    
    for n in lista:
        if n % 2 == 0:
            par += 1
        else:
            impar +=1
            
    return par, impar

numeros = []

cantidad = int(input("Cuantos numeros desea ingresar: "))

for i in range(cantidad):
    num = int(input(f"ingresa el {i+1} numero: "))
    numeros.append(num)
    
par, impar = cont_numeros(numeros)

print(f"la cantidad de numeros pares es {par} y la cantidad de numeros impares es {impar}")

