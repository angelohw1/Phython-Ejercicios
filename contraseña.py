#Validar si una contraseña ingresada es correcta.

password_correcta = "Python123"
ingresada = input("Introduce la contraseña: ")

while ingresada != password_correcta:
    print("Contraseña incorrecta. Intenta de nuevo.")
    ingresada = input("Introduce la contraseña: ")

print("Contraseña correcta. Acceso permitido.")