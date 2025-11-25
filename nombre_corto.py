#Dada una lista de nombres (strings), imprimir el nombre más corto. Si hay empate, imprimir cualquiera de los más cortos.

def nombre_mas_corto(nombres):
    nombres = []
    
    if not nombres:
        return None
    
    mas_corto = nombres[0]
    
    for i in range (len(nombres)):
        if len(nombres[i]) < len(mas_corto):
            mas_corto = nombres[i]
            
    return mas_corto

nombres = []

cantidad = int(input("cuantos nombres desea ingresar: "))        

for i in range (cantidad):
    nombre = input(f"dime el nombre {i+1}: ")
    nombres.append(nombre)
    
resultado = nombre_mas_corto(nombres)

if resultado is None:
    print("no se ingreso ningun nombre")
else:
    print(f"el nombre mas corto es: {resultado}")