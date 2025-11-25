#Dada una lista de números, crear una nueva lista que sólo contenga los números mayores que 10. Si no hay ninguno, mostrar un mensaje.

def mayor_10(lista):
    resultado = []
    
    for i in lista:
        if i >= 10:
            resultado.append(i)
            
    return resultado

numeros = []
cantidad = int(input("Cuantos numeros desea ingresar: "))

for i in range (cantidad):
    num = int(input(f"dime el {i+1}: "))
    numeros.append(num)

resultado = mayor_10(numeros)

if len(resultado) == 0:
    print("No se encrontraron numeros mayores que 10.")
else:
    print(f"numeros mayores que 10: {resultado}")